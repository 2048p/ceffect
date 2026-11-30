#include "cef_python.h"

#include "include/cef_client.h"

class PyCefClient : public PyRefCounted<CefClient>
{
public:
    CefRefPtr<CefLifeSpanHandler>
    GetLifeSpanHandler() override
    {
        return Override<CefRefPtr<CefLifeSpanHandler>>("GetLifeSpanHandler");
    }
};

void
BindCefClient(py::module_& m)
{
    py::class_<CefClient, PyCefClient, CefRefPtr<CefClient>>(m, "CefClient")
        .def(py::init<>())
        .def("GetLifeSpanHandler", &CefClient::GetLifeSpanHandler);
}
