# Window Creation

<h4>Creating the window: </h4>

This framework uses smart pointers for its elements (containers, controls, tabs, etc)
So you can create a new pointer for the window, make a unordered_map for the elements, anything you want as long as it is/contains a smart pointer of the element you want to create.

### Example:

In this example I will be using a simple shared pointer. 

```cpp 
std::shared_ptr<fgui::container> window
```
The `container` element have 2 modes: The _window mode_ and the container mode. The window mode is enabled when you don't have a parent element bound to it. The _container mode_ gets enabled when you do have a parent element bound to the container so it starts behaving like a groupbox.
Controls, tabs, and other containers, registered inside of another container will be drawn and updated in a loop inside the parent container. (aka. It can be the main container (window) or the container working as a groupbox.)

Now that you know the basics of the container element, you can start setting up your window.

<h4>Setting up your first window:</h4>

What you will need to do:

* Initialize the pointer that you declared earlier;
* Setup the window (Size, position, name, etc);
* Draw the menu

```cpp

// initialize the window instance
window = std::make_shared<fgui::container>();

window->set_position(200, 200); /* window position on your screen */
window->set_size(720, 345); /* window size */
window->set_font("Tahoma", 12, 0x080 /* SHADOW */, true); /* family name, font size, font flag, bold */
window->set_title("Hello World"); /* window title */
```
<h5>Setting up the cursor:</h5>
For your window be able to work properly you will need to set up the type of cursor you want to use (Hand, Arrow, Pipette, IBeam) and the cursor state. (Unlocked/Locked)

```cpp
fgui::set_cursor(fgui::cursor_type::ARROW); /* cursor type */
fgui::set_cursor_state(fgui::cursor_state::UNLOCKED); /* cursor state */
```
_NOTE 1:_ You can take a look at `FGUI/definitions/definitions.hh` for more info about the cursors.

_NOTE 2:_ You can set a custom cursor for a specific element. **E.g:** If the cursor is on a color picker, change the cursor to a pippete.

<h4>Now what?</h4>

Before you do anything, make sure to call these four functions on your drawing thread:

```cpp
fgui::input.poll_input();
window->update();
window->draw();
fgui::draw_cursor();
```

_NOTE 1:_ Remember to call the `poll_input` function before all others.

_NOTE 2:_ You can make a little wrapper for all that, to make your life easier: 

```cpp
void render_window() 
{    
   /*
    * This will change in the future.
    * The goal is for the framework do all the heavy work for you.
    */

    // poll input (this needs to be called before you use any input functions)
    fgui::input.poll_input();

    // window toggle 
    if (fgui::input.get_key_press(KEY_HOME))
        window->set_state(!window->get_state());
    
    // check if the container is opened
    if (window->get_state()) 
    {   
        // draw and update the window
        window->update();
        window->draw();
    
        // draw cursor
        fgui::cursors();
    }
}
```

_NOTE 3:_ Although it only makes a 1 frame difference, the draw function should be called after the update function. (In order to accurately display how the menu is positioned.)

***

### What's next

Now that you have learned how the container system works, you will need to learn more about [elements](https://github.com/iFloody/fgui/wiki/Elements) and [macros](https://github.com/iFloody/fgui/wiki/Macros) (This can make your life very easy).