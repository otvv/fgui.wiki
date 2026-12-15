# Label

<h4>Introduction:</h4>

Text label. Supports normal, colored, separator, and link styles.

<h4>How it works:</h4>

Link labels use `HREF()` with a tab title (switches tabs) or an `https://` URL. `Medium()` can show a label only on one tab page.

<h6>Example:</h6>

```cpp
std::shared_ptr<FGUI::CLabel> link = std::make_shared<FGUI::CLabel>();
FGUI::CBuilder ui;
ui.Widget(link).Title("Open site").Style(FGUI::LABEL_STYLE::LINK).HREF("https://example.com").SpawnIn(group, false);
```

***

### What's next?
Next you will learn about the [ListBox](https://github.com/otvv/fgui/wiki/ListBox) widget.
