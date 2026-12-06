// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_response_filter.h"

class CefResponseFilterPyToCpp : public CefPyToCppRefCounted<CefResponseFilter>
{
public:
    bool
    InitFilter() override
    {
        return Override<bool>("InitFilter").value_or(false);
    }

    FilterStatus
    Filter(void*   data_in,
           size_t  data_in_size,
           size_t& data_in_read,
           void*   data_out,
           size_t  data_out_size,
           size_t& data_out_written) override
    {
        return Override<FilterStatus>(
            "Filter",
            CefPyMemory{data_in, data_in_size},
            data_in_size,
            CefPyOut(data_in_read),
            CefPyMemory{data_out, data_out_size},
            data_out_size,
            CefPyOut(data_out_written))
            .value_or(RESPONSE_FILTER_ERROR);
    }
};

void
BindCefResponseFilter(py::module_& m)
{
    py::class_<
        CefResponseFilter,
        CefResponseFilterPyToCpp,
        CefRefPtr<CefResponseFilter>> filter(m, "CefResponseFilter");

    filter
        .def(py::init<>())
        .def("InitFilter", &CefResponseFilter::InitFilter)
        .def("Filter",     CefPyWrap(&CefResponseFilter::Filter));

    filter.attr("FilterStatus") = m.attr("cef_response_filter_status_t");
}
