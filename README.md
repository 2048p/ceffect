# cef.py

Python bindings for the [Chromium Embedded Framework](https://github.com/chromiumembedded/cef), built with pybind11.

Windows only for now (x64, x86, arm64).

## Requirements

- [uv](https://docs.astral.sh/uv/)
- Visual Studio Build Tools with the **Desktop development with C++** workload

CMake and Ninja are installed automatically during the build. The first build downloads the CEF binary distribution (~160 MB) into `third_party/cef/`.

## Build

```powershell
uv sync
uv run python -c "import cef; print(cef.runtime_version())"
```

## Layout

| Path | Contents |
|---|---|
| `src/cef/` | Python package |
| `native/module.cpp` | pybind11 extension (`cef._cef`) |
| `native/subprocess.cpp` | `cef_subprocess.exe`, which CEF launches for renderer/GPU processes |
| `cmake/DownloadCEF.cmake` | Downloads and verifies the CEF distribution |

To change the CEF version, edit `CEF_VERSION` in `CMakeLists.txt`.
