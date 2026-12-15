# ColorPicker

<h4>Introduction:</h4>

HSB color picker with hex entry and swatch history.

<h4>How it works:</h4>

The picked color is read with `GetColor()`. Lower `Pixelation()` keeps cells sharper.

<h6>Example:</h6>

```cpp
std::shared_ptr<FGUI::CColorPicker> accent = std::make_shared<FGUI::CColorPicker>();
FGUI::CBuilder ui;
ui.Widget(accent).Title("Accent").Color(106, 160, 246).Pixelation(2).SpawnIn(group, false);
FGUI::CONFIG.m_clrAccent = accent->GetColor();
```

***

### What's next?
Next you will learn about the [ComboBox](https://github.com/otvv/fgui/wiki/ComboBox) widget.
