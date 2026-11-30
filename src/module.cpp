#include <pybind11/pybind11.h>

#include "include/cef_version.h"
#include "include/cef_version_info.h"

std::string
RuntimeVersion()
{
    return std::to_string(cef_version_info(0)) + "." +
           std::to_string(cef_version_info(1)) + "." +
           std::to_string(cef_version_info(2));
}

PYBIND11_MODULE(_cef, m)
{
    m.attr("CEF_VERSION") = CEF_VERSION;

    m.def("runtime_version", &RuntimeVersion);
}
