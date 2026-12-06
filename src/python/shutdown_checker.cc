// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "python/shutdown_checker.h"

#include <pybind11/pybind11.h>

#include "include/base/cef_logging.h"

#if DCHECK_IS_ON()
#include "libcef_dll/shutdown_checker.h"

namespace py = pybind11;

void
CefPyAssertReleasedAtExit()
{
    for (auto& [pointer, instance] : py::detail::get_internals().registered_instances)
    {
        PyTypeObject* type = Py_TYPE(instance);
        const auto&   info = py::detail::all_type_info(type);

        if (info.size() == 1 &&
            info[0]->type == type &&
            info[0]->holder_enum_v == py::detail::holder_enum_t::custom_holder)
            shutdown_checker::AssertNotShutdown();
    }
}
#endif
