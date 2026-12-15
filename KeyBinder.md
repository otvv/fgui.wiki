# KeyBinder

<h4>Introduction:</h4>

Captures a virtual-key for hold, click, or toggle styles.

<h4>How it works:</h4>

Use `KEY_BINDER_STYLE` with the builder `Style()` call.

<h6>Example:</h6>

```cpp
std::shared_ptr<FGUI::CKeyBinder> toggle = std::make_shared<FGUI::CKeyBinder>();
FGUI::CBuilder ui;
ui.Widget(toggle).Title("Toggle").Key(0x2D).Style(FGUI::KEY_BINDER_STYLE::TOGGLE).SpawnIn(group, false);
```

***

### What's next?
Next you will learn about the [Label](https://github.com/otvv/fgui/wiki/Label) widget.
