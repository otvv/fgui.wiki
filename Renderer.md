# Renderer

<h4>Introduction:</h4>

`FGUI::RENDER` is a `FGUI::CRenderer` instance. Hosts normally draw through [Injection](https://github.com/otvv/fgui/wiki/Injection). `Inject::External` and `Inject::Internal` call `BeginFrame`, the menu, and `EndFrame`.

Custom widget drawing can still call the public primitives from `Geometry()`.

<h4>Lifecycle</h4>

* `Initialize` / `AttachD3D12` / `AttachVulkan` depending on the renderer
* `Shutdown`, `Resize`, `BeginFrame`, `EndFrame`
* `PushClip` / `PopClip`
* `SetBackBufferIndex` or `SetSwapchainImage` on the internal path

<h4>Drawing</h4>

* `Rectangle`, `Outline`, `Gradient`, `Line`, `Text`
* `RoundedRectangle`, `RoundedGradient`
* `CreateFont`, `GetTextSize`, `GetScreenSize`

Fonts come from FreeType. `GetTextSize` measures on the CPU and does not need a live GPU frame.

The old blur, backdrop, `PumpMessages`, and `Window` calls are gone. Overlay setup is on the Injection page.

***

### What's next?
See [Input System](https://github.com/otvv/fgui/wiki/Win32-Input).
