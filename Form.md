# Form

<h4>Creating your first form:</h4>

If you are here, you're probably wondering how to create (and draw) a Form. With the help of the _Builder Pattern_, you can create widgets with ease.

<h4>Introduction:</h4>

So we can start setting up our Form we will need a pointer (instance) of the _FGUI::CForm_ class. You can create one by using smart pointers. (More specifically a `std::shared_ptr`.)

<h6>First things first:<h6>

In this example I'll be using an `std::unordered_map` to make things easy to understand.

_(I DON'T RECOMMEND USING THIS METHOD, THINGS CAN BECOME VERY CONFUSING AFTER A WHILE AND THEN CAUSING A LOT OF PROBLEMS.)_

So this _unordered_map_ will take 2 arguments, a `std::string` to act as a token of sorts and a pointer of the `FGUI::CForm` class.

It will look something like this: `std::unordered_map<std::string, FGUI::CForm> Forms`

After you create your unordered map container, it's time to initialize the form.

```cpp
Forms["#MAIN_WINDOW"] = std::make_shared<FGUI::CForm>();

// "#MAIN_WINDOW" is the token, so make sure to use the same 
// name on all the places you're using your Form or any widget for that matter.
```

Now we will need an instance of the `FGUI::CBuilder` class. (The builder pattern.)

With this one, you won't need those FancySmartPointersTechnologies™, you can just make a simple object, like any normal human being would do: `FGUI::CBuilder buildrPattern;`

<h4>Setting up:</h4>

Now that we have everything we need, we can finally start setting up our Form.

You just follow the ~flow~ builder pattern, like this:

```cpp
Forms["#MAIN_WINDOW"] = std::make_shared<FGUI::CForm>();
buildrPattern.Widget(Forms["#MAIN_WINDOW"]).Title("Hello World!").Size(725, 345).Position(200, 200).Font("Tahoma", 12, true).Key(KEY_HOME);
```
_NOTE:_ There's no particular order on which function you call first.

_NOTE:_ Make sure to call this ONLY ONCE! (Preferably when you initialize your application.)

* `Widget()` takes an the Widget pointer, in that case the Form.
* `Title()` is the Widget title.
* `Size()` Widget size. (width, height)
* `Position()` Widget position. (x, y)
* `Font()` Widget font. (family, size, bold, flags)
* `Key()` Widget toggle key. (key)

<h4>Rendering your first Form</h4>

Now that you have created your Form, it's time to draw it. For this, we'll need to call this function: `CForm::Render`.

You just call that function on your drawing thread, like this:
```cpp
Forms["#MAIN_WINDOW"]->Render();
```

## Result:

_PENDING IMAGE_

***

### What's next?
Next you will learn how to add [Tabs](https://github.com/otvv/fgui/wiki/Tabs) inside the Form.