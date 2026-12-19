# Platform

`FGUI/platform.hpp` is the OS service layer used by widgets and fonts. C++ has no standard clipboard, URL launcher, or system font folder, so these four functions live behind that header.

```cpp
bool ClipboardSet(const std::string &utf8);
std::string ClipboardGet();
void OpenUrl(const std::string &url);
std::string FontDirectory();
```

| Function | Used by | Current Windows implementation |
|----------|---------|--------------------------------|
| `ClipboardSet` / `ClipboardGet` | TextBox copy and paste | Win32 clipboard, `CF_UNICODETEXT` |
| `OpenUrl` | Label links | `ShellExecuteW` |
| `FontDirectory` | FreeType font lookup | `%WINDIR%\Fonts` |

`platform_win32.cpp` implements all four. Widgets include `platform.hpp` and never call Win32 directly.

`OpenUrl` adds `https://` when the label href starts with `www.`. `FontDirectory` is a folder path because FreeType opens `.ttf` files by name. The font loader currently looks for Tahoma, Segoe UI, and Arial in that folder.

A Linux port keeps `platform.hpp` and adds `platform_linux.cpp` with the same four functions. See [Platform Files](https://github.com/otvv/fgui/wiki/Platform-Files).

***

### What's next?
See [Platform Files](https://github.com/otvv/fgui/wiki/Platform-Files).
