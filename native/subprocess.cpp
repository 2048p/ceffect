// Entry point for CEF's child processes (renderer, GPU, utility, ...).
// The browser process (Python) points CefSettings.browser_subprocess_path here.

#include <windows.h>

#include "include/cef_app.h"

int APIENTRY wWinMain(HINSTANCE instance, HINSTANCE, LPWSTR, int) {
    CefMainArgs main_args(instance);
    return CefExecuteProcess(main_args, nullptr, nullptr);
}
