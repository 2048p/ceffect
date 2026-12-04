// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include <string>

#if defined(OS_WIN)
#include <fcntl.h>
#include <io.h>
#endif

#include "include/internal/cef_logging_internal.h"

#if defined(OS_WIN)
// Chromium only gives subprocesses stdio when it logs to stderr. Python's errors
// there go to the browser process's stderr then, like the script's own, through a
// duplicate of it that Chromium's logging doesn't know about.
static py::object
BrowserStderr()
{
    std::wstring value(64, L'\0');
    value.resize(GetEnvironmentVariableW(L"CEFFECT_STDERR", value.data(), static_cast<DWORD>(value.size())));

    size_t separator = value.find(L'|');

    if (separator == std::wstring::npos)
        return py::none();

    HANDLE browser   = OpenProcess(PROCESS_DUP_HANDLE, FALSE, std::stoul(value.substr(0, separator)));
    HANDLE source    = reinterpret_cast<HANDLE>(std::stoull(value.substr(separator + 1)));
    HANDLE duplicate = nullptr;

    if (!browser)
        return py::none();

    BOOL duplicated = DuplicateHandle(browser, source, GetCurrentProcess(), &duplicate, 0, FALSE, DUPLICATE_SAME_ACCESS);
    CloseHandle(browser);

    int descriptor = duplicated ? _open_osfhandle(reinterpret_cast<intptr_t>(duplicate), _O_WRONLY) : -1;

    if (descriptor < 0)
    {
        if (duplicated)
            CloseHandle(duplicate);

        return py::none();
    }

    return py::module_::import("io").attr("open")(descriptor, "w", py::arg("encoding") = "utf-8",
                                                  py::arg("errors") = "backslashreplace", py::arg("buffering") = 1);
}
#endif

// Without one (pythonw.exe) they go to CEF's log, with Chromium's own. Python
// flushes after each one.
class LogWriter
{
public:
    size_t
    write(const std::string& text)
    {
        buffer_ += text;
        return text.size();
    }

    void
    flush()
    {
        while (!buffer_.empty() && buffer_.back() == '\n')
            buffer_.pop_back();

        if (!buffer_.empty())
            cef_log("python", 0, LOGSEVERITY_ERROR, buffer_.c_str());

        buffer_.clear();
    }

private:
    std::string buffer_;
};

// Every Bind...() there is, in the order they run: a class goes after its bases
// and the enums it names.
#if defined(OS_WIN)
#define CEF_PLATFORM_BINDINGS(BIND) BIND(CefWin)
#else
#define CEF_PLATFORM_BINDINGS(BIND) BIND(CefLinux) BIND(CefTypesLinux)
#endif

#define CEF_BINDINGS(BIND)               \
    BIND(CefTimeWrappers)                \
    BIND(CefTypes)                       \
    BIND(CefStringWrappers)              \
    BIND(CefPtr)                         \
    BIND(CefBase)                        \
    CEF_PLATFORM_BINDINGS(BIND)          \
    BIND(CefValues)                      \
    BIND(CefSharedMemoryRegion)          \
    BIND(CefProcessMessage)              \
    BIND(CefSharedProcessMessageBuilder) \
    BIND(CefStringVisitor)               \
    BIND(CefDOM)                         \
    BIND(CefV8)                          \
    BIND(CefCookie)                      \
    BIND(CefRequestContext)              \
    BIND(CefCommandLine)                 \
    BIND(CefTask)                        \
    BIND(CefClosureTask)                 \
    BIND(CefParser)                      \
    BIND(CefFrame)                       \
    BIND(CefRegistration)                \
    BIND(CefDevToolsMessageObserver)     \
    BIND(CefImage)                       \
    BIND(CefDragData)                    \
    BIND(CefBrowser)                     \
    BIND(CefDownloadItem)                \
    BIND(CefDownloadHandler)             \
    BIND(CefCallback)                    \
    BIND(CefRequest)                     \

PYBIND11_MODULE(_cef, m)
{
    BindCefTimeWrappers(m);
    BindCefTypes(m);
    BindCefStringWrappers(m);
    BindCefPtr(m);
    BindCefBase(m);
    BindCefWin(m);
    BindCefValues(m);
    BindCefSharedMemoryRegion(m);
    BindCefProcessMessage(m);
    BindCefSharedProcessMessageBuilder(m);
    BindCefStringVisitor(m);
    BindCefDOM(m);
    BindCefV8(m);
    BindCefRequestContext(m);
    BindCefCommandLine(m);
    BindCefTask(m);
    BindCefClosureTask(m);
    BindCefParser(m);
    BindCefFrame(m);
    BindCefBrowser(m);
    BindCefCallback(m);
    BindCefRequest(m);
    BindCefResponse(m);
    BindCefResourceHandler(m);
    BindCefScheme(m);
    BindCefX509Certificate(m);
    BindCefSSLInfo(m);
    BindCefAuthCallback(m);
    BindCefUnresponsiveProcessCallback(m);
    BindCefStream(m);
    BindCefResponseFilter(m);
    BindCefURLRequest(m);
    BindCefResourceRequestHandler(m);
    BindCefRequestHandler(m);
    BindCefStreamResourceHandler(m);
    BindCefByteReadHandler(m);
    BindCefResourceManager(m);
    BindCefMessageRouter(m);
    BindCefDisplayHandler(m);
    BindCefLifeSpanHandler(m);
    BindCefLoadHandler(m);
    BindCefRenderProcessHandler(m);
    BindCefClient(m);
    BindCefBrowserProcessHandler(m);
    BindCefApp(m);
    BindCefView(m);
    BindCefPanel(m);
    BindCefWindow(m);
    BindCefBrowserView(m);
    BindCefViewDelegate(m);
    BindCefPanelDelegate(m);
    BindCefWindowDelegate(m);
    BindCefBrowserViewDelegate(m);

    py::class_<LogWriter>(m, "_LogWriter")
        .def(py::init<>())
        .def("write", &LogWriter::write)
        .def("flush", &LogWriter::flush);

    py::module_ sys = py::module_::import("sys");

    if (sys.attr("stderr").is_none())
        sys.attr("stderr") = m.attr("_LogWriter")();
}
