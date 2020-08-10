## CTabPanel::AddTab

<h4>What it does:</h4>

This function adds a new tab inside a Container.

<h4>Parameters:</h4>

This function takes a `std::string` as an argument. 
The argument is: The name of the tab that you want to add into the Tab Panel.

<h4>Widgets:</h4>

List of widgets that are using this function:

* `TabPanel`

<h4>Setting up a Tab</h4>

Here's how you can add a new tab into the Tab Panel:

```cpp
buildrPattern.Widget(TabPanel).Tab("Tab 1")
.Tab("Tab 2")
.Tab("Tab 3")
.Tab("Tab 4")
.Tab("Tab 5")
.Font("Tahoma", 12, true).Position(..).Font(...).SpawnIn(Container);
```

After adding this into your menu, You should have a Tab Panel (widget) with 5 tab buttons.

***

### What's next?
Next you will learn about the [AddWidget](https://github.com/otvv/fgui/wiki/AddWidget) function.