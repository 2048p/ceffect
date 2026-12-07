// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include <unordered_map>

#include "include/cef_v8.h"

class CefV8HandlerPyToCpp : public CefPyToCppRefCounted<CefV8Handler>
{
public:
    bool
    Execute(const CefString&       name,
            CefRefPtr<CefV8Value>  object,
            const CefV8ValueList&  arguments,
            CefRefPtr<CefV8Value>& retval,
            CefString&             exception) override
    {
        return Override<bool>(
            "Execute",
            name,
            object,
            arguments,
            CefPyOut(retval),
            CefPyOut(exception))
            .value_or(false);
    }
};

class CefV8AccessorPyToCpp : public CefPyToCppRefCounted<CefV8Accessor>
{
public:
    bool
    Get(const CefString&            name,
        const CefRefPtr<CefV8Value> object,
        CefRefPtr<CefV8Value>&      retval,
        CefString&                  exception) override
    {
        return Override<bool>(
            "Get",
            name,
            object,
            CefPyOut(retval),
            CefPyOut(exception))
            .value_or(false);
    }

    bool
    Set(const CefString&            name,
        const CefRefPtr<CefV8Value> object,
        const CefRefPtr<CefV8Value> value,
        CefString&                  exception) override
    {
        return Override<bool>(
            "Set",
            name,
            object,
            value,
            CefPyOut(exception))
            .value_or(false);
    }
};

class CefV8InterceptorPyToCpp : public CefPyToCppRefCounted<CefV8Interceptor>
{
public:
    bool
    Get(const CefString&            name,
        const CefRefPtr<CefV8Value> object,
        CefRefPtr<CefV8Value>&      retval,
        CefString&                  exception) override
    {
        return Override<bool>(
            "Get",
            name,
            object,
            CefPyOut(retval),
            CefPyOut(exception))
            .value_or(false);
    }

    bool
    Get(int                         index,
        const CefRefPtr<CefV8Value> object,
        CefRefPtr<CefV8Value>&      retval,
        CefString&                  exception) override
    {
        return Override<bool>(
            "Get",
            index,
            object,
            CefPyOut(retval),
            CefPyOut(exception))
            .value_or(false);
    }

    bool
    Set(const CefString&            name,
        const CefRefPtr<CefV8Value> object,
        const CefRefPtr<CefV8Value> value,
        CefString&                  exception) override
    {
        return Override<bool>(
            "Set",
            name,
            object,
            value,
            CefPyOut(exception))
            .value_or(false);
    }

    bool
    Set(int                         index,
        const CefRefPtr<CefV8Value> object,
        const CefRefPtr<CefV8Value> value,
        CefString&                  exception) override
    {
        return Override<bool>(
            "Set",
            index,
            object,
            value,
            CefPyOut(exception))
            .value_or(false);
    }
};

// V8 uses the buffer until ReleaseBuffer(), the callback holds it until then.
class CefV8ArrayBufferReleaseCallbackPyToCpp
    : public CefPyToCppRefCounted<CefV8ArrayBufferReleaseCallback>
{
public:
    void
    ReleaseBuffer(void* buffer) override
    {
        py::gil_scoped_acquire gil;

        auto held_view = views_.find(buffer);

        if (held_view == views_.end())
        {
            Override("ReleaseBuffer", py::none());
            return;
        }

        py::object buffer_view = std::move(held_view->second);

        views_.erase(held_view);

        Override("ReleaseBuffer", buffer_view.attr("obj"));
        buffer_view.attr("release")();
    }

    void
    Hold(void* buffer, py::object buffer_view)
    {
        views_.emplace(buffer, std::move(buffer_view));
    }

private:
    std::unordered_multimap<void*, py::object> views_;
};

