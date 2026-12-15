# TabPanel

<h4>Introduction:</h4>

Tab headers that control which child widgets are visible through `Medium()`.

<h4>How it works:</h4>

Add tabs with `Tab()` or `AddTab()`. Children use `Medium(tabPanel, pageIndex)`.

<h6>Example:</h6>

```cpp
std::shared_ptr<FGUI::CTabPanel> tabs = std::make_shared<FGUI::CTabPanel>();
std::shared_ptr<FGUI::CListBox> list = std::make_shared<FGUI::CListBox>();
FGUI::CBuilder ui;
ui.Widget(tabs).Tab("Players").Tab("Labels").Index(0).SpawnIn(group, false);
ui.Widget(list).Medium(tabs, 0).Entry("alpha").SpawnIn(group, false);
```

***

### What's next?
Next you will learn about the [TextBox](https://github.com/otvv/fgui/wiki/TextBox) widget.
