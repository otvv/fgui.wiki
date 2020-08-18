## CWidgets::SetMedium

<h4>What it does:</h4>

This function sets a medium for another widget. (A widget that will control whether another widget is unlocked or not according to it's state/value.)

<h4>Parameters:</h4>

This function takes `std::shared_ptr<FGUI::CWidget>` and a `unsigned int` as arguments. (Medium and Page)

<h4>Widgets:</h4>

List of widgets that you can use on this function

* `CheckBox`
* `ComboBox`
* `ListBox`
* `Slider`
* `TabPanel`
* `ItemSelector`

<h4>Example:</h4>

Let's say I want to draw a number of widgets (options) when another CheckBox is checked (toggled).
```cpp

// Medium
buildrPattern.Widget(MediumCheckBox).Title("Enable All").Position(15, 15).Font("Tahoma", 12).Spawn(Container);

// Options
buildrPattern.Widget(Slider).Title("Example Value").Position(15, 15).Font("Tahoma", 12, true).Medium(MediumCheckBox, true).SpawnIn(Container);
buildrPattern.Widget(KeyBinder).Title("Example Key").Position(15, 40).Font("Tahoma", 12).Medium(MediumCheckBox, true).SpawnIn(Container);
buildrPattern.Widget(CheckBox).Title("Example CheckBox").Position(15, 70).Font("Tahoma", 12).Medium(MediumCheckBox, true).SpawnIn(Container);
```
_NOTE:_ The second argument on the `Medium` function is a boolean, which means that it will only draw those widgets when the Medium `(MediumCheckBox)` is checked. (true)

_NOTE:_ In this case, the widgets will only appear when "MediumCheckbox" is enabled.

_NOTE:_ If you use another widget, lets say a ComboBox, instead of true, you put the number of the entry that you want. For instance: `Medium(MediumComboBox, 2)` - It will only draw the widget if the entry selected on the ComboBox is the 3rd one. (counting from 0.) Or if you want to use a Slider as a medium. You put the desired slider value, so when the slider reach this value, it will draw the widget. `Medium(MediumSlider, 150.f)`

***

### What's next?
Next you will learn about the [SetColor](https://github.com/otvv/fgui/wiki/SetColor) function.