# Checkbox

<h4>What it does?</h4>

--INSERT DESCRIPTION HERE--

<h4>Implementing the element into a window</h4>

First you need to declare a pointer for this element:

```cpp
std::shared_ptr<fgui::checkbox> example_checkbox;
```

<h6>Setting up the checkbox</h6>

--POINT OUT THE MANDATORY STUFF FOR A ELEMENT TO WORK (FONT, ELEMENT TO BE BOUND, etc)--

Now we can start setting up the checkbox.

```cpp
example_checkbox->set_title("My Checkbox");
example_checkbox->set_font(element_font);
example_checkbox->set_position(15, 15);
example_checkbox->set_identificator("variable.my_checkbox");
window->add_control(~you know what to put here~);
```

You can use macros to add an element too.

```cpp
ADD_CHECKBOX(example_checkbox, 15, 15,  "My Checkbox", "variable.my_checkbox", element_font, window);
```

***

Macros

You can know more about macros [here](https://github.com/iFloody/fgui/wiki/Macros).
