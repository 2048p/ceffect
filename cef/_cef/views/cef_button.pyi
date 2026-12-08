# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from ..internal.cef_types import cef_button_state_t
from ..views.cef_label_button import CefLabelButton
from ..views.cef_view import CefView

class CefButton(CefView):
    """
    A View representing a button. Depending on the specific type, the button
    could be implemented by a native control or custom rendered. Methods must be
    called on the browser process UI thread unless otherwise indicated.
    """

    def AsLabelButton(self, /) -> CefLabelButton | None:
        """
        Returns this Button as a LabelButton or NULL if this is not a LabelButton.
        """

    def SetState(self, state: cef_button_state_t, /) -> None:
        """
        Sets the current display state of the Button.
        """

    def GetState(self, /) -> cef_button_state_t:
        """
        Returns the current display state of the Button.
        """

    def SetInkDropEnabled(self, enabled: bool, /) -> None:
        """
        Sets the Button will use an ink drop effect for displaying state changes.
        """

    def SetTooltipText(self, tooltip_text: str, /) -> None:
        """
        Sets the tooltip text that will be displayed when the user hovers the
        mouse cursor over the Button.
        """

    def SetAccessibleName(self, name: str, /) -> None:
        """
        Sets the accessible name that will be exposed to assistive technology
        (AT).
        """
