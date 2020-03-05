# Form

<h4>Creating your first form:</h4>

If you are here, you're probably wondering how to create (and draw) a Form. With the help of the _Builder Pattern_, you can create widgets with ease.

<h4>Introduction:</h4>

So we can start setting up our Form we will need a pointer (instance) of the `FGUI::CForm` class. You can create one by using smart pointers. (More specifically a `std::shared_ptr`.)

<h6>First things first:<h6>

In this example I'll be using a normal `std::shared_ptr` to make things easy to understand.

_(I DON'T RECOMMEND USING MAPS or UNORDERED_MAPS, THINGS CAN BECOME VERY CONFUSING AFTER A WHILE AND THEN CAUSING A LOT OF PROBLEMS.)_

So this shared_ptr will take 1 template argument, a pointer of the `FGUI::CForm` class.

It will look something like this: `std::shared_ptr<FGUI::CForm> Form`

After you create your instance, it's time to initialize it.

```cpp
Form = std::make_shared<FGUI::CForm>();
```

Now we will need an instance of the `FGUI::CBuilder` class. (The builder pattern.)

With this one, you won't need those FancySmartPointersTechnologies™, you can just make a simple object, like any normal human being would do: `FGUI::CBuilder buildrPattern;`

<h4>Setting up:</h4>

Now that we have everything we need, we can finally start setting up our Form.

You just follow the ~flow~ builder pattern, like this:

```cpp
Form = std::make_shared<FGUI::CForm>();
buildrPattern.Widget(Form).Title("Hello World!").Size(725, 345).Position(200, 200).Font("Tahoma", 12, true).Key(KEY_HOME);

// or if you want to add a child form
std::shared_ptr<FGUI::CForm> ChildForm = std::make_shared<FGUI::CForm>();
buildrPattern.Widget(ChildForm).Title("Child Form").Size(725, 345).Position(200, 200).Font("Tahoma", 12, true).Key(KEY_INSERT).Spawn(Form, ChildForm);
```
_NOTE:_ You'll only need to call the `Spawn` function when you are adding a child form into the menu.

_NOTE:_ There's no particular order on which function you call first.

_NOTE:_ Make sure to call this ONLY ONCE! (Preferably when you initialize your application.)

* `Widget()` takes the Widget pointer, in that case the Form.
* `Title()` is the Widget title.
* `Size()` Widget size. (width, height)
* `Position()` Widget initial position. (x, y)
* `Font()` Widget font. (family, size, bold, flags)
* `Key()` Widget key. (toggle key)
* `Spawn()` Takes the parent form and child form pointers. (parent_form, child_form)

<h4>Rendering your first Form</h4>

Now that you have created your Form, it's time to draw it. For this, we'll need to call this function: `CForm::Render`.

You just call that function on your drawing thread, like this:
```cpp
Form->Render();
```

_NOTE_: Even if you have a child form, the parent form will handle the drawing of it, so don't worry.

## Result:

_PENDING IMAGE_

***

### What's next?
Next you will learn how to add [Tabs](https://github.com/otvv/fgui/wiki/Tabs) inside the Form.