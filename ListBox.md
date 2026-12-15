# ListBox

<h4>Introduction:</h4>

Scrollable list of entries with its own scrollbar.

<h4>How it works:</h4>

`GetValue()` returns the custom value passed to `AddEntry`. `AddCallback` runs when the selection changes.

<h6>Example:</h6>

```cpp
std::shared_ptr<FGUI::CListBox> players = std::make_shared<FGUI::CListBox>();
FGUI::CBuilder ui;
ui.Widget(players).Title("Players").Size(280, 120).Entry("alpha").Entry("bravo").Index(0).SpawnIn(group, false);
```

***

### What's next?
Next you will learn about the [MultiBox](https://github.com/otvv/fgui/wiki/MultiBox) widget.
