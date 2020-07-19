## CWidgets::GetPosition

<h4>What it does:</h4>

This function returns the current position of the widget inside the Container. 

<h4>What it returns:</h4>

This function returns a `FGUI::POINT` instance. _(x, y)_

_NOTE:_ This function doesn't return the widget absolute position (Container + Widget), but the widget initial position.

<h4>Widgets:</h4>

List of widgets that are using this function:

* All of them.

<h4>Example:</h4>

Let's say I want to add a second widget at the same `y` position of the first widget.

```cpp
buildrPattern.Widget(SecondButton).Title("Click me!").Font("Tahoma", 12, true).Position(200, FirstButton->GetPosition().m_iY).SpawnIn(Container);
```

This is just a example where this function might be useful. You don't need to use this to assemble your menu.

***

### What's next?
Next you will learn about the [GetAbsolutePosition](https://github.com/otvv/fgui/wiki/GetAbsolutePosition) function.