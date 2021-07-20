## CWidgets::GetTitle

<h4>What it does:</h4>

This function returns the current title of the widget. 

<h4>What it returns:</h4>

This function returns a `std::string` instance. _(title)_

<h4>Widgets:</h4>

List of widgets that are using this function:

* All of them. 

<h4>Example:</h4>

Let's say I want to display the current Form title on a watermark.

```cpp

FGUI::RENDER.Text(10, 10, fntWatermark, FGUI::COLOR(200, 200, 200), ExampleForm->GetTitle());
```

_NOTE:_ This is just an example of what you could do with this function, feel free to use your creativity.

***

### What's next?
Next you will learn about the [GetFlags](https://github.com/otvv/fgui/wiki/GetFlags) function.