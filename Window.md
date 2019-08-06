# Window Creation

<h4>Creating the window: </h4>

This framework uses smart pointers for its elements (containers, controls, tabs, etc)
So you can create a new pointer for the window, make a unordered_map for the elements, anything you want as long as it is/contains a smart pointer of the element you want to create.

### Example:

In this example I'll be using a simple shared pointer. 

```cpp 
std::shared_ptr<fgui::container> window
```

-- INSERT TUTORIAL HERE --

***

### What's next

Now that you learned how to create and draw a simple window, you'll need to learn about the [elements](https://github.com/iFloody/fgui/wiki/Elements) and [macros]((https://github.com/iFloody/fgui/wiki/Elements).