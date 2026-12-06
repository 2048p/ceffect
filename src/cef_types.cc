// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include <pybind11/operators.h>

#include "include/internal/cef_types_wrappers.h"
#include "python/main_script.h"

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
#define NET_ERROR(label, code) errorcode.value("ERR_" #label, ERR_##label);
#include "include/base/internal/cef_net_error_list.h"
#undef NET_ERROR
    errorcode.export_values().finalize();

    py::native_enum<cef_transition_type_t>(m, "cef_transition_type_t", "enum.IntFlag")
        .value("TT_LINK",                 TT_LINK)
        .value("TT_EXPLICIT",             TT_EXPLICIT)
        .value("TT_AUTO_BOOKMARK",        TT_AUTO_BOOKMARK)
        .value("TT_AUTO_SUBFRAME",        TT_AUTO_SUBFRAME)
        .value("TT_MANUAL_SUBFRAME",      TT_MANUAL_SUBFRAME)
        .value("TT_GENERATED",            TT_GENERATED)
        .value("TT_AUTO_TOPLEVEL",        TT_AUTO_TOPLEVEL)
        .value("TT_FORM_SUBMIT",          TT_FORM_SUBMIT)
        .value("TT_RELOAD",               TT_RELOAD)
        .value("TT_KEYWORD",              TT_KEYWORD)
        .value("TT_KEYWORD_GENERATED",    TT_KEYWORD_GENERATED)
        .value("TT_NUM_VALUES",           TT_NUM_VALUES)
        .value("TT_SOURCE_MASK",          TT_SOURCE_MASK)
        .value("TT_BLOCKED_FLAG",         TT_BLOCKED_FLAG)
        .value("TT_FORWARD_BACK_FLAG",    TT_FORWARD_BACK_FLAG)
        .value("TT_DIRECT_LOAD_FLAG",     TT_DIRECT_LOAD_FLAG)
        .value("TT_HOME_PAGE_FLAG",       TT_HOME_PAGE_FLAG)
        .value("TT_FROM_API_FLAG",        TT_FROM_API_FLAG)
        .value("TT_CHAIN_START_FLAG",     TT_CHAIN_START_FLAG)
        .value("TT_CHAIN_END_FLAG",       TT_CHAIN_END_FLAG)
        .value("TT_CLIENT_REDIRECT_FLAG", TT_CLIENT_REDIRECT_FLAG)
        .value("TT_SERVER_REDIRECT_FLAG", TT_SERVER_REDIRECT_FLAG)
        .value("TT_IS_REDIRECT_MASK",     TT_IS_REDIRECT_MASK)
        .value("TT_QUALIFIER_MASK",       TT_QUALIFIER_MASK)
        .export_values()
        .finalize();

    py::native_enum<cef_uri_unescape_rule_t>(m, "cef_uri_unescape_rule_t", "enum.IntFlag")
        .value("UU_NONE",                                     UU_NONE)
        .value("UU_NORMAL",                                   UU_NORMAL)
        .value("UU_SPACES",                                   UU_SPACES)
        .value("UU_PATH_SEPARATORS",                          UU_PATH_SEPARATORS)
        .value("UU_URL_SPECIAL_CHARS_EXCEPT_PATH_SEPARATORS", UU_URL_SPECIAL_CHARS_EXCEPT_PATH_SEPARATORS)
        .value("UU_REPLACE_PLUS_WITH_SPACE",                  UU_REPLACE_PLUS_WITH_SPACE)
        .export_values()
        .finalize();

    py::native_enum<cef_thread_id_t>(m, "cef_thread_id_t", "enum.IntEnum")
        .value("TID_UI",                 TID_UI)
        .value("TID_FILE_BACKGROUND",    TID_FILE_BACKGROUND)
        .value("TID_FILE_USER_VISIBLE",  TID_FILE_USER_VISIBLE)
        .value("TID_FILE_USER_BLOCKING", TID_FILE_USER_BLOCKING)
        .value("TID_PROCESS_LAUNCHER",   TID_PROCESS_LAUNCHER)
        .value("TID_IO",                 TID_IO)
        .value("TID_RENDERER",           TID_RENDERER)
        .value("TID_NUM_VALUES",         TID_NUM_VALUES)
        .export_values()
        .finalize();

    py::native_enum<cef_chrome_toolbar_type_t>(m, "cef_chrome_toolbar_type_t", "enum.IntEnum")
        .value("CEF_CTT_UNKNOWN",    CEF_CTT_UNKNOWN)
        .value("CEF_CTT_NONE",       CEF_CTT_NONE)
        .value("CEF_CTT_NORMAL",     CEF_CTT_NORMAL)
        .value("CEF_CTT_LOCATION",   CEF_CTT_LOCATION)
        .value("CEF_CTT_NUM_VALUES", CEF_CTT_NUM_VALUES)
        .export_values()
        .finalize();

    py::native_enum<cef_show_state_t>(m, "cef_show_state_t", "enum.IntEnum")
        .value("CEF_SHOW_STATE_NORMAL",     CEF_SHOW_STATE_NORMAL)
        .value("CEF_SHOW_STATE_MINIMIZED",  CEF_SHOW_STATE_MINIMIZED)
        .value("CEF_SHOW_STATE_MAXIMIZED",  CEF_SHOW_STATE_MAXIMIZED)
        .value("CEF_SHOW_STATE_FULLSCREEN", CEF_SHOW_STATE_FULLSCREEN)
        .value("CEF_SHOW_STATE_HIDDEN",     CEF_SHOW_STATE_HIDDEN)
        .value("CEF_SHOW_STATE_NUM_VALUES", CEF_SHOW_STATE_NUM_VALUES)
        .export_values()
        .finalize();

    py::native_enum<cef_gesture_command_t>(m, "cef_gesture_command_t", "enum.IntEnum")
        .value("CEF_GESTURE_COMMAND_BACK",    CEF_GESTURE_COMMAND_BACK)
        .value("CEF_GESTURE_COMMAND_FORWARD", CEF_GESTURE_COMMAND_FORWARD)
        .export_values()
        .finalize();

    py::native_enum<cef_scheme_options_t>(m, "cef_scheme_options_t", "enum.IntFlag")
        .value("CEF_SCHEME_OPTION_NONE",             CEF_SCHEME_OPTION_NONE)
        .value("CEF_SCHEME_OPTION_STANDARD",         CEF_SCHEME_OPTION_STANDARD)
        .value("CEF_SCHEME_OPTION_LOCAL",            CEF_SCHEME_OPTION_LOCAL)
        .value("CEF_SCHEME_OPTION_DISPLAY_ISOLATED", CEF_SCHEME_OPTION_DISPLAY_ISOLATED)
        .value("CEF_SCHEME_OPTION_SECURE",           CEF_SCHEME_OPTION_SECURE)
        .value("CEF_SCHEME_OPTION_CORS_ENABLED",     CEF_SCHEME_OPTION_CORS_ENABLED)
        .value("CEF_SCHEME_OPTION_CSP_BYPASSING",    CEF_SCHEME_OPTION_CSP_BYPASSING)
        .value("CEF_SCHEME_OPTION_FETCH_ENABLED",    CEF_SCHEME_OPTION_FETCH_ENABLED)
        .export_values()
        .finalize();

    py::native_enum<cef_referrer_policy_t>(m, "cef_referrer_policy_t", "enum.IntEnum")
        .value("REFERRER_POLICY_CLEAR_REFERRER_ON_TRANSITION_FROM_SECURE_TO_INSECURE",    REFERRER_POLICY_CLEAR_REFERRER_ON_TRANSITION_FROM_SECURE_TO_INSECURE)
        .value("REFERRER_POLICY_DEFAULT",                                                 REFERRER_POLICY_DEFAULT)
        .value("REFERRER_POLICY_REDUCE_REFERRER_GRANULARITY_ON_TRANSITION_CROSS_ORIGIN",  REFERRER_POLICY_REDUCE_REFERRER_GRANULARITY_ON_TRANSITION_CROSS_ORIGIN)
        .value("REFERRER_POLICY_ORIGIN_ONLY_ON_TRANSITION_CROSS_ORIGIN",                  REFERRER_POLICY_ORIGIN_ONLY_ON_TRANSITION_CROSS_ORIGIN)
        .value("REFERRER_POLICY_NEVER_CLEAR_REFERRER",                                    REFERRER_POLICY_NEVER_CLEAR_REFERRER)
        .value("REFERRER_POLICY_ORIGIN",                                                  REFERRER_POLICY_ORIGIN)
        .value("REFERRER_POLICY_CLEAR_REFERRER_ON_TRANSITION_CROSS_ORIGIN",               REFERRER_POLICY_CLEAR_REFERRER_ON_TRANSITION_CROSS_ORIGIN)
        .value("REFERRER_POLICY_ORIGIN_CLEAR_ON_TRANSITION_FROM_SECURE_TO_INSECURE",      REFERRER_POLICY_ORIGIN_CLEAR_ON_TRANSITION_FROM_SECURE_TO_INSECURE)
        .value("REFERRER_POLICY_NO_REFERRER",                                             REFERRER_POLICY_NO_REFERRER)
        .value("REFERRER_POLICY_NUM_VALUES",                                              REFERRER_POLICY_NUM_VALUES)
        .export_values()
        .finalize();

    py::class_<CefPoint>(m, "CefPoint")
        .def(py::init<>())
        .def(py::init<int, int>())
        .def_readwrite("x", &CefPoint::x)
        .def_readwrite("y", &CefPoint::y)
        .def("IsEmpty", &CefPoint::IsEmpty)
        .def("Set",     &CefPoint::Set)
        .def(py::self == py::self)
        .def(py::self != py::self);

    py::class_<CefRect>(m, "CefRect")
        .def(py::init<>())
        .def(py::init<int, int, int, int>())
        .def_readwrite("x",      &CefRect::x)
        .def_readwrite("y",      &CefRect::y)
        .def_readwrite("width",  &CefRect::width)
        .def_readwrite("height", &CefRect::height)
        .def("IsEmpty",  &CefRect::IsEmpty)
        .def("Set",      &CefRect::Set)
        .def("Contains", py::overload_cast<int, int>(&CefRect::Contains, py::const_))
        .def("Contains", py::overload_cast<const CefPoint&>(&CefRect::Contains, py::const_))
        .def(py::self == py::self)
        .def(py::self != py::self);

    py::class_<CefSize>(m, "CefSize")
        .def(py::init<>())
        .def(py::init<int, int>())
        .def_readwrite("width",  &CefSize::width)
        .def_readwrite("height", &CefSize::height)
        .def("IsEmpty", &CefSize::IsEmpty)
        .def("Set",     &CefSize::Set)
        .def(py::self == py::self)
        .def(py::self != py::self);

    py::class_<CefInsets>(m, "CefInsets")
        .def(py::init<>())
        .def(py::init<int, int, int, int>())
        .def_readwrite("top",    &CefInsets::top)
        .def_readwrite("left",   &CefInsets::left)
        .def_readwrite("bottom", &CefInsets::bottom)
        .def_readwrite("right",  &CefInsets::right)
        .def("Set", &CefInsets::Set)
        .def(py::self == py::self)
        .def(py::self != py::self);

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
