# Container

<h4>Introduction:</h4>

Containers are windows and group boxes. No parent means a top-level window. With a parent, the container is a group.

<h4>How it works:</h4>

Call `Render()` on the root window each frame. Toggle visibility with `Key()` on the window and `GetState()` / `SetState()`. Save and load with `SaveToFile` / `LoadFromFile`.

<h6>Example:</h6>

```cpp
std::shared_ptr<FGUI::CContainer> window = std::make_shared<FGUI::CContainer>();
std::shared_ptr<FGUI::CContainer> general = std::make_shared<FGUI::CContainer>();
FGUI::CBuilder ui;
ui.Widget(window).Title("FGUI").Size(900, 560).Key(0x2D).State(true);
ui.Widget(general).Title("General").SpawnIn(window, false);

FGUI::Inject::External::Frame([&] {
  window->Render();
});
```

<h5>Usage:</h5>

Auto placement stacks children. Group boxes tile and wrap. See [Menu Layout](https://github.com/otvv/fgui/wiki/Menu-Layout), [SetFlow](https://github.com/otvv/fgui/wiki/SetFlow), [Arrange](https://github.com/otvv/fgui/wiki/Arrange), and [SpawnIn](https://github.com/otvv/fgui/wiki/SpawnIn).

***

### What's next?
Next you will learn about the [ItemSelector](https://github.com/otvv/fgui/wiki/ItemSelector) widget.
