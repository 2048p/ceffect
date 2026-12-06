// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_cookie.h"

class CefCookieVisitorPyToCpp : public CefPyToCppRefCounted<CefCookieVisitor>
{
public:
    bool
    Visit(const CefCookie& cookie,
          int              count,
          int              total,
          bool&            deleteCookie) override
    {
        return Override<bool>(
            "Visit",
            cookie,
            count,
            total,
            CefPyOut(deleteCookie))
            .value_or(false);
    }
};

class CefSetCookieCallbackPyToCpp : public CefPyToCppRefCounted<CefSetCookieCallback>
{
public:
    void
    OnComplete(bool success) override
    {
        Override("OnComplete", success);
    }
};

class CefDeleteCookiesCallbackPyToCpp : public CefPyToCppRefCounted<CefDeleteCookiesCallback>
{
public:
    void
    OnComplete(int num_deleted) override
    {
        Override("OnComplete", num_deleted);
    }
};

void
BindCefCookie(py::module_& m)
{
    py::class_<CefCookieManager, CefRefPtr<CefCookieManager>>(m, "CefCookieManager")
        .def_static("GetGlobalManager", &CefCookieManager::GetGlobalManager)
        .def("VisitAllCookies",         &CefCookieManager::VisitAllCookies)
        .def("VisitUrlCookies",         &CefCookieManager::VisitUrlCookies)
        .def("SetCookie",               &CefCookieManager::SetCookie)
        .def("DeleteCookies",           &CefCookieManager::DeleteCookies)
        .def("FlushStore",              &CefCookieManager::FlushStore);

    py::class_<
        CefCookieVisitor,
        CefCookieVisitorPyToCpp,
        CefRefPtr<CefCookieVisitor>>(m, "CefCookieVisitor")
        .def(py::init<>())
        .def("Visit", CefPyWrap(&CefCookieVisitor::Visit));

    py::class_<
        CefSetCookieCallback,
        CefSetCookieCallbackPyToCpp,
        CefRefPtr<CefSetCookieCallback>>(m, "CefSetCookieCallback")
        .def(py::init<>())
        .def("OnComplete", &CefSetCookieCallback::OnComplete);

    py::class_<
        CefDeleteCookiesCallback,
        CefDeleteCookiesCallbackPyToCpp,
        CefRefPtr<CefDeleteCookiesCallback>>(
        m, "CefDeleteCookiesCallback")
        .def(py::init<>())
        .def("OnComplete", &CefDeleteCookiesCallback::OnComplete);
}
