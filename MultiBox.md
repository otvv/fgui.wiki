# MultiBox

<h4>Introduction:</h4>

Multi-select dropdown. Each entry is a checkbox inside the list.

<h4>How it works:</h4>

Read flags with `GetValue(index)`. Toggle the dropdown with `GetState()` / `SetState()`.

<h6>Example:</h6>

```cpp
std::shared_ptr<FGUI::CMultiBox> flags = std::make_shared<FGUI::CMultiBox>();
FGUI::CBuilder ui;
ui.Widget(flags).Title("Flags").Entry("Aim", true).Entry("Visuals").SpawnIn(group, false);
```

***

### What's next?
Next you will learn about the [Slider](https://github.com/otvv/fgui/wiki/Slider) widget.
