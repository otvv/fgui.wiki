# Color Scheme

<h4>Introduction:</h4>

Colors live in `FGUI/config.hpp` as public fields on `FGUI::CConfig`. The global `FGUI::CONFIG` object is editable at runtime. You do not need to open `theme.hpp`.

<h4>Fields:</h4>

* `m_clrAccent`: highlights, thumbs, selections
* `m_clrBackground`: clear color behind the menu
* `m_clrWindow`, `m_clrGroup`: window and group fills
* `m_clrSurface`, `m_clrField`, `m_clrButton`, `m_clrButtonHovered`
* `m_clrBorder`, `m_clrHairline`, `m_clrText`, `m_clrTextMuted`, `m_clrTrack`, `m_clrOverlay`

<h4>Example:</h4>

```cpp
FGUI::CONFIG.m_clrAccent = {106, 160, 246};
FGUI::CONFIG.m_clrWindow = {35, 35, 35};
FGUI::CONFIG.m_clrGroup = {42, 42, 42};
FGUI::CONFIG.m_clrField = {28, 28, 28};
FGUI::CONFIG.m_clrButton = {52, 52, 52};
FGUI::CONFIG.m_clrBorder = {70, 70, 70};
FGUI::CONFIG.m_clrText = {230, 230, 230};
FGUI::CONFIG.m_clrBackground = {25, 25, 25};
```

The demo copies the color picker into `m_clrAccent` every frame.

***

### What's next?
See [Animation](https://github.com/otvv/fgui/wiki/Animation).
