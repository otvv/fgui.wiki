# ComboBox

<h4>Introduction:</h4>

Dropdown list. Entries use `AddEntry` or builder `Entry()`.

<h4>How it works:</h4>

The list scrolls when it overflows. `AddCallback` runs when the selection changes.

<h6>Example:</h6>

```cpp
std::shared_ptr<FGUI::CComboBox> mode = std::make_shared<FGUI::CComboBox>();
FGUI::CBuilder ui;
ui.Widget(mode).Title("Mode").Size(240, 20).Entry("Solid").Entry("Glass").Index(0).SpawnIn(group, false);
```

***

### What's next?
Next you will learn about the [Container](https://github.com/otvv/fgui/wiki/Container) widget.
