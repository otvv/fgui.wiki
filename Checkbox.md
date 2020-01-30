# Checkbox

<h4>What it does?</h4>

The checkbox is a control that allows the user to make a binary choice. True or false in other words.
I don't think there is much to explain here, since it's pretty obvious what it does.

<h4>Implementing the element into a window:</h4>

First you need to declare a pointer for this element:

```cpp
std::shared_ptr<fgui::checkbox> example_checkbox;
```

<h6>Setting up the checkbox</h6>

Before we start setting up our checkbox, you will need 2 things: 

* A parent control. (It can be a container or a groupbox.)
* A font. (You can use the `fgui::element_font` struct to help you with that.)

<h6>Example:</h6>

```cpp
Template: { FONT_FAMILY, FONT_SIZE, FONT_FLAGS, BOLD };

fgui::element_font element_font = { "Tahoma", 12, 0x010 /* ANTIALIAS */, false };
```

Or you can declare the font manually for each element.

```cpp
example_checkbox->set_font("Tahoma", 12, 0x010 /* ANTIALIAS */, false);
```

Now we can start setting up the checkbox.

```cpp
example_checkbox->set_title("My Checkbox");
example_checkbox->set_font(element_font)
example_checkbox->set_position(15, 15);
example_checkbox->set_identificator("variable.my_checkbox");
parent->add_control(example_checkbox, -1, false); /* element, element_page (defaults to -1) and manual size (defaults to false) */
```

(`parent` being a pointer to the container class or a groupbox.)

You can use the macro that comes with the framework as well:

```cpp
ADD_CHECKBOX(example_checkbox, 15, 15, "My Checkbox", "variable.my_checkbox", element_font, parent, -1);
```

<h4> How to use the checkbox:</h4>

It's really simple, you can use the pointer that you've declared earlier.

Since this framework was built using object oriented programming, we can use that to our advantage, so we won't need to declare extra variables and bound it to our control, we can just call the function that checks if the checkbox is "checked" or not.

```cpp
example_checkbox->get_state();
```

_NOTE 1:_ You can go to `FGUI/controls/checkbox.hh` for more info about the checkbox functions.


<h6>Usage:</h6>

```cpp
if (example_checkbox->get_state()) 
{
      // do something
}
```

***

# Macros

You can know more about macros [here](https://github.com/iFloody/fgui/wiki/Macros).
