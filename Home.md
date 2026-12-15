<p align="center">
  <img width="178" src="https://github.com/otvv/fgui/blob/fgui-reborn/resources/repo/fgui_logo.png" alt="logo">
</p>

Welcome to the **FGUI** wiki.

This library ships a Direct3D 12 renderer, Win32 input, optional window hijacker (for external overlay), JSON save/load config system and auto widget positioning.

<h4>Start here</h4>

* [First Steps](https://github.com/otvv/fgui/wiki/First-Steps): CMake, `FGUI_IMPLEMENTATION`, demo loop
* [Builder Pattern](https://github.com/otvv/fgui/wiki/Builder-Pattern): fluent widget setup
* [Basic Theming](https://github.com/otvv/fgui/wiki/Color-Scheme): `FGUI::CONFIG` colors
* [Animation](https://github.com/otvv/fgui/wiki/Animation): `FGUI::ANIM` timing
* [Renderer](https://github.com/otvv/fgui/wiki/Renderer): `FGUI::RENDER`
* [Input System](https://github.com/otvv/fgui/wiki/Win32-Input): `FGUI::INPUT`
* [External Overlay](https://github.com/otvv/fgui/wiki/Overlay): external `FGUI::OVERLAY`

<h4>Widgets</h4>

See the sidebar for Button, CheckBox, ColorPicker, ComboBox, Container, ItemSelector, KeyBinder, Label, ListBox, MultiBox, Slider, TabPanel, and TextBox documentation.

<h4>Functions/API</h4>

You can also check for the documentation of every public function from the library in the sidebar.

<h4>Notes</h4>

* Virtual-key codes are Windows VK values (ex: `0x2D` is Insert).
* Group boxes are `CContainer` widgets spawned inside a CContainer (window) parent.
* Leave out `Position()` to let FGUI stack or tile children automatically.