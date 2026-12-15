# Color Scheme

<h4>Introduction:</h4>

Colors live in `FGUI/config.hpp` as public fields on `FGUI::CConfig`. The global `FGUI::CONFIG` object is editable at runtime.

<h4>Fields:</h4>

* `m_clrAccent` — highlights, thumbs, selections
* `m_clrBackground` — `BeginFrame` clear color
* `m_clrWindow`, `m_clrGroup` — frosted panels (alpha controls blur strength)
* `m_clrSurface`, `m_clrField`, `m_clrButton`, `m_clrButtonHovered`
* `m_clrBorder`, `m_clrHairline`, `m_clrText`, `m_clrTextMuted`, `m_clrTrack`, `m_clrOverlay`

<h4>Example:</h4>

```cpp
FGUI::CONFIG.m_clrAccent = {106, 160, 246};
FGUI::CONFIG.m_clrWindow = {35, 35, 35};
FGUI::RENDER.BeginFrame(FGUI::CONFIG.m_clrBackground);
```

You do not need a custom `theme.hpp` for normal projects.

***

### What's next?
See [Renderer](https://github.com/otvv/fgui/wiki/Renderer).
