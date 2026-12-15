## CBuilder::SpawnIn

<h4>What it does:</h4>

Adds the current widget to a container.

<h4>Parameters:</h4>

`std::shared_ptr<CContainer>` and optional `bool padding` (default `true`).

<h4>Used on:</h4>

* [Builder-Pattern](https://github.com/otvv/fgui/wiki/Builder-Pattern)

<h4>Example:</h4>

```cpp
ui.Widget(box).Title("General").SpawnIn(window, false);
```

***

### What's next?
See the [Home](https://github.com/otvv/fgui/wiki/Home) page or the sidebar for more topics.
