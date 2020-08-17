## CWidgets::SetColor

<h4>What it does:</h4>

This function sets the default color of a ColorPicker or a Label.

<h4>Parameters:</h4>

This function takes a `FGUI::COLOR` or 4 `std::uint8_t` (r, g, b, a) as arguments.

_NOTE:_ You don't need to set the gradient state.

<h4>Widgets:</h4>

List of widgets that are using this function:

* `ColorPicker`
* `Label`

<h4>Setting up a ColorPicker</h4>

Here's how you can set a default color to the ColorPicker:

```cpp
buildrPattern.Widget(ColorPicker).Title("ColorPicker 1").Font("Tahoma", 12).Position(15, 200).Color(FGUI::COLOR(255, 255, 0)).SpawnIn(Container);

// or

buildrPattern.Widget(ColorPicker).Title("ColorPicker 1").Font("Tahoma", 12).Position(15, 200).Color({ 255, 255, 0 }).SpawnIn(Container);

// or

buildrPattern.Widget(ColorPicker).Title("ColorPicker 1").Font("Tahoma", 12).Position(15, 200).Color(255, 255, 0).SpawnIn(Container);
```

_NOTE:_ The process is the same for Labels.

_NOTE:_ There's an extra function added into the pattern: `Color`. As you can see, there's multiple ways you can add a new color. Just pick the one you think looks better.

***

### What's next?
Next you will learn about the [AddTab](https://github.com/otvv/fgui/wiki/AddTab) function.