#include "cef_python.h"

#include "include/cef_task.h"

class PyCefTask : public PyRefCounted<CefTask>
{
public:
    void
    Execute() override
    {
        Override("Execute");
    }
};

void
BindCefTask(py::module_& m)
{
    py::class_<CefTask, PyCefTask, CefRefPtr<CefTask>>(m, "CefTask")
        .def(py::init<>())
        .def("Execute", &CefTask::Execute);

    py::class_<CefTaskRunner, CefRefPtr<CefTaskRunner>>(m, "CefTaskRunner")
        .def_static("GetForCurrentThread", &CefTaskRunner::GetForCurrentThread)
        .def_static("GetForThread",        &CefTaskRunner::GetForThread)
        .def("IsSame",                     &CefTaskRunner::IsSame)
        .def("BelongsToCurrentThread",     &CefTaskRunner::BelongsToCurrentThread)
        .def("BelongsToThread",            &CefTaskRunner::BelongsToThread)
        .def("PostTask",                   &CefTaskRunner::PostTask)
        .def("PostDelayedTask",            &CefTaskRunner::PostDelayedTask);

    m.def("CefCurrentlyOn",     &CefCurrentlyOn);
    m.def("CefPostTask",        py::overload_cast<CefThreadId, CefRefPtr<CefTask>>(&CefPostTask));
    m.def("CefPostDelayedTask", py::overload_cast<CefThreadId, CefRefPtr<CefTask>, int64_t>(&CefPostDelayedTask));
}
