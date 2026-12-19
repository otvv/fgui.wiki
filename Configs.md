# Configs

`CContainer::SaveToFile` writes savable widgets to a JSON file. `LoadFromFile` reads that file back. Nested groups flatten into the same object.

Savable widgets:

* CheckBox: bool
* Slider: float
* ComboBox, ListBox, ItemSelector: selected index
* TextBox: string
* KeyBinder: key code
* ColorPicker: `red`, `green`, `blue`, `alpha`
* MultiBox: one bool per entry

Buttons, labels, and tab panels are not saved. Titles become keys. Spaces become underscores, so `Aim Assist` is stored as `Aim_Assist`.

```cpp
window->SaveToFile("menu.json");
window->LoadFromFile("menu.json");
```

A missing file or invalid JSON leaves the current widget state unchanged. Unknown keys are ignored. A missing key keeps the current value.

The overlay demo saves `fgui_demo.json` from the Save button and loads that file on the next launch when it exists.

FGUI parses configs with nlohmann/json v3.12.0 from `dependencies/json`.

***

### What's next?
See [SaveToFile](https://github.com/otvv/fgui/wiki/SaveToFile) and [LoadFromFile](https://github.com/otvv/fgui/wiki/LoadFromFile).
