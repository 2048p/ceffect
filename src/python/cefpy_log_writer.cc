// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "python/cefpy_log_writer.h"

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
    buffer_.erase(buffer_.find_last_not_of('\n') + 1);

    if (buffer_.empty())
        return;

    cef_log("python", 0, cef::logging::LOG_ERROR, buffer_.c_str());
    buffer_.clear();
}
