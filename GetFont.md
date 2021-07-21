## CWidgets::GetFont

<h4>What it does:</h4>

This functions returns the current font being used by a widget. 

<h4>What it returns:</h4>

This function returns an instance of `FGUI::FONT`. It can be either a `void*` in case you're using DirectX or a 'unsigned int' If you are using Valve's wrapper.

<h4>Usage:</h4>

This function is mostly used internally to re-use the widget font on other elements inside that same widget.

_NOTE:_ This function is not meant to be used outside the library, unless you know what you're doing.

<h4>Widgets:</h4>

List of widgets that are using this function:

* All of them.

Widgets that can use this function:

* All of them.

***

### What's next?
Next you will learn about the [GetKey](https://github.com/otvv/fgui/wiki/GetKey) function.