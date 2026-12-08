// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cefpy.h"

#include "include/cef_media_router.h"

class CefMediaObserverPyToCpp : public CefPyToCppRefCounted<CefMediaObserver>
{
public:
    void
    OnSinks(const std::vector<CefRefPtr<CefMediaSink>>& sinks) override
    {
        Override("OnSinks", sinks);
    }

    void
    OnRoutes(const std::vector<CefRefPtr<CefMediaRoute>>& routes) override
    {
        Override("OnRoutes", routes);
    }

    void
    OnRouteStateChanged(CefRefPtr<CefMediaRoute> route, ConnectionState state) override
    {
        Override("OnRouteStateChanged", route, state);
    }

    void
    OnRouteMessageReceived(CefRefPtr<CefMediaRoute> route,
                           const void*              message,
                           size_t                   message_size) override
    {
        Override(
            "OnRouteMessageReceived",
            route,
            CefPyMemory{message, message_size, true},
            message_size);
    }
};

class CefMediaRouteCreateCallbackPyToCpp : public CefPyToCppRefCounted<CefMediaRouteCreateCallback>
{
public:
    void
    OnMediaRouteCreateFinished(RouteCreateResult        result,
                               const CefString&         error,
                               CefRefPtr<CefMediaRoute> route) override
    {
        Override("OnMediaRouteCreateFinished", result, error, route);
    }
};

class CefMediaSinkDeviceInfoCallbackPyToCpp : public CefPyToCppRefCounted<CefMediaSinkDeviceInfoCallback>
{
public:
    void
    OnMediaSinkDeviceInfo(const CefMediaSinkDeviceInfo& device_info) override
    {
        Override("OnMediaSinkDeviceInfo", device_info);
    }
};

void
BindCefMediaRouter(py::module_& m)
{
    py::class_<CefMediaRouter, CefRefPtr<CefMediaRouter>>(m, "CefMediaRouter")
        .def_static("GetGlobalMediaRouter", &CefMediaRouter::GetGlobalMediaRouter)
        .def("AddObserver",                 &CefMediaRouter::AddObserver)
        .def("GetSource",                   &CefMediaRouter::GetSource)
        .def("NotifyCurrentSinks",          &CefMediaRouter::NotifyCurrentSinks)
        .def("CreateRoute",                 &CefMediaRouter::CreateRoute)
        .def("NotifyCurrentRoutes",         &CefMediaRouter::NotifyCurrentRoutes);

    py::class_<CefMediaObserver, CefMediaObserverPyToCpp, CefRefPtr<CefMediaObserver>> observer(m, "CefMediaObserver");

    observer
        .def(py::init<>())
        .def("OnSinks",                &CefMediaObserver::OnSinks)
        .def("OnRoutes",               &CefMediaObserver::OnRoutes)
        .def("OnRouteStateChanged",    &CefMediaObserver::OnRouteStateChanged)
        .def("OnRouteMessageReceived", CefPyWrap(&CefMediaObserver::OnRouteMessageReceived));

    observer.attr("ConnectionState") = m.attr("cef_media_route_connection_state_t");

    py::class_<CefMediaRoute, CefRefPtr<CefMediaRoute>>(m, "CefMediaRoute")
        .def("GetId",            &CefMediaRoute::GetId)
        .def("GetSource",        &CefMediaRoute::GetSource)
        .def("GetSink",          &CefMediaRoute::GetSink)
        .def("SendRouteMessage", CefPyWrap(&CefMediaRoute::SendRouteMessage))
        .def("Terminate",        &CefMediaRoute::Terminate);

    py::class_<
        CefMediaRouteCreateCallback,
        CefMediaRouteCreateCallbackPyToCpp,
        CefRefPtr<CefMediaRouteCreateCallback>>
        create_callback(m, "CefMediaRouteCreateCallback");

    create_callback
        .def(py::init<>())
        .def("OnMediaRouteCreateFinished", &CefMediaRouteCreateCallback::OnMediaRouteCreateFinished);

    create_callback.attr("RouteCreateResult") = m.attr("cef_media_route_create_result_t");

    py::class_<CefMediaSink, CefRefPtr<CefMediaSink>> sink(m, "CefMediaSink");

    sink
        .def("GetId",            &CefMediaSink::GetId)
        .def("GetName",          &CefMediaSink::GetName)
        .def("GetIconType",      &CefMediaSink::GetIconType)
        .def("GetDeviceInfo",    &CefMediaSink::GetDeviceInfo)
        .def("IsCastSink",       &CefMediaSink::IsCastSink)
        .def("IsDialSink",       &CefMediaSink::IsDialSink)
        .def("IsCompatibleWith", &CefMediaSink::IsCompatibleWith);

    sink.attr("IconType") = m.attr("cef_media_sink_icon_type_t");

    py::class_<
        CefMediaSinkDeviceInfoCallback,
        CefMediaSinkDeviceInfoCallbackPyToCpp,
        CefRefPtr<CefMediaSinkDeviceInfoCallback>>(m, "CefMediaSinkDeviceInfoCallback")
        .def(py::init<>())
        .def("OnMediaSinkDeviceInfo", &CefMediaSinkDeviceInfoCallback::OnMediaSinkDeviceInfo);

    py::class_<CefMediaSource, CefRefPtr<CefMediaSource>>(m, "CefMediaSource")
        .def("GetId",        &CefMediaSource::GetId)
        .def("IsCastSource", &CefMediaSource::IsCastSource)
        .def("IsDialSource", &CefMediaSource::IsDialSource);
}
