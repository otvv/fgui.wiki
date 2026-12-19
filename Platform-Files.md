# Platform Files

Most of FGUI is portable C++17. A small set of files talks to the operating system or to a GPU API. Those are the files a port replaces or extends.

<h4>Portable</h4>

* Widgets, builder, layout, animation, theme, config
* `FGUI/input/input.cpp` and `input.hpp`: key and cursor state
* `FGUI/input/keys.hpp`: `FGUI::KEY` indices
* `FGUI/internal/clock.hpp`: `NowMs()` from `steady_clock`
* `FGUI/renderer/ui_draw.cpp`, `ui_cpu.hpp`, `font_library.cpp`: shared draw and FreeType
* `FGUI/platform.hpp`: OS service declarations only

<h4>Windows today</h4>

| File | Role |
|------|------|
| `FGUI/platform_win32.cpp` | Clipboard, `OpenUrl`, font directory |
| `FGUI/input/input_win32.cpp` | `PlatformPoll`: `GetAsyncKeyState` and `GetCursorPos` |
| `FGUI/inject/inject.cpp` | Overlay window, DWM, Present composite helpers |
| `FGUI/inject/inject.hpp` | Public inject API. Includes `windows.h` |
| `FGUI/renderer/d3d12.cpp` | D3D12 backend |
| `FGUI/renderer/vulkan.cpp` | Vulkan backend. Still uses a Win32 `HWND` in this tree |

CMake currently compiles `platform_win32.cpp` and `input_win32.cpp`. `if(NOT WIN32)` stops the configure.

<h4>What each Windows file does</h4>

`platform_win32.cpp` converts UTF-8 to UTF-16, talks to the Win32 clipboard, launches a URL with `ShellExecuteW`, and returns the Windows Fonts folder.

`input_win32.cpp` fills `CInput` once per `PullInput` while platform poll is on. Cursor coordinates are converted into the surface set by `Inject` or `INPUT.SetSurface`.

`inject.cpp` is Windows-only because it creates the overlay `HWND` and composites into the host swap chain. External overlay follows the game window, or the primary monitor work area when the target is the desktop.

`d3d12.cpp` and `vulkan.cpp` own the GPU device work. Shared widget drawing stays in `ui_draw.cpp`.

<h4>How to port</h4>

1. Add `platform_linux.cpp` with `ClipboardSet`, `ClipboardGet`, `OpenUrl`, and `FontDirectory`.
2. Add `input_linux.cpp` with `PlatformPoll`.
3. Keep `inject` on the platforms that have a window and swap chain path.
4. Point CMake at those sources and drop the Windows-only configure check.
5. Leave widgets, layout, configs, and `ui_draw` unchanged.

Hosts that already read input can skip the platform poller:

```cpp
FGUI::INPUT.SetPlatformPoll(false);
FGUI::INPUT.SetCursor(x, y);
FGUI::INPUT.SetKey(VK_LBUTTON, down);
FGUI::INPUT.AddWheel(delta);
```

See [Platform](https://github.com/otvv/fgui/wiki/Platform) for the four service functions, and [Input System](https://github.com/otvv/fgui/wiki/Win32-Input) for host-fed input.

***

### What's next?
See [Building](https://github.com/otvv/fgui/wiki/Building).
