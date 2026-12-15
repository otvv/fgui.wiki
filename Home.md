<p align="center">
  <img width="178" src="https://github.com/otvv/fgui/blob/fgui-reborn/resources/repo/fgui_logo.png" alt="logo">
</p>

Welcome to the **FGUI** wiki (v0.3.x).

This library ships a Direct3D 12 renderer, Win32 input, optional overlay hijack, backdrop blur, JSON save/load, and auto widget placement.

<h4>Start here</h4>

* [First-Steps](https://github.com/otvv/fgui/wiki/First-Steps) — CMake, `FGUI_IMPLEMENTATION`, demo loop
* [Builder-Pattern](https://github.com/otvv/fgui/wiki/Builder-Pattern) — fluent widget setup
* [Color-Scheme](https://github.com/otvv/fgui/wiki/Color-Scheme) — `FGUI::CONFIG` colors
* [Renderer](https://github.com/otvv/fgui/wiki/Renderer) — `FGUI::RENDER`
* [Win32-Input](https://github.com/otvv/fgui/wiki/Win32-Input) — `FGUI::INPUT`
* [Overlay](https://github.com/otvv/fgui/wiki/Overlay) — external `FGUI::OVERLAY`

<h4>Widgets</h4>

See the sidebar for Button, CheckBox, ColorPicker, ComboBox, Container, ItemSelector, KeyBinder, Label, ListBox, MultiBox, Slider, TabPanel, and TextBox.

<h4>Notes</h4>

* Virtual-key codes are Windows VK values (`0x2D` is Insert).
* Group boxes are `CContainer` widgets spawned inside a window.
* Leave out `Position()` to let FGUI stack or tile children automatically.
