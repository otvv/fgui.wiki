## CWidgets::GetFlags

<h4>What it does:</h4>

This function returns true or false, if the widget has a specific set of flags.

<h4>Parameters:</h4>

This function takes a `FGUI::WIDGET_FLAG` as an argument. 

<h4>What it returns:</h4>

This function returns a `bool`. _(true or false)_

<h4>Widgets:</h4>

List of widgets that are using this function:

* `Container`

List of widgets that can use this function:

* All of them.

<h4>Example:</h4>

Let's say I want to check if a Container can be drawned.

```cpp
if (Container->GetFlags(FGUI::WIDGET_FLAG::DRAWABLE)) 
{
  // do stuff
}
```

_NOTE:_ This function is not meant to be used outside of the library, unless you know what you are doing.

***

### What's next?
Next you will learn about the [GetMedium](https://github.com/otvv/fgui/wiki/GetMedium) function.