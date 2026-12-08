// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cefpy.h"

#include <map>
#include <mutex>
#include <vector>

#include "include/cef_audio_handler.h"

// The planes of a PCM packet CEF lends a call into Python, a tuple of one
// memoryview of |frames| floats per channel.
struct CefPyAudioPlanes
{
    py::object
    ToPython() const
    {
        py::tuple planes(channels);
        for (int channel = 0; channel < channels; ++channel)
            planes[channel] = CefPyLendMemory(data[channel], frames * sizeof(float), true);

        return planes;
    }

    // Every plane is given back before one that outlived the call raises.
    void
    Finish(py::handle planes) const
    {
        bool outlived = false;
        for (py::handle plane : planes)
            outlived |= CefPyReturnMemory(plane);

        if (outlived)
            CefPyThrowMemoryOutlived();
    }

    const float** data;
    int           channels;
    size_t        frames;
};

class CefAudioHandlerPyToCpp : public CefPyToCppRefCounted<CefAudioHandler>
{
public:
    bool
    GetAudioParameters(CefRefPtr<CefBrowser> browser, CefAudioParameters& params) override
    {
        return Override<bool>("GetAudioParameters", browser, CefPyOut(params)).value_or(true);
    }

    void
    OnAudioStreamStarted(CefRefPtr<CefBrowser>     browser,
                         const CefAudioParameters& params,
                         int                       channels) override
    {
        {
            std::lock_guard lock(mutex_);
            channels_[browser->GetIdentifier()] = channels;
        }

        Override("OnAudioStreamStarted", browser, params, channels);
    }

    void
    OnAudioStreamPacket(CefRefPtr<CefBrowser> browser,
                        const float**         data,
                        int                   frames,
                        int64_t               pts) override
    {
        Override(
            "OnAudioStreamPacket",
            browser,
            CefPyAudioPlanes{data, Channels(browser), static_cast<size_t>(frames)},
            frames,
            pts);
    }

    void
    OnAudioStreamStopped(CefRefPtr<CefBrowser> browser) override
    {
        Override("OnAudioStreamStopped", browser);
    }

    void
    OnAudioStreamError(CefRefPtr<CefBrowser> browser, const CefString& message) override
    {
        Override("OnAudioStreamError", browser, message);
    }

private:
    int
    Channels(CefRefPtr<CefBrowser> browser)
    {
        std::lock_guard lock(mutex_);

        return channels_[browser->GetIdentifier()];
    }

    std::mutex         mutex_;
    std::map<int, int> channels_;
};

// One buffer of |frames| floats per channel.
static void
OnAudioStreamPacket(CefAudioHandler&                     self,
                    CefRefPtr<CefBrowser>                browser,
                    std::vector<CefPyBuffer<const float>> data,
                    int                                  frames,
                    int64_t                              pts)
{
    std::vector<const float*> planes;
    for (const auto& plane : data)
    {
        plane.CheckSize(frames * sizeof(float));
        planes.push_back(plane);
    }

    self.OnAudioStreamPacket(browser, planes.data(), frames, pts);
}

void
BindCefAudioHandler(py::module_& m)
{
    py::class_<CefAudioHandler, CefAudioHandlerPyToCpp, CefRefPtr<CefAudioHandler>> handler(m, "CefAudioHandler");

    handler
        .def(py::init<>())
        .def("GetAudioParameters",   &CefAudioHandler::GetAudioParameters)
        .def("OnAudioStreamStarted", &CefAudioHandler::OnAudioStreamStarted)
        .def("OnAudioStreamPacket",  &OnAudioStreamPacket)
        .def("OnAudioStreamStopped", &CefAudioHandler::OnAudioStreamStopped)
        .def("OnAudioStreamError",   &CefAudioHandler::OnAudioStreamError);

    handler.attr("ChannelLayout") = m.attr("cef_channel_layout_t");
}
