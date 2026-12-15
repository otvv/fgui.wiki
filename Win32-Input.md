# Win32 Input

<h4>Introduction:</h4>

`FGUI::INPUT` samples keyboard and mouse once per frame via `PullInput()`.

<h4>Functions:</h4>

* `Attach(HWND)`
* `PullInput()`
* `IsKeyHeld`, `IsKeyPressed`, `IsKeyReleased`
* `GetCursorPos`, `GetCursorPosDelta`, `IsCursorInArea`
* `AddWheel`, `GetWheelDelta`, `ConsumeWheel`

Call `PullInput()` before `CContainer::Render()`. Forward `WM_MOUSEWHEEL` into `AddWheel` when you hook an external game window.

***

### What's next?
See [Overlay](https://github.com/otvv/fgui/wiki/Overlay).
