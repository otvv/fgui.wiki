# Input System

<h4>Introduction:</h4>

`FGUI::INPUT` stores keyboard, mouse, and wheel state. `CContainer::Render()` calls `PullInput()` each frame.

While platform poll is on, `input_win32.cpp` fills that state with `GetAsyncKeyState` and `GetCursorPos`. The surface `HWND` converts screen coordinates into UI space. Inject sets that surface during `Initialize`.

<h4>Functions:</h4>

* `SetSurface`, `Surface`
* `SetPlatformPoll`, `PlatformPollEnabled`
* `SetCursor`, `SetKey`, `AddWheel`
* `PullInput`
* `IsKeyHeld`, `IsKeyPressed`, `IsKeyReleased`
* `GetCursorPos`, `GetCursorPosDelta`, `IsCursorInArea`
* `ConsumeWheel`

Forward `WM_MOUSEWHEEL` through `Inject::External::OnMouseWheel` or `Inject::Internal::OnMouseWheel`. Those helpers call `AddWheel`.

A host that already reads input can turn the poller off:

```cpp
FGUI::INPUT.SetPlatformPoll(false);
FGUI::INPUT.SetCursor(x, y);
FGUI::INPUT.SetKey(VK_LBUTTON, held);
FGUI::INPUT.AddWheel(delta);
```

Call `SetPlatformPoll(false)` before the next `PullInput` so the host-fed state is kept.

Key indices match Windows VK values and `FGUI::KEY`.

***

### What's next?
See [Injection](https://github.com/otvv/fgui/wiki/Injection).
