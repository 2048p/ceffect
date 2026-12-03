#include "cef_python.h"

#include "include/internal/cef_types_wrappers.h"

void
BindCefTypes(py::module_& m)
{
    py::native_enum<cef_log_severity_t>(m, "cef_log_severity_t", "enum.IntEnum")
        .value("LOGSEVERITY_DEFAULT", LOGSEVERITY_DEFAULT)
        .value("LOGSEVERITY_VERBOSE", LOGSEVERITY_VERBOSE)
        .value("LOGSEVERITY_DEBUG",   LOGSEVERITY_DEBUG)
        .value("LOGSEVERITY_INFO",    LOGSEVERITY_INFO)
        .value("LOGSEVERITY_WARNING", LOGSEVERITY_WARNING)
        .value("LOGSEVERITY_ERROR",   LOGSEVERITY_ERROR)
        .value("LOGSEVERITY_FATAL",   LOGSEVERITY_FATAL)
        .value("LOGSEVERITY_DISABLE", LOGSEVERITY_DISABLE)
        .export_values()
        .finalize();

    py::native_enum<cef_log_items_t>(m, "cef_log_items_t", "enum.IntFlag")
        .value("LOG_ITEMS_DEFAULT",          LOG_ITEMS_DEFAULT)
        .value("LOG_ITEMS_NONE",             LOG_ITEMS_NONE)
        .value("LOG_ITEMS_FLAG_PROCESS_ID",  LOG_ITEMS_FLAG_PROCESS_ID)
        .value("LOG_ITEMS_FLAG_THREAD_ID",   LOG_ITEMS_FLAG_THREAD_ID)
        .value("LOG_ITEMS_FLAG_TIME_STAMP",  LOG_ITEMS_FLAG_TIME_STAMP)
        .value("LOG_ITEMS_FLAG_TICK_COUNT",  LOG_ITEMS_FLAG_TICK_COUNT)
        .export_values()
        .finalize();

    py::native_enum<cef_state_t>(m, "cef_state_t", "enum.IntEnum")
        .value("STATE_DEFAULT",  STATE_DEFAULT)
        .value("STATE_ENABLED",  STATE_ENABLED)
        .value("STATE_DISABLED", STATE_DISABLED)
        .export_values()
        .finalize();

    py::native_enum<cef_runtime_style_t>(m, "cef_runtime_style_t", "enum.IntEnum")
        .value("CEF_RUNTIME_STYLE_DEFAULT", CEF_RUNTIME_STYLE_DEFAULT)
        .value("CEF_RUNTIME_STYLE_CHROME",  CEF_RUNTIME_STYLE_CHROME)
        .value("CEF_RUNTIME_STYLE_ALLOY",   CEF_RUNTIME_STYLE_ALLOY)
        .export_values()
        .finalize();

    py::native_enum<cef_errorcode_t> errorcode(m, "cef_errorcode_t", "enum.IntEnum");
    errorcode.value("ERR_NONE", ERR_NONE);
#define NET_ERROR(label, value) errorcode.value("ERR_" #label, ERR_##label);
#include "include/base/internal/cef_net_error_list.h"
#undef NET_ERROR
    errorcode.export_values().finalize();

    py::class_<CefRect>(m, "CefRect")
        .def(py::init<>())
        .def(py::init<int, int, int, int>())
        .def_readwrite("x",      &CefRect::x)
        .def_readwrite("y",      &CefRect::y)
        .def_readwrite("width",  &CefRect::width)
        .def_readwrite("height", &CefRect::height)
        .def("IsEmpty",  &CefRect::IsEmpty)
        .def("Set",      &CefRect::Set)
        .def("Contains", py::overload_cast<int, int>(&CefRect::Contains, py::const_));

    CefClass<CefSettings>(m, "CefSettings")
        .def(py::init<>())
        .def_readwrite("no_sandbox",                          &CefSettings::no_sandbox)
        .def_string   ("browser_subprocess_path",             &CefSettings::browser_subprocess_path)
        .def_string   ("framework_dir_path",                  &CefSettings::framework_dir_path)
        .def_string   ("main_bundle_path",                    &CefSettings::main_bundle_path)
        .def_readwrite("multi_threaded_message_loop",         &CefSettings::multi_threaded_message_loop)
        .def_readwrite("external_message_pump",               &CefSettings::external_message_pump)
        .def_readwrite("windowless_rendering_enabled",        &CefSettings::windowless_rendering_enabled)
        .def_readwrite("command_line_args_disabled",          &CefSettings::command_line_args_disabled)
        .def_string   ("cache_path",                          &CefSettings::cache_path)
        .def_string   ("root_cache_path",                     &CefSettings::root_cache_path)
        .def_readwrite("persist_session_cookies",             &CefSettings::persist_session_cookies)
        .def_string   ("user_agent",                          &CefSettings::user_agent)
        .def_string   ("user_agent_product",                  &CefSettings::user_agent_product)
        .def_string   ("locale",                              &CefSettings::locale)
        .def_string   ("log_file",                            &CefSettings::log_file)
        .def_readwrite("log_severity",                        &CefSettings::log_severity)
        .def_readwrite("log_items",                           &CefSettings::log_items)
        .def_string   ("javascript_flags",                    &CefSettings::javascript_flags)
        .def_string   ("resources_dir_path",                  &CefSettings::resources_dir_path)
        .def_string   ("locales_dir_path",                    &CefSettings::locales_dir_path)
        .def_readwrite("remote_debugging_port",               &CefSettings::remote_debugging_port)
        .def_readwrite("uncaught_exception_stack_size",       &CefSettings::uncaught_exception_stack_size)
        .def_readwrite("background_color",                    &CefSettings::background_color)
        .def_string   ("accept_language_list",                &CefSettings::accept_language_list)
        .def_string   ("cookieable_schemes_list",             &CefSettings::cookieable_schemes_list)
        .def_readwrite("cookieable_schemes_exclude_defaults", &CefSettings::cookieable_schemes_exclude_defaults)
        .def_string   ("chrome_policy_id",                    &CefSettings::chrome_policy_id)
        .def_readwrite("chrome_app_icon_id",                  &CefSettings::chrome_app_icon_id)
        .def_readwrite("disable_signal_handlers",             &CefSettings::disable_signal_handlers)
        .def_readwrite("use_views_default_popup",             &CefSettings::use_views_default_popup);

    CefClass<CefBrowserSettings>(m, "CefBrowserSettings")
        .def(py::init<>())
        .def_readwrite("windowless_frame_rate",          &CefBrowserSettings::windowless_frame_rate)
        .def_string   ("standard_font_family",           &CefBrowserSettings::standard_font_family)
        .def_string   ("fixed_font_family",              &CefBrowserSettings::fixed_font_family)
        .def_string   ("serif_font_family",              &CefBrowserSettings::serif_font_family)
        .def_string   ("sans_serif_font_family",         &CefBrowserSettings::sans_serif_font_family)
        .def_string   ("cursive_font_family",            &CefBrowserSettings::cursive_font_family)
        .def_string   ("fantasy_font_family",            &CefBrowserSettings::fantasy_font_family)
        .def_readwrite("default_font_size",              &CefBrowserSettings::default_font_size)
        .def_readwrite("default_fixed_font_size",        &CefBrowserSettings::default_fixed_font_size)
        .def_readwrite("minimum_font_size",              &CefBrowserSettings::minimum_font_size)
        .def_readwrite("minimum_logical_font_size",      &CefBrowserSettings::minimum_logical_font_size)
        .def_string   ("default_encoding",               &CefBrowserSettings::default_encoding)
        .def_readwrite("remote_fonts",                   &CefBrowserSettings::remote_fonts)
        .def_readwrite("javascript",                     &CefBrowserSettings::javascript)
        .def_readwrite("javascript_close_windows",       &CefBrowserSettings::javascript_close_windows)
        .def_readwrite("javascript_access_clipboard",    &CefBrowserSettings::javascript_access_clipboard)
        .def_readwrite("javascript_dom_paste",           &CefBrowserSettings::javascript_dom_paste)
        .def_readwrite("image_loading",                  &CefBrowserSettings::image_loading)
        .def_readwrite("image_shrink_standalone_to_fit", &CefBrowserSettings::image_shrink_standalone_to_fit)
        .def_readwrite("text_area_resize",               &CefBrowserSettings::text_area_resize)
        .def_readwrite("tab_to_links",                   &CefBrowserSettings::tab_to_links)
        .def_readwrite("local_storage",                  &CefBrowserSettings::local_storage)
        .def_readwrite("databases_deprecated",           &CefBrowserSettings::databases_deprecated)
        .def_readwrite("webgl",                          &CefBrowserSettings::webgl)
        .def_readwrite("background_color",               &CefBrowserSettings::background_color)
        .def_readwrite("chrome_status_bubble",           &CefBrowserSettings::chrome_status_bubble)
        .def_readwrite("chrome_zoom_bubble",             &CefBrowserSettings::chrome_zoom_bubble)
        .def_readwrite("ax_viewport_collapse",           &CefBrowserSettings::ax_viewport_collapse);
}
