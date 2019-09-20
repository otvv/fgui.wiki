# Macros

<h4>Introduction:</h4>

When setting up elements, you will note that it can be quite repetitive and sometimes confusing. So that's why the macros exists (in this case at least). So you won't have to use 4 to 5 lines to setup one element. Instead you will be using just one line. With this the code will be a lot cleaner and easy to understand.

<h6>Example:</h6>

```cpp

// Font
fgui::element_font element_foint = { "Tahoma", 12, 0x010 /* ANTIALIAS */, false };

// Normal
checkbox = std::make_shared<fgui::checkbox>();
checkbox->set_title("Checkbox");
checkbox->set_position(15, 15);
checkbox->set_identificator("vars.checkbox");
checkbox->set_font(element_font);  
parent->add_control(checkbox, -1);

// Macro
ADD_CHECKBOX(checkbox, 15, 15, "Checkbox", "vars.checkbox", element_font, parent, -1);
```

The framework also have "shared" macros. In other words, a macro that can be used by multiple elements.
Like the `ADD_ITEM` or `ADD_FUNCTION` macro.

<h6>Example:</h6>

```cpp
ADD_COMBOBOX(combobox, 20, 15, "Combobox", "vars.combobox", element_font, parent, -1);
ADD_ITEM(combobox, "Item 1", 1); /* element pointer, item name, item value */
ADD_ITEM(combobox, "Item 2", 2);

ADD_MULTIBOX(multibox, 20, (15 + 35), "Multibox", "vars.multibox", element_font, parent, -1);
ADD_ITEM(multibox, "Item 1", true); /* element pointer, item name, selected state */
ADD_ITEM(multibox, "Item 2", false);
```
or
```cpp
ADD_COMBOBOX(combobox, 20, 15, "Combobox", "vars.combobox", element_font, parent, -1);
ADD_FUNCTION(combobox, function); // This will call a function whenever a item is selected on the combobox.

ADD_BUTTON(button, 15, (15 + 35), "Button", 250, 25, element_font, parent, -1);
ADD_FUNCTION(button, function); // This will call a function whenever the button is clicked.
```
 
The framework also have macros that are exclusive to some elements, like the `ADD_COLOR` macro or the `ADD_BOUNDARIES_TEXT`.

<h6>Example:</h6>

```cpp
// Slider
ADD_SLIDER(slider, 15, 15, "Slider", 150.f, 0.f, 255.f, "vars.slider", element_font, parent, -1);
ADD_BOUNDARIES_TEXT(slider, "Transparent", "Opaque"); /* slider pointer, min value text, max value text */ 

// Colorlist
ADD_COLORLIST(colorlist, 15, 15, "Colorlist", 450, 200, "vars.colorlist", element_font, parent, -1);
ADD_COLOR(colorlist, fgui::color(255, 0, 0), false); /* colorlist pointer, default color, gradient state */
``` 

The framework also have macros that can be used on every element. `ADD_CONTROLLER` and `ADD_TOOLTIP`.
The first one, makes your element be controlled by another element. Lets say you have four tabs and you want your container element to be displayed on the second tab, you will do something like that:

```cpp
ADD_CONTAINER(container, 15, 15, "Groupbox", 280, 360, element_font, parent, 1); 
ADD_CONTROLLER(container, tab); /* element to be controlled, controller */

// NOTE 1: Instead of -1 (the default value), I am using 1. This `1` equals to the tab id, in this case the second tab.

// NOTE 2: On the controller, we can use other elements too. Like Comboboxes, Checkboxes, Multiboxes or Listboxes.
```

And the second one: `ADD_TOOLTIP`, adds a tooltip when you hover the element. 

```cpp
ADD_CHECKBOX(checkbox, 15, 15, "Checkbox", "vars.checkbox", element_font, parent, -1);
ADD_TOOLTIP(checkbox, "This is a checkbox."); /* element pointer, tooltip text */
```

For more information about the available macros, you can always read the framework code. See `FGUI/FGUI.hh`.

***

# What's next?

You can learn more about elements [here](https://github.com/iFloody/fgui/wiki/Elements).