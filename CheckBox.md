# CheckBox

<h4>Introduction:</h4>

A checkbox is a boolean toggle.

<h4>How it works:</h4>

Use `GetState()` while your game logic runs, or `SetState()` to change it from code.

<h6>Example:</h6>

```cpp
std::shared_ptr<FGUI::CCheckBox> enabled = std::make_shared<FGUI::CCheckBox>();
FGUI::CBuilder ui;
ui.Widget(enabled).Title("Enabled").State(true).SpawnIn(group, false);
```

<h5>Usage:</h5>

```cpp
if (enabled->GetState()) { /* on */ }
```

***

### What's next?
Next you will learn about the [ColorPicker](https://github.com/otvv/fgui/wiki/ColorPicker) widget.
