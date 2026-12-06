// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "python/log_writer.h"

#include "include/base/cef_logging.h"

size_t
CefPyLogWriter::write(const std::string& text)
{
    buffer_ += text;
    return text.size();
}

void
CefPyLogWriter::flush()
{
    while (!buffer_.empty() && buffer_.back() == '\n')
        buffer_.pop_back();

    if (!buffer_.empty())
        cef_log("python", 0, cef::logging::LOG_ERROR, buffer_.c_str());

    buffer_.clear();
}
