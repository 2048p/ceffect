# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from ..internal.cef_types import CefKeyEvent
from ..views.cef_textfield import CefTextfield
from ..views.cef_view_delegate import CefViewDelegate

class CefTextfieldDelegate(CefViewDelegate):
    """
    Implement this interface to handle Textfield events. The methods of this
    class will be called on the browser process UI thread unless otherwise
    indicated.
    """

    def __init__(self, /) -> None: ...
    def OnKeyEvent(self, textfield: CefTextfield, event: CefKeyEvent, /) -> bool:
        """
        Called when |textfield| receives a keyboard event. |event| contains
        information about the keyboard event. Return true if the keyboard event
        was handled or false otherwise for default handling.
        """

    def OnAfterUserAction(self, textfield: CefTextfield, /) -> None:
        """
        Called after performing a user action that may change |textfield|.
        """
