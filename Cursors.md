# Cursors

<h4>What it is?</h4>

A cursor is a indicator used to show the current position of your pointing device (mouse).
Without it you won't be able to use the framework properly.

<h4>Selecting the cursor:</h4>

First you will need to select the type of cursor you want to be displayed.
You can do that by calling this function where you initialize your [window](https://github.com/iFloody/fgui/wiki/Window): `fgui::handler::set_cursor(fgui::cursor_type type);`

<h4>Enabling input</h4>

Now that you have selected the type of cursor you want the window to use, you will need to enable input. You  do that by calling this other function: `fgui::handler::set_input_state(fgui::input_state state);`

<h6>Usage:</h6>

```cpp
fgui::handler::set_cursor(fgui::cursor_type::ARROW); /* see definitions.hh for the types of cursors currently available */
fgui::handler::set_input_state(fgui::input_state::UNLOCKED); /* see definitions.hh for input states */
```
You can use the macro that comes with the framework as well:

```cpp
REGISTER_CURSOR(fgui::cursor_type::ARROW, fgui::input_state::UNLOCKED);
```

<h4>Drawing the cursor:</h4>

For the cursor to draw, we have the function `fgui::handler::draw_cursors()`. But don't worry, you won't need to call this function anywhere! The framework does that for you. (See [window](https://github.com/iFloody/fgui/wiki/Window))


<h4>Dynamic cursors:</h4>

The framework comes with a very basic implementation of dynamic cursors. It will change cursors based on actions. 

<h6>For instance:</h6> When you are hovering on a clickable element, it will change to the HAND cursor, when you are resizing a container it will change to the RESIZE cursor or when you are moving the container it will change to the MOVE cursor.

Since the framework is very customizable, you can do other stuff as well, like: Change the cursor to a PIPETTE when hovering a [Color Picker](https://github.com/iFloody/fgui/wiki/Colorpicker) or the IBEAM cursor when hovering on a [Textbox](https://github.com/iFloody/fgui/wiki/Textbox).