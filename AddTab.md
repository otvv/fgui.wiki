## CTabs::AddTab

<h4>What it does:</h4>

This function adds a new tab inside a Container.

<h4>Parameters:</h4>

This function takes a `std::shared_ptr<FGUI::CTabs>` as an argument. 
The argument is: The instance (pointer) of the tab that you want to add into the Form.

<h4>Widgets:</h4>

List of widgets that are using this function:

* `Tab`

<h4>Setting up a Tab</h4>

Here's how you can add a new tab into the Form:

```cpp
buildrPattern.Widget(Tab).Tab("Tab 1")
.Tab("Tab 2")
.Tab("Tab 3")
.Tab("Tab 4")
.Tab("Tab 5")
.Font("Tahoma", 12, true).Position(..).Font(...).SpawnIn(Container);
```

After adding this into your menu, You should have a Tab widget (panel) with 5 tab buttons.

***

### What's next?
Next you will learn about the [AddWidget](https://github.com/otvv/fgui/wiki/AddWidget) function.