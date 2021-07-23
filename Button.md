# Button

<h4>Introduction:</h4>

Buttons is a widget used to trigger a specific [callback](https://github.com/otvv/fgui/wiki/AddCallback) (Function).

<h4>How it works:</h4>

When a callback is set, whenever you click the Button widget it will trigger that [callback](https://github.com/otvv/fgui/wiki/AddCallback), in other words it will call the function that you set for your button.

<h6>Example:</h6>

You will need to declare a pointer for your widget and to initialize it:

```cpp
std::shared_ptr<FGUI::CButton> Button;
```
You'll also need a callback to trigger.

```cpp
void MyCustomCallback() {

  ICVar->ConsoleColorPrintf(255, 255, 0, 255, "callback called!\n");

}
```

Now you can start setting up your widget usign the [Builder Pattern](https://github.com/otvv/fgui/wiki/Builder-Pattern).

```cpp
FGUI::CBuilder buildrPattern;

// Button
Button = std::make_shared<FGUI::CButton>();
buildrPattern.Widget(Button).Title("Click Me!").Font("Tahoma", 12, true).Callback(MyCustomCallback).SpawnIn(Container);
```

_(`"MyCustomCallback"`) is the function that you want to trigger when clicking the Button._

<h5>Result:<h5/>

`callback called!`


***

### What's next?
Next you will learn about the [CheckBox](https://github.com/otvv/fgui/wiki/CheckBox) Widget.