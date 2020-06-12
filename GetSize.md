## CWidgets::GetSize

<h4>What it does:</h4>

This function returns the current size of the widget. 

<h4>What it returns:</h4>

This function returns a `FGUI::DIMENSION` instance. _(width, height)_

<h4>Widgets:</h4>

List of widgets that are using this function:

* All of them. 
_(Except for Tabs and SubTabs.)_

<h4>Example:</h4>

Let's say I want to add a second widget 20 pixels below the first one.

First I would get the first widget `y` position and then sum with the first widget size and then I put the amount of _"spacing"_ I want to have of one widget to another. (In that case 20px.)

```cpp
buildrPattern.Widget(SecondButton).Title("Click me!").Font("Tahoma", 12, true).Position(30, (FirstButton->GetPosition().m_iY + FirstButton->GetSize().m_iHeight) + 20).Spawn(Tab);
```

***

### What's next?
Next you will learn about the [GetTitle](https://github.com/otvv/fgui/wiki/GetTitle) function.