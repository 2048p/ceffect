// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#pragma once

#include <string>
#include <string_view>

// A Python stream that writes into CEF's log, a line per flush.
class CefPyLogWriter
{
public:
    size_t
    write(std::string_view text);

    void
    flush();

private:
    std::string buffer_;
};
