# Slider

<h4>What it does?</h4>

The slider is a control that allows the user to set a value by moving an indicator, usually horizontally.

<h4>Implementing the element into a window:</h4>

First you need to declare a pointer for this element:

```cpp
std::shared_ptr<fgui::slider> example_slider;
```

<h6>Setting up the slider</h6>

Before we start setting up our slider, you will need 2 things: 

* A parent control. (It can be a container or a groupbox.)
* A font. (You can use the `fgui::element_font` struct to help you with that.)

<h6>Example:</h6>

```cpp
Template: { FONT_FAMILY, FONT_SIZE, FONT_FLAGS, BOLD };

fgui::element_font element_font = { "Tahoma", 12, 0x010 /* ANTIALIAS */, false };
```

Or you can declare the font manually for each element.

```cpp
example_slider->set_font("Tahoma", 12, 0x010 /* ANTIALIAS */, false);
```

Now we can start setting up the slider.

```cpp
example_slider->set_title("My Slider");
example_slider->set_font(element_font)
example_slider->set_position(15, 15);
example_slider->set_identificator("variable.my_slider");
example_slider->set_value(10.f); // the slider will be set to 10 by default (THIS IS OPTIONAL)
example_slider->set_boundaries(0.f, 255.f); // slider range (0 to 255)
parent->add_control(example_slider, -1, false); /* element, element_page (defaults to -1) and manual size (defaults to false) */
```

(`parent` being a pointer to the container class or a groupbox.)

You can use the macro that comes with the framework as well:

```cpp
ADD_SLIDER(example_slider, 15, 15, "My Slider", 10.f, 0.f, 255.f, "variable.my_slider", element_font, parent, -1);
```

<h4> How to use the slider:</h4>

It's really simple, you can use the pointer that you've declared earlier.

Since this framework was built using object oriented programming, we can use that to our advantage, so we won't need to declare extra variables and bound it to our control, we can just call the function that returns the slider value.

```cpp
example_slider->get_value();
```

_NOTE 1:_ You can go to `FGUI/controls/slider.hh` for more info about the checkbox functions.


<h6>Usage:</h6>

```cpp
if (example_slider->get_value() > 0.f) 
{
      // do something
}
```
or 
```cpp
float custom_value = example_slider->get_value();

```

***

# Macros

You can know more about macros [here](https://github.com/iFloody/fgui/wiki/Macros).