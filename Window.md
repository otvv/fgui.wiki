# Window Creation

<h4>Creating the window: </h4>

This framework uses smart pointers for its elements (more specifically shared pointers).
So you can create a new pointer for the window and make a unordered_map for the elements. You can use anything that you want as long as it is/contains a smart pointer of the element you want to create.

### Example:

In this example I will be using a normal shared pointer. 

```cpp 
std::shared_ptr<fgui::container> window
```
The `container` element have 2 modes: The _window mode_ and the _container mode_. The window mode is enabled when you don't have a parent element bound to it. The _container mode_ is enabled when you have a parent element bound to the container so it will start behaving like a [groupbox](https://github.com/iFloody/fgui/wiki/Groupbox).
Controls, Tabs, and other Containers (groupboxes) that are registered inside of a parent container will be drawned and updated in a loop inside the parent container.

Now that you know the basics of this element, you can start setting up your first window.

<h4>Setting up the window:</h4>

What you will need to do:

* Initialize the pointer that you declared earlier;
* Setup the window (Size, position, title, font, etc);
* Setup the input system (Cursor and state)
* Draw the menu

```cpp

// initialize the pointer
window = std::make_shared<fgui::container>();

window->set_position(200, 200); /* window position on your screen */
window->set_size(720, 345); /* window size */
window->set_font("Tahoma", 12, 0x080 /* SHADOW */, true); /* family name, font size, font flag, bold */
window->set_title("Hello World"); /* window title */
fgui::handler::register_window(window);
fgui::handler::set_key(KEY_HOME); /* menu toggle key */

```
_NOTE 1:_ If you are planning on using multiple windows, all you have to do is make another pointer and setup it. (Following the code above.)

_NOTE 2:_ You can use a macro to create your windows aswell. 

```cpp 
fgui::element_font title_font = { "Tahoma", 12, 0x080 /* SHADOW */, true }; 

ADD_WINDOW(window, 200, 200, "Hello World", 720, 345, KEY_HOME, title_font); /* position, window title, window size, window font */ 
ADD_WINDOW(window2, 15, 15, "Window 2", 300, 450, KEY_F1, title_font); 

// At some point the framework will let you toggle windows using a element (This is still possible, on the current state of the framework, but it is not something that the framework can do natively).
```
_NOTE 3:_ When using macros you won't need to call the `register_window` and `set_key` functions. (The macro does that for you.)

<h5>Setting up the input system:</h5>
For your window be able to work properly you will need to set up the type of cursor you want to use (Hand, Arrow, Pipette, IBeam) and to enable the keyboard/mouse input.

```cpp
fgui::set_cursor(fgui::cursor_type::ARROW); /* cursor type */
fgui::set_input_state(fgui::input_state::UNLOCKED); /* input state */

// macro
REGISTER_CURSOR(fgui::cursor_type::ARROW, fgui::input_state::UNLOCKED);
```
_NOTE 1:_ You can take a look at `FGUI/definitions/definitions.hh` and `FGUI/handler/handler.hh` for more info.

_NOTE 2:_ You can set a custom cursor for a specific element. **E.g:** If the cursor is on a color picker, change the cursor to a pipette, or if the cursor is on a textbox, change it to a IBeam, etc.

<h4>Now what?</h4>

Now all you have to do is call this function: `fgui::handler::render_window` on your drawing thread.

```cpp
fgui::handler::render_window();
```
_NOTE 1:_ Even if you have more than one window, the framework will still draw/handle all of them, so don't worry about it.

***

### What's next

Now that you have learned how the container system works, you will need to learn more about [elements](https://github.com/iFloody/fgui/wiki/Elements) and [macros](https://github.com/iFloody/fgui/wiki/Macros) (This can make your life very easy).