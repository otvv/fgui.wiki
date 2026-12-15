# ItemSelector

<h4>Introduction:</h4>

Left and right arrows pick one entry from a list.

<h4>How it works:</h4>

Entries are added like a combo box. The widget slides between items when animation is enabled.

<h6>Example:</h6>

```cpp
std::shared_ptr<FGUI::CItemSelector> side = std::make_shared<FGUI::CItemSelector>();
FGUI::CBuilder ui;
ui.Widget(side).Title("Side").Entry("Left").Entry("Right").Index(0).SpawnIn(group, false);
```

***

### What's next?
Next you will learn about the [KeyBinder](https://github.com/otvv/fgui/wiki/KeyBinder) widget.
