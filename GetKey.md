## CWidgets::GetKey

<h4>What it does:</h4>

This functions returns the current key set/selected on the widget. 

<h4>What it returns:</h4>

This function returns an `unsigned int`.

<h4>Usage:</h4>

This function can be used to get the current key that is set/selected on a widget.

<h4>Widgets:</h4>

List of widgets that are using this function:

* Container
* KeyBinder

<h4>Example:</h4>

Let's say I want to run a piece of code if the user is pressing the key selected on the KeyBinder:

```cpp
if (FGUI::INPUT.IsKeyPressed(KeyBinder->GetKey()) {
  
  // the code will run when the user press the selected key on the KeyBinder.
  
}

// or

if (FGUI::INPUT.IsKeyHeld(KeyBinder->GetKey()) {
  
  // the code will run when the user holds the selected key on the KeyBinder.
  
}
```

***

### What's next?
Next you will learn about the [GetText](https://github.com/otvv/fgui/wiki/GetText) function.