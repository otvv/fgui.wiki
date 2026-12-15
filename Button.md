# Button

<h4>Introduction:</h4>

Buttons trigger a callback when clicked.

<h4>How it works:</h4>

Attach a `std::function<void()>` with `AddCallback` or the builder `Callback()`.

<h6>Example:</h6>

```cpp
std::shared_ptr<FGUI::CButton> apply = std::make_shared<FGUI::CButton>();

void OnApply() { /* ... */ }

FGUI::CBuilder ui;
ui.Widget(apply).Title("Apply").Font("Tahoma", 12, true).Callback(OnApply).SpawnIn(group, false);
```

***

### What's next?
Next you will learn about the [CheckBox](https://github.com/otvv/fgui/wiki/CheckBox) widget.
