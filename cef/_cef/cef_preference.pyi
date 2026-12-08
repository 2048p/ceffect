# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from .cef_registration import CefRegistration
from .cef_values import CefDictionaryValue, CefValue
from .internal.cef_string_wrappers import CefString

class CefPreferenceObserver:
    """
    Implemented by the client to observe preference changes and registered via
    CefPreferenceManager::AddPreferenceObserver. The methods of this class will
    be called on the browser process UI thread.
    """

    def __init__(self, /) -> None: ...
    def OnPreferenceChanged(self, name: str, /) -> None:
        """
        Called when a preference has changed. The new value can be retrieved using
        CefPreferenceManager::GetPreference.
        """

class CefPreferenceManager:
    """
    Manage access to preferences. Many built-in preferences are registered by
    Chromium. Custom preferences can be registered in
    CefBrowserProcessHandler::OnRegisterCustomPreferences.
    """

    @staticmethod
    def GetChromeVariationsAsSwitches(switches: list[str], /) -> None:
        """
        Returns the current Chrome Variations configuration (combination of field
        trials and chrome://flags) as equivalent command-line switches
        (`--[enable|disable]-features=XXXX`, etc). These switches can be used to
        apply the same configuration when launching a CEF-based application. See
        https://developer.chrome.com/docs/web-platform/chrome-variations for
        background and details. Note that field trial tests are disabled by
        default in Official CEF builds (via the
        `disable_fieldtrial_testing_config=true` GN flag). This method must be
        called on the browser process UI thread.
        """

    @staticmethod
    def GetChromeVariationsAsStrings(strings: list[str], /) -> None:
        """
        Returns the current Chrome Variations configuration (combination of field
        trials and chrome://flags) as human-readable strings. This is the
        human-readable equivalent of the "Active Variations" section of
        chrome://version. See
        https://developer.chrome.com/docs/web-platform/chrome-variations for
        background and details. Note that field trial tests are disabled by
        default in Official CEF builds (via the
        `disable_fieldtrial_testing_config=true` GN flag). This method must be
        called on the browser process UI thread.
        """

    @staticmethod
    def GetGlobalPreferenceManager() -> CefPreferenceManager:
        """
        Returns the global preference manager object.
        """

    def HasPreference(self, name: str, /) -> bool:
        """
        Returns true if a preference with the specified |name| exists. This method
        must be called on the browser process UI thread.
        """

    def GetPreference(self, name: str, /) -> CefValue | None:
        """
        Returns the value for the preference with the specified |name|. Returns
        NULL if the preference does not exist. The returned object contains a copy
        of the underlying preference value and modifications to the returned
        object will not modify the underlying preference value. This method must
        be called on the browser process UI thread.
        """

    def GetAllPreferences(self, include_defaults: bool, /) -> CefDictionaryValue:
        """
        Returns all preferences as a dictionary. If |include_defaults| is true
        then preferences currently at their default value will be included. The
        returned object contains a copy of the underlying preference values and
        modifications to the returned object will not modify the underlying
        preference values. This method must be called on the browser process UI
        thread.
        """

    def CanSetPreference(self, name: str, /) -> bool:
        """
        Returns true if the preference with the specified |name| can be modified
        using SetPreference. As one example preferences set via the command-line
        usually cannot be modified. This method must be called on the browser
        process UI thread.
        """

    def SetPreference(self, name: str, value: CefValue | None, error: CefString, /) -> bool:
        """
        Set the |value| associated with preference |name|. Returns true if the
        value is set successfully and false otherwise. If |value| is NULL the
        preference will be restored to its default value. If setting the
        preference fails then |error| will be populated with a detailed
        description of the problem. This method must be called on the browser
        process UI thread.
        """

    def AddPreferenceObserver(self, name: str, observer: CefPreferenceObserver, /) -> CefRegistration | None:
        """
        Add an observer for preference changes. |name| is the name of the
        preference to observe. If |name| is empty then all preferences will
        be observed. Observing all preferences has performance consequences and
        is not recommended outside of testing scenarios. The observer will remain
        registered until the returned Registration object is destroyed. This
        method must be called on the browser process UI thread.
        """
