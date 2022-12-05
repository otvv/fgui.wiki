## CWidgets::GetText

<h4>What it does:</h4>

This functions returns the current typed text from a widget. 

<h4>What it returns:</h4>

This function returns an `std::string`.

<h4>Usage:</h4>

This function can be used to get the current text from a TextBox.

<h4>Widgets:</h4>

List of widgets that are using this function:

* TextBox

<h4>Example:</h4>

Let's say I want to draw what I'm typing on the screen:

```cpp
// This will render a string on the screen with the text typed on the TextBox.
FGUI::REBDER.Text(10, 10, myFont, TextBox->GetText())
```

***

### What's next?
Next you will learn about the [GetState](https://github.com/otvv/fgui/wiki/GetState) function.