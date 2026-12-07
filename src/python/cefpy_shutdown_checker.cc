// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "python/cefpy_shutdown_checker.h"

#include <pybind11/pybind11.h>

#include "include/base/cef_logging.h"

#if DCHECK_IS_ON()
#include "libcef_dll/shutdown_checker.h"

namespace py = pybind11;

void
CefPyAssertReleasedAtExit()
{
    for (auto& [cpp_pointer, instance] : py::detail::get_internals().registered_instances)
    {
        PyTypeObject* instance_type = Py_TYPE(instance);
        const auto&   type_infos    = py::detail::all_type_info(instance_type);

        if (type_infos.size() != 1)
            continue;

        if (type_infos[0]->type != instance_type)
            continue;

        if (type_infos[0]->holder_enum_v != py::detail::holder_enum_t::custom_holder)
            continue;

        shutdown_checker::AssertNotShutdown();
    }
}
#endif
