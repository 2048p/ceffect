#include "cef_python.h"

#include "include/cef_life_span_handler.h"

class PyCefLifeSpanHandler : public PyRefCounted<CefLifeSpanHandler>
{
public:
    void
    OnBeforePopupAborted(CefRefPtr<CefBrowser> browser, int popup_id) override
    {
        Override<void>("OnBeforePopupAborted", browser, popup_id);
    }

    void
    OnAfterCreated(CefRefPtr<CefBrowser> browser) override
    {
        Override<void>("OnAfterCreated", browser);
    }

    bool
    DoClose(CefRefPtr<CefBrowser> browser) override
    {
        return Override<bool>("DoClose", browser).value_or(CefLifeSpanHandler::DoClose(browser));
    }

    void
    OnBeforeClose(CefRefPtr<CefBrowser> browser) override
    {
        Override<void>("OnBeforeClose", browser);
    }
};

void
BindCefLifeSpanHandler(py::module_& m)
{
    py::class_<CefLifeSpanHandler, PyCefLifeSpanHandler, CefRefPtr<CefLifeSpanHandler>>(m, "CefLifeSpanHandler")
        .def(py::init<>())
        .def("OnBeforePopupAborted", &CefLifeSpanHandler::OnBeforePopupAborted)
        .def("OnAfterCreated",       &CefLifeSpanHandler::OnAfterCreated)
        .def("DoClose",              &CefLifeSpanHandler::DoClose)
        .def("OnBeforeClose",        &CefLifeSpanHandler::OnBeforeClose);
}
