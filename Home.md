<p align="center">
  <img width="178" src="https://github.com/otvv/fgui/blob/fgui-reborn/resources/repo/fgui_logo.png" alt="logo">
</p>

Welcome to the **FGUI** wiki.

FGUI is a C++17 menu library with a Direct3D 12 or Vulkan renderer, Win32 input, JSON configs, and auto widget placement. A host can draw an external overlay or composite the menu into a game swap chain.

<h4>Start here</h4>

* [First Steps](https://github.com/otvv/fgui/wiki/First-Steps): `FGUI_IMPLEMENTATION`, a window container, and the render call
* [Building](https://github.com/otvv/fgui/wiki/Building): submodules, CMake, D3D12 or Vulkan
* [Injection](https://github.com/otvv/fgui/wiki/Injection): `Inject::External` and `Inject::Internal`
* [DLL Example](https://github.com/otvv/fgui/wiki/DLL-Example): injected D3D12 sample
* [Menu Layout](https://github.com/otvv/fgui/wiki/Menu-Layout): windows, groups, auto placement
* [Builder Pattern](https://github.com/otvv/fgui/wiki/Builder-Pattern): fluent widget setup
* [Color Scheme](https://github.com/otvv/fgui/wiki/Color-Scheme): `FGUI::CONFIG` colors
* [Configs](https://github.com/otvv/fgui/wiki/Configs): `SaveToFile` / `LoadFromFile`
* [Input System](https://github.com/otvv/fgui/wiki/Win32-Input): `FGUI::INPUT`
* [Renderer](https://github.com/otvv/fgui/wiki/Renderer): `FGUI::RENDER`
* [Platform](https://github.com/otvv/fgui/wiki/Platform): clipboard, URLs, font folder
* [Platform Files](https://github.com/otvv/fgui/wiki/Platform-Files): which files are OS-specific
* [Animation](https://github.com/otvv/fgui/wiki/Animation): `FGUI::ANIM` timing

<h4>Widgets</h4>

See the sidebar for Button, CheckBox, ColorPicker, ComboBox, Container, ItemSelector, KeyBinder, Label, ListBox, MultiBox, Slider, TabPanel, and TextBox documentation.

<h4>Functions/API</h4>

You can also check for the documentation of every public function from the library in the sidebar.

<h4>Notes</h4>

* Virtual-key codes are Windows VK values (ex: `0x2D` is Insert). `FGUI::KEY` uses the same indices.
* Group boxes are `CContainer` widgets spawned inside a `CContainer` window parent.
* Leave out `Position()` to let FGUI stack or tile children automatically.
* The current tree builds on Windows. Platform files are the swap point for a later Linux port.
