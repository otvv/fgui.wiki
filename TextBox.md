# TextBox

<h4>Introduction:</h4>

Single-line text field with undo, clipboard shortcuts, and optional password or uppercase styles.

<h4>How it works:</h4>

Limit length with `Length()`. Read the string with `GetText()`.

<h6>Example:</h6>

```cpp
std::shared_ptr<FGUI::CTextBox> name = std::make_shared<FGUI::CTextBox>();
FGUI::CBuilder ui;
ui.Widget(name).Title("Name").Text("player").Length(24).SpawnIn(group, false);
```

***

### What's next?
Next you will learn about the [Home](https://github.com/otvv/fgui/wiki/Home) widget.
