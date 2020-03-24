## CTabs::AddWidget

<h4>What it does:</h4>

This function adds a new WIdget into the Widgets container. In other words it will add a new Widget into the menu.

<h4>Parameters:</h4>

This function takes a `std::shared_ptr<FGUI::CWidget>` as an argument. 
The argument is: The instance (pointer) of the widget (control) that you want to add.

<h4>Widgets:</h4>

List of widgets that is using this function:

* `Tabs`
* `GroupBox`
* `SubTabs` (not implemented yet)

<h4>Setting up a Widget</h4>

Here's how you can add a new Widget:

```cpp
buildrPattern.Widget(MyWidget).Title("Widget").(...).Spawn(Tab);

// or

buildrPattern.Widget(MyWidget).Title("Widget").(...).Spawn(GroupBox, Tab);
```

_NOTE:_ `(...)` are the rest of the functions that you need to set up a widget (Title, Size, etc)

_NOTE:_ _"MyWidget"_ can be any `Widget`. (Excluding `Forms`, `Tabs` and `SubTabs` for obvious reasons.)

_NOTE:_ You might've noticed that in the first example the Spawn function took only 1 argument, and the second example takes 2 arguments. That's because the first example we are adding the widget directly into our Tab and on the second example we are adding the widget inside a GroupBox located on the desired Tab.

_NOTE:_ If you don't have a `GroupBox` on your menu, you can add the Widget directly on the Tab.

***