# Slider

<h4>Introduction:</h4>

Draggable float value between a min and max range.

<h4>How it works:</h4>

Use `Prefix()` for units shown next to the value (`%`, `deg`, etc).

<h6>Example:</h6>

```cpp
std::shared_ptr<FGUI::CSlider> amount = std::make_shared<FGUI::CSlider>();
FGUI::CBuilder ui;
ui.Widget(amount).Title("Amount").Range(0.f, 100.f).Value(35.f).Prefix("%").SpawnIn(group, false);
```

***

### What's next?
Next you will learn about the [TabPanel](https://github.com/otvv/fgui/wiki/TabPanel) widget.
