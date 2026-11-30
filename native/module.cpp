#include <pybind11/pybind11.h>

#include <string>

#include "include/cef_version.h"
#include "include/cef_version_info.h"

namespace py = pybind11;

namespace {

// Version of the libcef.dll actually loaded, e.g. "150.0.25 (Chromium 150.0.7871.290)".
std::string runtime_version() {
    auto part = [](int entry) { return std::to_string(cef_version_info(entry)); };
    return part(0) + "." + part(1) + "." + part(2) + " (Chromium " +
           part(4) + "." + part(5) + "." + part(6) + "." + part(7) + ")";
}

}  // namespace

PYBIND11_MODULE(_cef, m) {
    m.doc() = "Native core of cef.py.";

    m.attr("CEF_VERSION") = CEF_VERSION;
    m.attr("CHROME_VERSION") = std::to_string(CHROME_VERSION_MAJOR) + "." +
                               std::to_string(CHROME_VERSION_MINOR) + "." +
                               std::to_string(CHROME_VERSION_BUILD) + "." +
                               std::to_string(CHROME_VERSION_PATCH);

    m.def("runtime_version", &runtime_version,
          "Version of the loaded libcef.dll, as reported by CEF itself.");
}
