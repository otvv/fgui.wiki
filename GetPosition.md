## CWidget::GetPosition

<h4>What it does:</h4>

This function returns the current position of the widget inside the menu.

<h4>Parameters:</h4>

This function takes two `int` as arguments. 

_NOTE:_ This function doesn't return the widget absolute position (form + widget), but the widget initial position.

<h4>Widgets:</h4>

List of widgets that are using this function:

* All of them. (Except the Tab and SubTab widget)

<h4>Example:</h4>

Let's say I want to add a second widget 20 pixels below the first one.

```cpp
buildrPattern.Widget(SecondButton).Title("Click me!").Font("Tahoma", 12, true).Position(30, (FirstButton->GetPosition().y + 20)).Spawn(Tab);
```

This is just a example where this function might be useful. You don't need to use this to assemble your menu.

_NOTE:_ This function is mainly meant to be used inside the library and by the library.

***

### What's next?
Next you will learn about the [GetAbsolutePosition](https://github.com/otvv/fgui/wiki/GetAbsolutePosition) function.