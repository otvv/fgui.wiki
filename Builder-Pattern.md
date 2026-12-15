# Builder Pattern

<h4>Introduction:</h4>

`FGUI::CBuilder` chains setup calls. Pick a widget with `Widget()`, configure it, then `SpawnIn()` on a container.

<h4>Functions:</h4>

* `Widget`, `Title`, `Position`, `Size`, `Font`, `Tooltip`, `Flag`, `Flow`, `ScrollBar`, `Medium`, `Animation`
* `Color`, `Pixelation`, `Key`, `Text`, `Index`, `Value`, `Prefix`, `State`, `Range`, `Length`
* `Entry`, `Entries`, `Tab`, `Tabs`, `Style`, `Callback`, `HREF`
* `SpawnIn`

Each name above has a wiki page under **Functions** in the sidebar.

<h4>Example:</h4>

```cpp
FGUI::CBuilder ui;
ui.Widget(check).Title("Team check").State(true).SpawnIn(group, false);
ui.Widget(slider).Title("FOV").Range(0.f, 180.f).Value(90.f).Prefix("deg").SpawnIn(group, false);
```

***

### What's next?
Continue with the [Button](https://github.com/otvv/fgui/wiki/Button) widget.
