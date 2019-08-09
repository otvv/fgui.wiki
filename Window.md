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
fgui::set_key(KEY_HOME); /* menu toggle key
fgui::register_window(window); /* populate the window container */

```
_NOTE 1:_ If you plan on using multiple windows, All you have to do is make another pointer and setup it. (Following the code above.)

_NOTE 2:_ You can use a macro to create your windows aswell. 

```cpp 
fgui::element_font title_font = { "Tahoma", 12, 0x080 /* SHADOW */, true }; 

ADD_WINDOW(window, 200, 200, "Hello World", 720, 345, KEY_HOME, title_font); /* position, window title, window size, window font */ 
ADD_WINDOW(window2, 15, 15, "World Hello", 300, 450, KEY_F1, title_font); 

// At some point you will be able to toggle windows using a element.
```
_NOTE 3:_ When using the macros you won't need to call the `register_window` and `set_key` functions. (The macro does that for you.)

<h5>Setting up the cursor:</h5>
For your window be able to work properly you will need to set up the type of cursor you want to use (Hand, Arrow, Pipette, IBeam) and the cursor state. (Unlocked/Locked)

```cpp
fgui::set_cursor(fgui::cursor_type::ARROW); /* cursor type */
fgui::set_cursor_state(fgui::cursor_state::UNLOCKED); /* cursor state */

// macro
REGISTER_CURSOR(fgui::cursor_type::ARROW, fgui::cursor_state::UNLOCKED);
```
_NOTE 1:_ You can take a look at `FGUI/definitions/definitions.hh` and `FGUI/handler/handler.hh` for more info about cursors.

_NOTE 2:_ You can set a custom cursor for a specific element. **E.g:** If the cursor is on a color picker, change the cursor to a pippete.

<h4>Now what?</h4>

Now all you have to do is call this function: `fgui::render_windows` on your drawing thread.

```cpp
fgui::render_windows(window); /* window being the pointer of the first window you created. */
```
_NOTE 1:_ If you have more than one window, you only need to pass the first one as an argument. The framework will handle the rest for you.

***

### What's next

Now that you have learned how the container system works, you will need to learn more about [elements](https://github.com/iFloody/fgui/wiki/Elements) and [macros](https://github.com/iFloody/fgui/wiki/Macros) (This can make your life very easy).