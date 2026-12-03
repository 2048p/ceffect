// Copyright (c) 2026 mrcingo. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/internal/cef_logging_internal.h"

// Chromium only gives subprocesses stdio when it logs to stderr, without it Python's
// errors there go to CEF's log, with Chromium's own. Python flushes after each one.
class LogWriter
{
public:
    size_t
    write(const std::string& text)
    {
        buffer_ += text;
        return text.size();
    }

    void
    flush()
    {
        while (!buffer_.empty() && buffer_.back() == '\n')
            buffer_.pop_back();

        if (!buffer_.empty())
            cef_log("python", 0, LOGSEVERITY_ERROR, buffer_.c_str());

        buffer_.clear();
    }

private:
    std::string buffer_;
};

void BindCefTimeWrappers(py::module_& m);
void BindCefTypes(py::module_& m);
void BindCefStringWrappers(py::module_& m);
void BindCefPtr(py::module_& m);
void BindCefBase(py::module_& m);
void BindCefWin(py::module_& m);
void BindCefValues(py::module_& m);
void BindCefSharedMemoryRegion(py::module_& m);
void BindCefProcessMessage(py::module_& m);
void BindCefSharedProcessMessageBuilder(py::module_& m);
void BindCefStringVisitor(py::module_& m);
void BindCefDOM(py::module_& m);
void BindCefV8(py::module_& m);
void BindCefRequestContext(py::module_& m);
void BindCefCommandLine(py::module_& m);
void BindCefTask(py::module_& m);
void BindCefClosureTask(py::module_& m);
void BindCefParser(py::module_& m);
void BindCefFrame(py::module_& m);
void BindCefBrowser(py::module_& m);
void BindCefCallback(py::module_& m);
void BindCefRequest(py::module_& m);
void BindCefResponse(py::module_& m);
void BindCefResourceHandler(py::module_& m);
void BindCefScheme(py::module_& m);
void BindCefX509Certificate(py::module_& m);
void BindCefSSLInfo(py::module_& m);
void BindCefAuthCallback(py::module_& m);
void BindCefUnresponsiveProcessCallback(py::module_& m);
void BindCefStream(py::module_& m);
void BindCefResponseFilter(py::module_& m);
void BindCefURLRequest(py::module_& m);
void BindCefResourceRequestHandler(py::module_& m);
void BindCefRequestHandler(py::module_& m);
void BindCefStreamResourceHandler(py::module_& m);
void BindCefByteReadHandler(py::module_& m);
void BindCefResourceManager(py::module_& m);
void BindCefMessageRouter(py::module_& m);
void BindCefDisplayHandler(py::module_& m);
void BindCefLifeSpanHandler(py::module_& m);
void BindCefLoadHandler(py::module_& m);
void BindCefRenderProcessHandler(py::module_& m);
void BindCefClient(py::module_& m);
void BindCefBrowserProcessHandler(py::module_& m);
void BindCefApp(py::module_& m);
void BindCefView(py::module_& m);
void BindCefPanel(py::module_& m);
void BindCefWindow(py::module_& m);
void BindCefBrowserView(py::module_& m);
void BindCefViewDelegate(py::module_& m);
void BindCefPanelDelegate(py::module_& m);
void BindCefWindowDelegate(py::module_& m);
void BindCefBrowserViewDelegate(py::module_& m);

PYBIND11_MODULE(_cef, m)
{
    BindCefTimeWrappers(m);
    BindCefTypes(m);
    BindCefStringWrappers(m);
    BindCefPtr(m);
    BindCefBase(m);
    BindCefWin(m);
    BindCefValues(m);
    BindCefSharedMemoryRegion(m);
    BindCefProcessMessage(m);
    BindCefSharedProcessMessageBuilder(m);
    BindCefStringVisitor(m);
    BindCefDOM(m);
    BindCefV8(m);
    BindCefRequestContext(m);
    BindCefCommandLine(m);
    BindCefTask(m);
    BindCefClosureTask(m);
    BindCefParser(m);
    BindCefFrame(m);
    BindCefBrowser(m);
    BindCefCallback(m);
    BindCefRequest(m);
    BindCefResponse(m);
    BindCefResourceHandler(m);
    BindCefScheme(m);
    BindCefX509Certificate(m);
    BindCefSSLInfo(m);
    BindCefAuthCallback(m);
    BindCefUnresponsiveProcessCallback(m);
    BindCefStream(m);
    BindCefResponseFilter(m);
    BindCefURLRequest(m);
    BindCefResourceRequestHandler(m);
    BindCefRequestHandler(m);
    BindCefStreamResourceHandler(m);
    BindCefByteReadHandler(m);
    BindCefResourceManager(m);
    BindCefMessageRouter(m);
    BindCefDisplayHandler(m);
    BindCefLifeSpanHandler(m);
    BindCefLoadHandler(m);
    BindCefRenderProcessHandler(m);
    BindCefClient(m);
    BindCefBrowserProcessHandler(m);
    BindCefApp(m);
    BindCefView(m);
    BindCefPanel(m);
    BindCefWindow(m);
    BindCefBrowserView(m);
    BindCefViewDelegate(m);
    BindCefPanelDelegate(m);
    BindCefWindowDelegate(m);
    BindCefBrowserViewDelegate(m);

    py::class_<LogWriter>(m, "_LogWriter")
        .def(py::init<>())
        .def("write", &LogWriter::write)
        .def("flush", &LogWriter::flush);

    py::module_ sys = py::module_::import("sys");

    if (sys.attr("stderr").is_none())
        sys.attr("stderr") = m.attr("_LogWriter")();
}
