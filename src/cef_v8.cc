// Copyright (c) 2026 mrcingo. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include <unordered_map>

#include "include/cef_v8.h"

class PyCefV8Handler : public PyRefCounted<CefV8Handler>
{
public:
    bool
    Execute(const CefString& name, CefRefPtr<CefV8Value> object, const CefV8ValueList& arguments,
            CefRefPtr<CefV8Value>& retval, CefString& exception) override
    {
        PyCefRefPtr result(retval);
        PyCefString error(exception);

        return Override<bool>("Execute", name, object, arguments, &result, &error).value_or(false);
    }
};

class PyCefV8Accessor : public PyRefCounted<CefV8Accessor>
{
public:
    bool
    Get(const CefString& name, const CefRefPtr<CefV8Value> object, CefRefPtr<CefV8Value>& retval,
        CefString& exception) override
    {
        PyCefRefPtr result(retval);
        PyCefString error(exception);

        return Override<bool>("Get", name, object, &result, &error).value_or(false);
    }

    bool
    Set(const CefString& name, const CefRefPtr<CefV8Value> object, const CefRefPtr<CefV8Value> value,
        CefString& exception) override
    {
        PyCefString error(exception);

        return Override<bool>("Set", name, object, value, &error).value_or(false);
    }
};

class PyCefV8Interceptor : public PyRefCounted<CefV8Interceptor>
{
public:
    bool
    Get(const CefString& name, const CefRefPtr<CefV8Value> object, CefRefPtr<CefV8Value>& retval,
        CefString& exception) override
    {
        PyCefRefPtr result(retval);
        PyCefString error(exception);

        return Override<bool>("Get", name, object, &result, &error).value_or(false);
    }

    bool
    Get(int index, const CefRefPtr<CefV8Value> object, CefRefPtr<CefV8Value>& retval, CefString& exception) override
    {
        PyCefRefPtr result(retval);
        PyCefString error(exception);

        return Override<bool>("Get", index, object, &result, &error).value_or(false);
    }

    bool
    Set(const CefString& name, const CefRefPtr<CefV8Value> object, const CefRefPtr<CefV8Value> value,
        CefString& exception) override
    {
        PyCefString error(exception);

        return Override<bool>("Set", name, object, value, &error).value_or(false);
    }

    bool
    Set(int index, const CefRefPtr<CefV8Value> object, const CefRefPtr<CefV8Value> value, CefString& exception) override
    {
        PyCefString error(exception);

        return Override<bool>("Set", index, object, value, &error).value_or(false);
    }
};

// V8 uses the buffer of CreateArrayBuffer() until it calls ReleaseBuffer(), so the
// callback holds a view of the Python object until then and hands that object back.
class PyCefV8ArrayBufferReleaseCallback : public PyRefCounted<CefV8ArrayBufferReleaseCallback>
{
public:
    void
    ReleaseBuffer(void* buffer) override
    {
        py::gil_scoped_acquire gil;

        py::object view;

        if (auto found = views_.find(buffer); found != views_.end())
        {
            view = std::move(found->second);
            views_.erase(found);
        }

        Override("ReleaseBuffer", view ? view.attr("obj") : py::none());

        if (view)
            view.attr("release")();
    }

    void
    Hold(void* buffer, py::object view)
    {
        views_.emplace(buffer, std::move(view));
    }

private:
    std::unordered_multimap<void*, py::object> views_;
};