// V8 uses the buffer until the callback's ReleaseBuffer(), without one it
// never says when it's done and the buffer stays for good. Only Python
// implements the callback.
static CefRefPtr<CefV8Value>
CreateArrayBuffer(std::optional<py::buffer>                  buffer,
                  size_t                                     length,
                  CefRefPtr<CefV8ArrayBufferReleaseCallback> release_callback)
{
    if (!buffer)
        return CefV8Value::CreateArrayBuffer(
            nullptr,
            length,
            release_callback);

    py::memoryview    buffer_view(*buffer);
    CefPyBuffer<void> buffer_data = buffer_view.cast<CefPyBuffer<void>>();

    buffer_data.CheckSize(length);

    CefRefPtr<CefV8Value> array_buffer = CefV8Value::CreateArrayBuffer(
        buffer_data,
        length,
        release_callback);

    if (!array_buffer)
        return nullptr;

    if (!release_callback)
    {
        buffer_view.release();
        return array_buffer;
    }

    static_cast<CefV8ArrayBufferReleaseCallbackPyToCpp*>(
        release_callback.get())
        ->Hold(buffer_data, buffer_view);

    return array_buffer;
}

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
        .def("Eval",                     CefPyWrap<py::gil_scoped_release>(&CefV8Context::Eval));

    py::class_<
        CefV8Handler,
        CefV8HandlerPyToCpp,
        CefRefPtr<CefV8Handler>>(m, "CefV8Handler")
        .def(py::init<>())
        .def("Execute", CefPyWrap(&CefV8Handler::Execute));

    py::class_<
        CefV8Accessor,
        CefV8AccessorPyToCpp,
        CefRefPtr<CefV8Accessor>>(m, "CefV8Accessor")
        .def(py::init<>())
        .def("Get", CefPyWrap(&CefV8Accessor::Get))
        .def("Set", CefPyWrap(&CefV8Accessor::Set));

    py::class_<
        CefV8Interceptor,
        CefV8InterceptorPyToCpp,
        CefRefPtr<CefV8Interceptor>>(m, "CefV8Interceptor")
        .def(py::init<>())
        .def(
            "Get",
            CefPyWrap(py::overload_cast<
                const CefString&,
                CefRefPtr<CefV8Value>,
                CefRefPtr<CefV8Value>&,
                CefString&>(&CefV8Interceptor::Get)))
        .def(
            "Get",
            CefPyWrap(py::overload_cast<
                int,
                CefRefPtr<CefV8Value>,
                CefRefPtr<CefV8Value>&,
                CefString&>(&CefV8Interceptor::Get)))
        .def(
            "Set",
            CefPyWrap(py::overload_cast<
                const CefString&,
                CefRefPtr<CefV8Value>,
                CefRefPtr<CefV8Value>,
                CefString&>(&CefV8Interceptor::Set)))
        .def(
            "Set",
            CefPyWrap(py::overload_cast<
                int,
                CefRefPtr<CefV8Value>,
                CefRefPtr<CefV8Value>,
                CefString&>(&CefV8Interceptor::Set)));

    py::class_<CefV8Exception, CefRefPtr<CefV8Exception>>(m, "CefV8Exception")
        .def("GetMessage",            &CefV8Exception::GetMessage)
        .def("GetSourceLine",         &CefV8Exception::GetSourceLine)
        .def("GetScriptResourceName", &CefV8Exception::GetScriptResourceName)
        .def("GetLineNumber",         &CefV8Exception::GetLineNumber)
        .def("GetStartPosition",      &CefV8Exception::GetStartPosition)
        .def("GetEndPosition",        &CefV8Exception::GetEndPosition)
        .def("GetStartColumn",        &CefV8Exception::GetStartColumn)
        .def("GetEndColumn",          &CefV8Exception::GetEndColumn);

    py::class_<
        CefV8ArrayBufferReleaseCallback,
        CefV8ArrayBufferReleaseCallbackPyToCpp,
        CefRefPtr<CefV8ArrayBufferReleaseCallback>>(
        m, "CefV8ArrayBufferReleaseCallback")
        .def(py::init<>())
        .def(
            "ReleaseBuffer",
            CefPyWrap(&CefV8ArrayBufferReleaseCallback::ReleaseBuffer));

    py::class_<
        CefV8BackingStore,
        CefRefPtr<CefV8BackingStore>>(
        m, "CefV8BackingStore", py::buffer_protocol())
        .def_buffer(CefPyBufferOf(
            &CefV8BackingStore::Data,
            &CefV8BackingStore::ByteLength,
            false,
            "invalid backing store"))
        .def_static("Create", &CefV8BackingStore::Create)
        .def("Data",          CefPyMemoryOf(&CefV8BackingStore::Data))
        .def("ByteLength",    &CefV8BackingStore::ByteLength)
        .def("IsValid",       &CefV8BackingStore::IsValid);

    using PropertyAttribute = CefV8Value::PropertyAttribute;

    py::class_<
        CefV8Value,
        CefRefPtr<CefV8Value>> v8_value(m, "CefV8Value", py::buffer_protocol());

    v8_value
        .def_buffer([](CefV8Value& self)
        {
            if (!self.IsArrayBuffer())
                throw py::buffer_error("not an ArrayBuffer with data");

            if (!self.GetArrayBufferData())
                throw py::buffer_error("not an ArrayBuffer with data");

            return py::buffer_info(
                self.GetArrayBufferData(),
                1,
                "B",
                static_cast<py::ssize_t>(self.GetArrayBufferByteLength()),
                false);
        })
        .def_static("CreateUndefined",                   &CefV8Value::CreateUndefined)
        .def_static("CreateNull",                        &CefV8Value::CreateNull)
        .def_static("CreateBool",                        &CefV8Value::CreateBool)
        .def_static("CreateInt",                         &CefV8Value::CreateInt)
        .def_static("CreateUInt",                        &CefV8Value::CreateUInt)
        .def_static("CreateDouble",                      &CefV8Value::CreateDouble)
        .def_static("CreateDate",                        &CefV8Value::CreateDate)
        .def_static("CreateString",                      &CefV8Value::CreateString)
        .def_static("CreateObject",                      &CefV8Value::CreateObject)
        .def_static("CreateArray",                       &CefV8Value::CreateArray)
        .def_static("CreateArrayBuffer",                 &CreateArrayBuffer)
        .def_static("CreateArrayBufferFromBackingStore", &CefV8Value::CreateArrayBufferFromBackingStore)
        .def_static("CreateFunction",                    &CefV8Value::CreateFunction)
        .def_static("CreatePromise",                     &CefV8Value::CreatePromise)
        .def("IsValid",                                  &CefV8Value::IsValid)
        .def("IsUndefined",                              &CefV8Value::IsUndefined)
        .def("IsNull",                                   &CefV8Value::IsNull)
        .def("IsBool",                                   &CefV8Value::IsBool)
        .def("IsInt",                                    &CefV8Value::IsInt)
        .def("IsUInt",                                   &CefV8Value::IsUInt)
        .def("IsDouble",                                 &CefV8Value::IsDouble)
        .def("IsDate",                                   &CefV8Value::IsDate)
        .def("IsString",                                 &CefV8Value::IsString)
        .def("IsObject",                                 &CefV8Value::IsObject)
        .def("IsArray",                                  &CefV8Value::IsArray)
        .def("IsArrayBuffer",                            &CefV8Value::IsArrayBuffer)
        .def("IsFunction",                               &CefV8Value::IsFunction)
        .def("IsPromise",                                &CefV8Value::IsPromise)
        .def("IsSame",                                   &CefV8Value::IsSame)
        .def("GetBoolValue",                             &CefV8Value::GetBoolValue)
        .def("GetIntValue",                              &CefV8Value::GetIntValue)
        .def("GetUIntValue",                             &CefV8Value::GetUIntValue)
        .def("GetDoubleValue",                           &CefV8Value::GetDoubleValue)
        .def("GetDateValue",                             &CefV8Value::GetDateValue)
        .def("GetStringValue",                           &CefV8Value::GetStringValue)
        .def("IsUserCreated",                            &CefV8Value::IsUserCreated)
        .def("HasException",                             &CefV8Value::HasException)
        .def("GetException",                             &CefV8Value::GetException)
        .def("ClearException",                           &CefV8Value::ClearException)
        .def("WillRethrowExceptions",                    &CefV8Value::WillRethrowExceptions)
        .def("SetRethrowExceptions",                     &CefV8Value::SetRethrowExceptions)
        .def("GetKeys",                                  CefPyWrap(&CefV8Value::GetKeys))
        .def("SetUserData",                              &CefV8Value::SetUserData)
        .def("GetUserData",                              &CefV8Value::GetUserData)
        .def("GetExternallyAllocatedMemory",             &CefV8Value::GetExternallyAllocatedMemory)
        .def("AdjustExternallyAllocatedMemory",          &CefV8Value::AdjustExternallyAllocatedMemory)
        .def("GetArrayLength",                           &CefV8Value::GetArrayLength)
        .def("GetArrayBufferReleaseCallback",            &CefV8Value::GetArrayBufferReleaseCallback)
        .def("NeuterArrayBuffer",                        &CefV8Value::NeuterArrayBuffer)
        .def("GetArrayBufferByteLength",                 &CefV8Value::GetArrayBufferByteLength)
        .def("GetArrayBufferData",                       CefPyMemoryOf(&CefV8Value::GetArrayBufferData))
        .def("GetFunctionName",                          &CefV8Value::GetFunctionName)
        .def("GetFunctionHandler",                       &CefV8Value::GetFunctionHandler)
        .def("ResolvePromise",                           &CefV8Value::ResolvePromise)
        .def("RejectPromise",                            &CefV8Value::RejectPromise)
        .def_static(
            "CreateArrayBufferWithCopy",
            [](CefPyBuffer<const void> buffer, size_t length)
            {
                buffer.CheckSize(length);

                return CefV8Value::CreateArrayBufferWithCopy(
                    const_cast<void*>(buffer.data),
                    length);
            })
        .def(
            "HasValue",
            py::overload_cast<const CefString&>(&CefV8Value::HasValue))
        .def(
            "HasValue",
            py::overload_cast<int>(&CefV8Value::HasValue))
        .def(
            "DeleteValue",
            py::overload_cast<const CefString&>(&CefV8Value::DeleteValue))
        .def(
            "DeleteValue",
            py::overload_cast<int>(&CefV8Value::DeleteValue))
        .def(
            "GetValue",
            py::overload_cast<const CefString&>(&CefV8Value::GetValue))
        .def(
            "GetValue",
            py::overload_cast<int>(&CefV8Value::GetValue))
        .def(
            "SetValue",
            py::overload_cast<
                const CefString&,
                CefRefPtr<CefV8Value>,
                PropertyAttribute>(&CefV8Value::SetValue))
        .def(
            "SetValue",
            py::overload_cast<
                int,
                CefRefPtr<CefV8Value>>(&CefV8Value::SetValue))
        .def(
            "SetValue",
            py::overload_cast<
                const CefString&,
                PropertyAttribute>(&CefV8Value::SetValue))
        .def(
            "ExecuteFunction",
            &CefV8Value::ExecuteFunction,
            py::call_guard<py::gil_scoped_release>())
        .def(
            "ExecuteFunctionWithContext",
            &CefV8Value::ExecuteFunctionWithContext,
            py::call_guard<py::gil_scoped_release>());

    v8_value.attr("PropertyAttribute") = m.attr("cef_v8_propertyattribute_t");

    py::class_<
        CefV8StackTrace,
        CefRefPtr<CefV8StackTrace>>(m, "CefV8StackTrace")
        .def_static("GetCurrent", &CefV8StackTrace::GetCurrent)
        .def("IsValid",           &CefV8StackTrace::IsValid)
        .def("GetFrameCount",     &CefV8StackTrace::GetFrameCount)
        .def("GetFrame",          &CefV8StackTrace::GetFrame);

    py::class_<
        CefV8StackFrame,
        CefRefPtr<CefV8StackFrame>>(m, "CefV8StackFrame")
        .def("IsValid",                  &CefV8StackFrame::IsValid)
        .def("GetScriptName",            &CefV8StackFrame::GetScriptName)
        .def("GetScriptNameOrSourceURL", &CefV8StackFrame::GetScriptNameOrSourceURL)
        .def("GetFunctionName",          &CefV8StackFrame::GetFunctionName)
        .def("GetLineNumber",            &CefV8StackFrame::GetLineNumber)
        .def("GetColumn",                &CefV8StackFrame::GetColumn)
        .def("IsEval",                   &CefV8StackFrame::IsEval)
        .def("IsConstructor",            &CefV8StackFrame::IsConstructor);

    m.attr("CefV8ValueList") = py::module_::import("builtins")
        .attr("list")[v8_value];

    m.def("CefRegisterExtension", &CefRegisterExtension);
}
