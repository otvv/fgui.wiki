# CheckBox

<h4>Introduction:</h4>

CheckBox is a widget that permits the user to make a binary choice. In other words if the funtion is enabled or disabled (true or false).

<h4>How it works:</h4>

When the user checks or unchecks a CheckBox it will return one of 2 states: `true` or `false`.

<h6>Example:</h6>

You will need to declare a pointer for your widget and to initialize it:

```cpp
std::shared_ptr<FGUI::CCheckBox> CheckBox;
```

Now you can start setting up your widget usign the [Builder Pattern](https://github.com/otvv/fgui/wiki/Builder-Pattern).

```cpp
FGUI::CBuilder buildrPattern;

// CheckBox
CheckBox = std::make_shared<FGUI::CCheckBox>();
buildrPattern.Widget(CheckBox).Title("Enable").Font("Tahoma", 12, true).SpawnIn(Container);
```

_NOTE:_ You can also set the default state of a CheckBox before initializing your menu (See: [SetState](https://github.com/otvv/fgui/wiki/SetState))

_(There's other functions of the builder pattern that you can use when setting up a CheckBox_

<h5>Usage:<h5/>

```cpp
// this will check if the CheckBox is checked (true)
if (CheckBox->GetState()) {

  // do stuff

}

// or

// this will set a custom state for the checkbox if Something is true
// you can do much more, those are just some simple examples
if (Something) {

  CheckBox->SetState(true/false);

}
```

***

### What's next?
Next you will learn about the [ColorPicker](https://github.com/otvv/fgui/wiki/ColorPicker) Widget.