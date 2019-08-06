# Window Creation

<h4>Creating the window: </h4>

This framework uses smart pointers for its elements (containers, controls, tabs, etc)
So you can create a new pointer for the window, make a unordered_map for the elements, anything you want as long as it is/contains a smart pointer of the element you want to create.

### Example:

In this example I'll be using a simple shared pointer. 

```cpp 
std::shared_ptr<fgui::container> window
```
The `container` class holds various elements and is used in this framework as windows and groupboxes.
Elements, including other containers, registered inside of a container will be drawn and updated in a loop running inside of the containers draw and update functions respectively. If the container is run without being registered as an element in another container, meaning it does not have a parent, it will function as a window.

If you run the element updates for a container that is not added to another container like so;
```cpp 
window->update();
window->draw();
```
It will result in a window being generated.

**NOTE:** Although it only makes a 1 frame difference, the draw function should be called after the update function, in order to accurately display how the menu is positioned.

In the container class's update function, the cursor style is changed.
The framework uses a seperate cursor system to windows, and in order to display the cursor you need to call `draw_cursor();` after the main window as such:

```cpp 
window->update();
window->draw();
draw_cursor();
```
***

### What's next

Now that you learned how to create and draw a simple window, you'll need to learn about [elements](https://github.com/iFloody/fgui/wiki/Elements) and [macros](https://github.com/iFloody/fgui/wiki/Macros).