void
BindCefV8(py::module_& m)
{
    py::class_<CefV8Context, CefRefPtr<CefV8Context>>(m, "CefV8Context")
        .def_static("GetCurrentContext", &CefV8Context::GetCurrentContext)
        .def_static("GetEnteredContext", &CefV8Context::GetEnteredContext)
        .def_static("InContext",         &CefV8Context::InContext)
        .def("GetTaskRunner",            &CefV8Context::GetTaskRunner)
        .def("IsValid",                  &CefV8Context::IsValid)
        .def("GetBrowser",               &CefV8Context::GetBrowser)
        .def("GetFrame",                 &CefV8Context::GetFrame)
        .def("GetGlobal",                &CefV8Context::GetGlobal)
        .def("Enter",                    &CefV8Context::Enter)
        .def("Exit",                     &CefV8Context::Exit)
        .def("IsSame",                   &CefV8Context::IsSame)
        .def("Eval", [](CefV8Context& self, const CefString& code, const CefString& script_url, int start_line,
                        PyCefRefPtr& retval, PyCefRefPtr& exception)
        {
            CefRefPtr<CefV8Value>     value = retval.As<CefV8Value>();
            CefRefPtr<CefV8Exception> error = exception.As<CefV8Exception>();
            bool                      result;
            {
                py::gil_scoped_release release;
                result = self.Eval(code, script_url, start_line, value, error);
            }
            retval.Set(py::cast(value));
            exception.Set(py::cast(error));
            return result;
        });

    py::class_<CefV8Handler, PyCefV8Handler, CefRefPtr<CefV8Handler>>(m, "CefV8Handler")
        .def(py::init<>())
        .def("Execute", [](CefV8Handler& self, const CefString& name, CefRefPtr<CefV8Value> object,
                           const CefV8ValueList& arguments, PyCefRefPtr& retval, PyCefString& exception)
        {
            CefRefPtr<CefV8Value> value  = retval.As<CefV8Value>();
            bool                  result = self.Execute(name, object, arguments, value, exception.string);
            retval.Set(py::cast(value));
            return result;
        });

    py::class_<CefV8Accessor, PyCefV8Accessor, CefRefPtr<CefV8Accessor>>(m, "CefV8Accessor")
        .def(py::init<>())
        .def("Get", [](CefV8Accessor& self, const CefString& name, CefRefPtr<CefV8Value> object, PyCefRefPtr& retval,
                       PyCefString& exception)
        {
            CefRefPtr<CefV8Value> value  = retval.As<CefV8Value>();
            bool                  result = self.Get(name, object, value, exception.string);
            retval.Set(py::cast(value));
            return result;
        })
        .def("Set", [](CefV8Accessor& self, const CefString& name, CefRefPtr<CefV8Value> object,
                       CefRefPtr<CefV8Value> value, PyCefString& exception)
        {
            return self.Set(name, object, value, exception.string);
        });

    py::class_<CefV8Interceptor, PyCefV8Interceptor, CefRefPtr<CefV8Interceptor>>(m, "CefV8Interceptor")
        .def(py::init<>())
        .def("Get", [](CefV8Interceptor& self, const CefString& name, CefRefPtr<CefV8Value> object, PyCefRefPtr& retval,
                       PyCefString& exception)
        {
            CefRefPtr<CefV8Value> value  = retval.As<CefV8Value>();
            bool                  result = self.Get(name, object, value, exception.string);
            retval.Set(py::cast(value));
            return result;
        })
        .def("Get", [](CefV8Interceptor& self, int index, CefRefPtr<CefV8Value> object, PyCefRefPtr& retval,
                       PyCefString& exception)
        {
            CefRefPtr<CefV8Value> value  = retval.As<CefV8Value>();
            bool                  result = self.Get(index, object, value, exception.string);
            retval.Set(py::cast(value));
            return result;
        })
        .def("Set", [](CefV8Interceptor& self, const CefString& name, CefRefPtr<CefV8Value> object,
                       CefRefPtr<CefV8Value> value, PyCefString& exception)
        {
            return self.Set(name, object, value, exception.string);
        })
        .def("Set", [](CefV8Interceptor& self, int index, CefRefPtr<CefV8Value> object, CefRefPtr<CefV8Value> value,
                       PyCefString& exception)
        {
            return self.Set(index, object, value, exception.string);
        });

    py::class_<CefV8Exception, CefRefPtr<CefV8Exception>>(m, "CefV8Exception")
        .def("GetMessage",            &CefV8Exception::GetMessage)
        .def("GetSourceLine",         &CefV8Exception::GetSourceLine)
        .def("GetScriptResourceName", &CefV8Exception::GetScriptResourceName)
        .def("GetLineNumber",         &CefV8Exception::GetLineNumber)
        .def("GetStartPosition",      &CefV8Exception::GetStartPosition)
        .def("GetEndPosition",        &CefV8Exception::GetEndPosition)
        .def("GetStartColumn",        &CefV8Exception::GetStartColumn)
        .def("GetEndColumn",          &CefV8Exception::GetEndColumn);

    py::class_<CefV8ArrayBufferReleaseCallback, PyCefV8ArrayBufferReleaseCallback,
               CefRefPtr<CefV8ArrayBufferReleaseCallback>>(m, "CefV8ArrayBufferReleaseCallback")
        .def(py::init<>())
        .def("ReleaseBuffer", [](CefV8ArrayBufferReleaseCallback& self, std::optional<py::buffer> buffer)
        {
            self.ReleaseBuffer(buffer ? Buffer(*buffer, 0, true) : nullptr);
        });

    // Data() is the store's own memory, a memoryview of it keeps the store alive.
    py::class_<CefV8BackingStore, CefRefPtr<CefV8BackingStore>>(m, "CefV8BackingStore", py::buffer_protocol())
        .def_buffer([](CefV8BackingStore& self)
        {
            if (!self.Data())
                throw py::buffer_error("invalid backing store");

            return py::buffer_info(self.Data(), 1, "B", static_cast<py::ssize_t>(self.ByteLength()), false);
        })
        .def_static("Create", &CefV8BackingStore::Create)
        .def("Data",          [](py::object self) -> py::object
        {
            if (!self.cast<CefV8BackingStore&>().Data())
                return py::none();

            return py::memoryview(self);
        })
        .def("ByteLength",    &CefV8BackingStore::ByteLength)
        .def("IsValid",       &CefV8BackingStore::IsValid);

    // Same for an ArrayBuffer's data, it lives as long as the value.
    py::class_<CefV8Value, CefRefPtr<CefV8Value>> value(m, "CefV8Value", py::buffer_protocol());

    value
        .def_buffer([](CefV8Value& self)
        {
            if (!self.IsArrayBuffer() || !self.GetArrayBufferData())
                throw py::buffer_error("not an ArrayBuffer with data");

            return py::buffer_info(self.GetArrayBufferData(), 1, "B",
                                   static_cast<py::ssize_t>(self.GetArrayBufferByteLength()), false);
        })
        .def_static("CreateUndefined",   &CefV8Value::CreateUndefined)
        .def_static("CreateNull",        &CefV8Value::CreateNull)
        .def_static("CreateBool",        &CefV8Value::CreateBool)
        .def_static("CreateInt",         &CefV8Value::CreateInt)
        .def_static("CreateUInt",        &CefV8Value::CreateUInt)
        .def_static("CreateDouble",      &CefV8Value::CreateDouble)
        .def_static("CreateDate",        &CefV8Value::CreateDate)
        .def_static("CreateString",      &CefV8Value::CreateString)
        .def_static("CreateObject",      &CefV8Value::CreateObject)
        .def_static("CreateArray",       &CefV8Value::CreateArray)
        .def_static("CreateArrayBuffer", [](std::optional<py::buffer> buffer, size_t length,
                                            CefRefPtr<CefV8ArrayBufferReleaseCallback> release_callback)
        {
            if (!buffer)
                return CefV8Value::CreateArrayBuffer(nullptr, length, release_callback);

            py::memoryview view(*buffer);
            void*          data = Buffer(view, length, true);

            // Only Python implements the callback.
            if (release_callback)
                static_cast<PyCefV8ArrayBufferReleaseCallback*>(release_callback.get())->Hold(data, view);

            return CefV8Value::CreateArrayBuffer(data, length, release_callback);
        })
        .def_static("CreateArrayBufferWithCopy", [](std::optional<py::buffer> buffer, size_t length)
        {
            return CefV8Value::CreateArrayBufferWithCopy(buffer ? Buffer(*buffer, length, false) : nullptr, length);
        })
        .def_static("CreateArrayBufferFromBackingStore", &CefV8Value::CreateArrayBufferFromBackingStore)
        .def_static("CreateFunction",    &CefV8Value::CreateFunction)
        .def_static("CreatePromise",     &CefV8Value::CreatePromise)
        .def("IsValid",                  &CefV8Value::IsValid)
        .def("IsUndefined",              &CefV8Value::IsUndefined)
        .def("IsNull",                   &CefV8Value::IsNull)
        .def("IsBool",                   &CefV8Value::IsBool)
        .def("IsInt",                    &CefV8Value::IsInt)
        .def("IsUInt",                   &CefV8Value::IsUInt)
        .def("IsDouble",                 &CefV8Value::IsDouble)
        .def("IsDate",                   &CefV8Value::IsDate)
        .def("IsString",                 &CefV8Value::IsString)
        .def("IsObject",                 &CefV8Value::IsObject)
        .def("IsArray",                  &CefV8Value::IsArray)
        .def("IsArrayBuffer",            &CefV8Value::IsArrayBuffer)
        .def("IsFunction",               &CefV8Value::IsFunction)
        .def("IsPromise",                &CefV8Value::IsPromise)
        .def("IsSame",                   &CefV8Value::IsSame)
        .def("GetBoolValue",             &CefV8Value::GetBoolValue)
        .def("GetIntValue",              &CefV8Value::GetIntValue)
        .def("GetUIntValue",             &CefV8Value::GetUIntValue)
        .def("GetDoubleValue",           &CefV8Value::GetDoubleValue)
        .def("GetDateValue",             &CefV8Value::GetDateValue)
        .def("GetStringValue",           &CefV8Value::GetStringValue)
        .def("IsUserCreated",            &CefV8Value::IsUserCreated)
        .def("HasException",             &CefV8Value::HasException)
        .def("GetException",             &CefV8Value::GetException)
        .def("ClearException",           &CefV8Value::ClearException)
        .def("WillRethrowExceptions",    &CefV8Value::WillRethrowExceptions)
        .def("SetRethrowExceptions",     &CefV8Value::SetRethrowExceptions)
        .def("HasValue",                 py::overload_cast<const CefString&>(&CefV8Value::HasValue))
        .def("HasValue",                 py::overload_cast<int>(&CefV8Value::HasValue))
        .def("DeleteValue",              py::overload_cast<const CefString&>(&CefV8Value::DeleteValue))
        .def("DeleteValue",              py::overload_cast<int>(&CefV8Value::DeleteValue))
        .def("GetValue",                 py::overload_cast<const CefString&>(&CefV8Value::GetValue))
        .def("GetValue",                 py::overload_cast<int>(&CefV8Value::GetValue))
        .def("SetValue",                 py::overload_cast<const CefString&, CefRefPtr<CefV8Value>,
                                                           CefV8Value::PropertyAttribute>(&CefV8Value::SetValue))
        .def("SetValue",                 py::overload_cast<int, CefRefPtr<CefV8Value>>(&CefV8Value::SetValue))
        .def("SetValue",                 py::overload_cast<const CefString&, CefV8Value::PropertyAttribute>(
                                             &CefV8Value::SetValue))
        .def("GetKeys",                  ByReference(&CefV8Value::GetKeys))
        .def("SetUserData",              &CefV8Value::SetUserData)
        .def("GetUserData",              &CefV8Value::GetUserData)
        .def("GetExternallyAllocatedMemory",    &CefV8Value::GetExternallyAllocatedMemory)
        .def("AdjustExternallyAllocatedMemory", &CefV8Value::AdjustExternallyAllocatedMemory)
        .def("GetArrayLength",           &CefV8Value::GetArrayLength)
        .def("GetArrayBufferReleaseCallback", &CefV8Value::GetArrayBufferReleaseCallback)
        .def("NeuterArrayBuffer",        &CefV8Value::NeuterArrayBuffer)
        .def("GetArrayBufferByteLength", &CefV8Value::GetArrayBufferByteLength)
        .def("GetArrayBufferData",       [](py::object self) -> py::object
        {
            if (!self.cast<CefV8Value&>().GetArrayBufferData())
                return py::none();

            return py::memoryview(self);
        })
        .def("GetFunctionName",          &CefV8Value::GetFunctionName)
        .def("GetFunctionHandler",       &CefV8Value::GetFunctionHandler)
        .def("ExecuteFunction",          &CefV8Value::ExecuteFunction, py::call_guard<py::gil_scoped_release>())
        .def("ExecuteFunctionWithContext", &CefV8Value::ExecuteFunctionWithContext,
             py::call_guard<py::gil_scoped_release>())
        .def("ResolvePromise",           &CefV8Value::ResolvePromise)
        .def("RejectPromise",            &CefV8Value::RejectPromise);

    value.attr("PropertyAttribute") = m.attr("cef_v8_propertyattribute_t");

    py::class_<CefV8StackTrace, CefRefPtr<CefV8StackTrace>>(m, "CefV8StackTrace")
        .def_static("GetCurrent", &CefV8StackTrace::GetCurrent)
        .def("IsValid",           &CefV8StackTrace::IsValid)
        .def("GetFrameCount",     &CefV8StackTrace::GetFrameCount)
        .def("GetFrame",          &CefV8StackTrace::GetFrame);

    py::class_<CefV8StackFrame, CefRefPtr<CefV8StackFrame>>(m, "CefV8StackFrame")
        .def("IsValid",                  &CefV8StackFrame::IsValid)
        .def("GetScriptName",            &CefV8StackFrame::GetScriptName)
        .def("GetScriptNameOrSourceURL", &CefV8StackFrame::GetScriptNameOrSourceURL)
        .def("GetFunctionName",          &CefV8StackFrame::GetFunctionName)
        .def("GetLineNumber",            &CefV8StackFrame::GetLineNumber)
        .def("GetColumn",                &CefV8StackFrame::GetColumn)
        .def("IsEval",                   &CefV8StackFrame::IsEval)
        .def("IsConstructor",            &CefV8StackFrame::IsConstructor);

    m.attr("CefV8ValueList") = py::module_::import("builtins").attr("list")[value];

    m.def("CefRegisterExtension", &CefRegisterExtension);
}
