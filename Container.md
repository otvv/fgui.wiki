# Container

<h4>Introduction:</h4>

In FGUI we don't have Forms or GroupBoxes. Instead we have Containers. It will behave just like a normal Form _(Window)_ or a GroupBox.

<h4>How it works:</h4>

On FGUI we have our Widgets, they usually need a parent widget, the Container will just look at that. If the Container doesn't have a parent widget, it will work as a Form (Because logically it doesn't have anything above him, so it will become the parent of every widget added on the menu.), and if it does have a parent widget it will behave like a GroupBox.

<h4>First things first:</h4>

Here I will show how to setup your first Container with and without the [Builder Pattern](https://github.com/otvv/fgui/wiki/Builder-Pattern) and then proceeding to render it.

<h6>Example:</h6>

You will need to declare a pointer for your Widget and then initialize it: 

```cpp
std::shared_ptr<FGUI::CContainer> Container;
std::shared_ptr<FGUI::CContainer> GroupBox;
```

Now you can start setting up your widget with the [Builder Pattern](https://github.com/otvv/fgui/wiki/Builder-Pattern).

```cpp
FGUI::CBuilder buildrPattern;

// Window
Container = std::make_shared<FGUI::CContainer>();
buildrPattern.Widget(Container).Title("Container").Position(200, 200).Size(750, 450).Key(KEY_HOME).Font("Tahoma", 12);

// GroupBox
GroupBox = std::make_shared<FGUI::CContainer>();
buildrPattern.Widget(GroupBox).Title("GroupBox").Position(15, 35).Size(280, 300).Font("Tahoma", 12, true).SpawnIn(Container);
```
_NOTE:_ On the second example I've added a new function to the pattern: `SpawnIn` you will use this function to tell FGUI where do you want your widget to be spawned. In this case our GroupBox needs to be Spawned inside the Container (Window) so it can have a parent and then behave like a GroupBox.

<h5>Rendering:<h5/>

Now that we've created our Window and GroupBox, we need to render it. You just need to call one function.
Assuming that your Window pointer is declared and initialized correctly, you just need to call this function inside your drawing thread (_EndScene, PaintTraverse/Paint (Source Engine), etc._): 
```cpp
// inside paint traverse or w/e function you use to draw stuff on screen.
Container->Render()
```

***

### What's next?
Next you will learn how to create your first [ItemSelector](https://github.com/otvv/fgui/wiki/Item-Selector).
