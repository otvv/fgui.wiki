## CForm::AddTab

<h4>What it does:</h4>

This function adds a new tab inside the Form.

<h4>Parameters:</h4>

This function takes a `std::shared_ptr<FGUI::CTab>` as an argument. 
The argument is: The instance (pointer) of the tab that you want to add into the Form.

<h4>Widgets:</h4>

List of widgets that are using this function:

* `Form`
* `Tab` (Not implemented yet.)

<h4>Setting up a Tab</h4>

Here's how you can add a new tab into the Form:

```cpp
buildrPattern.Widget(Tab).Title("Tab").Font("Tahoma", 12, true).Spawn(Form);
```

_NOTE:_ For more tabs, just repeat the same process.

After adding this into your menu, You should have a [Form](https://github.com/otvv/fgui/wiki/Form) with 1 tab.

***

### What's next?
Next you will learn about the [AddForm](https://github.com/otvv/fgui/wiki/AddForm) function.