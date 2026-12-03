#include "cef_python.h"

#include "include/cef_task.h"

// A Python callable is the base::OnceClosure of these overloads, same as CEF's
// own CefClosureTask.
class CefClosureTask : public CefTask
{
public:
    explicit CefClosureTask(py::function closure)
        : closure_(std::move(closure))
    {
    }

    ~CefClosureTask() override
    {
        if (closure_)
        {
            py::gil_scoped_acquire gil;
            closure_ = {};
        }
    }

    void
    Execute() override
    {
        py::gil_scoped_acquire gil;

        try
        {
            std::exchange(closure_, {})();
        }
        catch (py::error_already_set& error)
        {
            error.discard_as_unraisable("CefClosureTask");
        }
    }

private:
    py::function closure_;

    IMPLEMENT_REFCOUNTING(CefClosureTask);
};

CefRefPtr<CefTask>
CefCreateClosureTask(py::function closure)
{
    return new CefClosureTask(std::move(closure));
}

void
BindCefClosureTask(py::module_& m)
{
    m.def("CefCreateClosureTask", &CefCreateClosureTask);

    m.def("CefPostTask", [](CefThreadId threadId, py::function closure)
    {
        return CefPostTask(threadId, CefCreateClosureTask(std::move(closure)));
    });

    m.def("CefPostDelayedTask", [](CefThreadId threadId, py::function closure, int64_t delay_ms)
    {
        return CefPostDelayedTask(threadId, CefCreateClosureTask(std::move(closure)), delay_ms);
    });
}
