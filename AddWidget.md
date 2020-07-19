## CTabs::AddWidget

<h4>What it does:</h4>

This function adds a new WIdget into the Widgets container. In other words it will add a new Widget into the menu.

<h4>Parameters:</h4>

This function takes a `std::shared_ptr<FGUI::CWidget>` as an argument. 
The argument is: The instance (pointer) of the widget (control) that you want to add.

<h4>Widgets:</h4>

List of widgets that is using this function:

* `Container`

<h4>Setting up a Widget</h4>

Here's how you can add a new Widget:

```cpp
buildrPattern.Widget(MyWidget).Title("Widget Title").(...).SpawnIn(Container);
```

_NOTE:_ `(...)` are the rest of the functions that you need to set up a widget (Position, Size, Font, etc)

_NOTE:_ _"MyWidget"_ can be *any* widget.

_NOTE:_ You can spawn your widget inside any Container.

***