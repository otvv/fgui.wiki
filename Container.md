# Container

<h4>Introduction:</h4>

In FGUI we don't have Forms or GroupBoxes. Instead we have Containers. It will behave just like a normal Form _(Window)_ or a GroupBox.

<h4>How it works:</h4>

Every widget on FGUI usually is attached to a Container. Even if we are going to add a new Container into the menu, we need to attach it into another Container, so if the Container has a parent widget (is attached to another Container), it will behave as a GroupBox and if it doesn't have any parent widget (doesn't have anything attached to it) it will behave like a window. (Logically it doesn't have anything above him, so it will become the parent of every widget added on the menu.)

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

_(There's other functions of the builder pattern that you can use when setting up a GroupBox Container or a Window Container.)_

<h5>Rendering:<h5/>

Now that we've created our Window and GroupBox, we need to render it. You just need to call one function.
Assuming that your Window pointer is declared and initialized correctly, you just need to call this function inside your drawing thread (_EndScene, PaintTraverse/Paint (Source Engine), etc._): 
```cpp
// inside paint traverse or w/e function you use to draw stuff on screen.
Container->Render() // NOTE: This is the Window pointer (aka. the Container that is behaving like a Window)
```

***

### What's next?
Next you will learn how to create your first [ItemSelector](https://github.com/otvv/fgui/wiki/Item-Selector).
