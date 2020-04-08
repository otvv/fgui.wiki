## CWidget::GetPosition

<h4>What it does:</h4>

This function returns the current position of the widget inside the Form or GroupBox. 

<h4>What it returns:</h4>

This function returns a `FGUI::POINT` instance. _(x, y)_

_NOTE:_ This function doesn't return the widget Absolute Position (Form + Widget), but the widget initial position.

<h4>Widgets:</h4>

List of widgets that are using this function:

* All of them. 
_(Except the Tab and SubTab widgets)_

<h4>Example:</h4>

Let's say I want to add a second widget 20 pixels below the first one.

```cpp
buildrPattern.Widget(SecondButton).Title("Click me!").Font("Tahoma", 12, true).Position(30, (FirstButton->GetPosition().m_iY + 20)).Spawn(Tab);
```

This is just a example where this function might be useful. You don't need to use this to assemble your menu.

_NOTE:_ This function is mainly meant to be used inside the library and by the library.

***

### What's next?
Next you will learn about the [GetAbsolutePosition](https://github.com/otvv/fgui/wiki/GetAbsolutePosition) function.