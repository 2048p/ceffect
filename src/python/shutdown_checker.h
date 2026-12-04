// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#pragma once

// Python doesn't free everything at exit. Its own subclasses can outlive CEF, the
// objects CEF made can't.
void
CefPyAssertReleasedAtExit();
