# Renderer

<h4>Introduction:</h4>

`FGUI::RENDER` is a `FGUI::CRenderer` instance. It owns the swap chain when you call `Initialize(width, height, title)` or attaches to your `HWND`.

<h4>Lifecycle</h4>

* `Initialize(HWND)` / `Initialize(int, int, const wchar_t*)`
* `Shutdown()`, `Resize`, `PumpMessages`, `BeginFrame`, `EndFrame`
* `Window()`, `SetBackdrop(HWND)` for blur sampling
* `PushClip` / `PopClip`

<h4>Drawing</h4>

* `Rectangle`, `Outline`, `Gradient`, `Line`, `Text`
* `RoundedRectangle`, `RoundedGradient`
* `BlurredRectangle`, `RoundedBlurredRectangle`
* `CreateFont`, `BoldFont`, `GetTextSize`, `GetScreenSize`

Custom drawing should stay inside widget `Geometry()` overrides.

***

### What's next?
See [Win32-Input](https://github.com/otvv/fgui/wiki/Win32-Input).
