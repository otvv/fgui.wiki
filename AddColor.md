## CWidgets::AddColor

<h4>What it does:</h4>

This function adds a new entry inside the ColorList. In other words it will add a new color to the list.

<h4>Parameters:</h4>

This function takes a `std::string` a `FGUI::COLOR` and a optional `bool` as arguments. 
The arguments are: The color identificator (name), default color and the "gradient" state. (defaults to false)

_NOTE:_ You don't need to set the gradient state.

<h4>Widgets:</h4>

List of widgets that are using this function:

* `ColorList`
* `ColorPicker`
* `Label`

<h4>Setting up a ColorList</h4>

Here's how you can add a new entry to the ColorList:

```cpp
buildrPattern.Widget(ColorList).Title("ColorList").Font("Tahoma", 12).Position(30, 30).Size(200, 300)
.Color("Color 1", FGUI::COLOR(255, 255, 0))
.Color("Color 2", FGUI::COLOR(0, 255, 255, 255))
.Color("Color 3", 65, 25, 245)
.Color("Color 4", 245, 25, 65, 200) // 200 = alpha
.Color("Color 5", {255, 75, 75})
.Color("Color 6", {75, 75, 255, 255}).SpawnIn(Container);
```
_NOTE:_ The process is the same for the ColorPicker and Labels.

_NOTE:_ There's an extra function added into the pattern: `Color`. As you can see, there's multiple ways you can add a new color. Just pick the one you think looks better.

After adding this into your menu, You should have a [ColorList](https://github.com/otvv/fgui/wiki/ColorList) with 6 colors.

***

### What's next?
Next you will learn about the [AddTab](https://github.com/otvv/fgui/wiki/AddTab) function.