# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from ..views.cef_layout import CefLayout

class CefFillLayout(CefLayout):
    """
    A simple Layout that causes the associated Panel's one child to be sized to
    match the bounds of its parent. Methods must be called on the browser
    process UI thread unless otherwise indicated.
    """
