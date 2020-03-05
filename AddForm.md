## CForm::AddForm

<h4>What it does:</h4>

This function adds a new Form into the Form container. In other words it will add a new Form into the stack. (Multiple Form support.)

<h4>Parameters:</h4>

This function takes a `std::shared_ptr<FGUI::CForm>` as an argument. 
The argument is: The instance (pointer) of the form that you want to add.

<h4>Widgets:</h4>

List of widgets that is using this function:

* `Form`

<h4>Setting up a child Form</h4>

Here's how you can add a new Form:

```cpp
buildrPattern.Widget(ChildForm).Title("Child Form").Size(725, 345).Position(200, 200).Font("Tahoma", 12, true).Key(KEY_INSERT).Spawn(Form, ChildForm);
```

_NOTE:_ You might've noticed that the Spawn function is a little different. This function takes an instance of the main Form (aka. The parent Form) and the Form that we want to add.

_NOTE:_ You don't need to call the `Spawn` function for normal Forms.

After adding this into your menu, You should have a Second [Form](https://github.com/otvv/fgui/wiki/Form) added. You can toggle it with the key you set. _(You will be able to toggle Forms with another widget soon.)_

***

### What's next?
Next you will learn about the [AddWidget](https://github.com/otvv/fgui/wiki/AddWidget) function.