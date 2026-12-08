# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from typing import TypeAlias

from typing_extensions import Buffer

from .cef_callback import CefCompletionCallback
from .cef_registration import CefRegistration
from .internal.cef_types import (
    CefMediaSinkDeviceInfo,
    cef_media_route_connection_state_t,
    cef_media_route_create_result_t,
    cef_media_sink_icon_type_t,
)

class CefMediaRouter:
    """
    Supports discovery of and communication with media devices on the local
    network via the Cast and DIAL protocols. The methods of this class may be
    called on any browser process thread unless otherwise indicated.
    """

    @staticmethod
    def GetGlobalMediaRouter(callback: CefCompletionCallback | None, /) -> CefMediaRouter:
        """
        Returns the MediaRouter object associated with the global request context.
        If |callback| is non-NULL it will be executed asnychronously on the UI
        thread after the manager's storage has been initialized. Equivalent to
        calling CefRequestContext::GetGlobalContext()->GetMediaRouter().
        """

    def AddObserver(self, observer: CefMediaObserver, /) -> CefRegistration:
        """
        Add an observer for MediaRouter events. The observer will remain
        registered until the returned Registration object is destroyed.
        """

    def GetSource(self, urn: str, /) -> CefMediaSource | None:
        """
        Returns a MediaSource object for the specified media source URN. Supported
        URN schemes include "cast:" and "dial:", and will be already known by the
        client application (e.g. "cast:<appId>?clientId=<clientId>").
        """

    def NotifyCurrentSinks(self, /) -> None:
        """
        Trigger an asynchronous call to CefMediaObserver::OnSinks on all
        registered observers.
        """

    def CreateRoute(self, source: CefMediaSource, sink: CefMediaSink, callback: CefMediaRouteCreateCallback, /) -> None:
        """
        Create a new route between |source| and |sink|. Source and sink must be
        valid, compatible (as reported by CefMediaSink::IsCompatibleWith), and a
        route between them must not already exist. |callback| will be executed
        on success or failure. If route creation succeeds it will also trigger an
        asynchronous call to CefMediaObserver::OnRoutes on all registered
        observers.
        """

    def NotifyCurrentRoutes(self, /) -> None:
        """
        Trigger an asynchronous call to CefMediaObserver::OnRoutes on all
        registered observers.
        """

class CefMediaObserver:
    """
    Implemented by the client to observe MediaRouter events and registered via
    CefMediaRouter::AddObserver. The methods of this class will be called on the
    browser process UI thread.
    """

    ConnectionState: TypeAlias = cef_media_route_connection_state_t

    def __init__(self, /) -> None: ...
    def OnSinks(self, sinks: list[CefMediaSink], /) -> None:
        """
        The list of available media sinks has changed or
        CefMediaRouter::NotifyCurrentSinks was called.
        """

    def OnRoutes(self, routes: list[CefMediaRoute], /) -> None:
        """
        The list of available media routes has changed or
        CefMediaRouter::NotifyCurrentRoutes was called.
        """

    def OnRouteStateChanged(self, route: CefMediaRoute, state: cef_media_route_connection_state_t, /) -> None:
        """
        The connection state of |route| has changed.
        """

    def OnRouteMessageReceived(self, route: CefMediaRoute, message: memoryview, message_size: int, /) -> None:
        """
        A message was received over |route|. |message| is only valid for
        the scope of this callback and should be copied if necessary.
        """

class CefMediaRoute:
    """
    Represents the route between a media source and sink. Instances of this
    object are created via CefMediaRouter::CreateRoute and retrieved via
    CefMediaObserver::OnRoutes. Contains the status and metadata of a
    routing operation. The methods of this class may be called on any browser
    process thread unless otherwise indicated.
    """

    def GetId(self, /) -> str:
        """
        Returns the ID for this route.
        """

    def GetSource(self, /) -> CefMediaSource:
        """
        Returns the source associated with this route.
        """

    def GetSink(self, /) -> CefMediaSink:
        """
        Returns the sink associated with this route.
        """

    def SendRouteMessage(self, message: Buffer, message_size: int, /) -> None:
        """
        Send a message over this route. |message| will be copied if necessary.
        """

    def Terminate(self, /) -> None:
        """
        Terminate this route. Will result in an asynchronous call to
        CefMediaObserver::OnRoutes on all registered observers.
        """

class CefMediaRouteCreateCallback:
    """
    Callback interface for CefMediaRouter::CreateRoute. The methods of this
    class will be called on the browser process UI thread.
    """

    RouteCreateResult: TypeAlias = cef_media_route_create_result_t

    def __init__(self, /) -> None: ...
    def OnMediaRouteCreateFinished(
        self, result: cef_media_route_create_result_t, error: str, route: CefMediaRoute | None, /
    ) -> None:
        """
        Method that will be executed when the route creation has finished.
        |result| will be CEF_MRCR_OK if the route creation succeeded. |error| will
        be a description of the error if the route creation failed. |route| is the
        resulting route, or empty if the route creation failed.
        """

class CefMediaSink:
    """
    Represents a sink to which media can be routed. Instances of this object are
    retrieved via CefMediaObserver::OnSinks. The methods of this class may
    be called on any browser process thread unless otherwise indicated.
    """

    IconType: TypeAlias = cef_media_sink_icon_type_t

    def GetId(self, /) -> str:
        """
        Returns the ID for this sink.
        """

    def GetName(self, /) -> str:
        """
        Returns the name of this sink.
        """

    def GetIconType(self, /) -> cef_media_sink_icon_type_t:
        """
        Returns the icon type for this sink.
        """

    def GetDeviceInfo(self, callback: CefMediaSinkDeviceInfoCallback, /) -> None:
        """
        Asynchronously retrieves device info.
        """

    def IsCastSink(self, /) -> bool:
        """
        Returns true if this sink accepts content via Cast.
        """

    def IsDialSink(self, /) -> bool:
        """
        Returns true if this sink accepts content via DIAL.
        """

    def IsCompatibleWith(self, source: CefMediaSource, /) -> bool:
        """
        Returns true if this sink is compatible with |source|.
        """

class CefMediaSinkDeviceInfoCallback:
    """
    Callback interface for CefMediaSink::GetDeviceInfo. The methods of this
    class will be called on the browser process UI thread.
    """

    def __init__(self, /) -> None: ...
    def OnMediaSinkDeviceInfo(self, device_info: CefMediaSinkDeviceInfo, /) -> None:
        """
        Method that will be executed asyncronously once device information has
        been retrieved.
        """

class CefMediaSource:
    """
    Represents a source from which media can be routed. Instances of this object
    are retrieved via CefMediaRouter::GetSource. The methods of this class may
    be called on any browser process thread unless otherwise indicated.
    """

    def GetId(self, /) -> str:
        """
        Returns the ID (media source URN or URL) for this source.
        """

    def IsCastSource(self, /) -> bool:
        """
        Returns true if this source outputs its content via Cast.
        """

    def IsDialSource(self, /) -> bool:
        """
        Returns true if this source outputs its content via DIAL.
        """
