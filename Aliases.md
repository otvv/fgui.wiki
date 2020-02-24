# Aliases

<h4>Here is where the magic happens:</h4>

So, you're probably wondering how this library can work on so many graphics APIs right? Well, the answer to that is simple. We will use aliases. (..Or templates/pointers. Honestly, I couldn't came up with a decent name.)
I won't explain what an alias is or does, but in C the closest thing you can compare this with is a `typedef`. If you are familiar with function hooking or variadic templates this won't be a problem for you.

<h4>Setting up:</h4>

Here, you'll understand why this library can work with DirectX, OpenGL, Vulkan or anything that can draw shapes and text on your screen.

<h6>First things first:</h6>

In the `FGUI/dependencies` folder you'll find a file called _"aliases.hpp"_. This is the file containing all aliases that the library currently use. (Text, Rectangles, Lines, etc.)

There you will find something like this:
```cpp 
using pDrawRectangle = std::add_pointer_t<void(int x, int y, int width, int height, const FGUI::COLOR &color)>;
```
* Where `x and y` being the position where the rectangle will be drawn on the screen;
* `width` and `height` being the size.
* And FGUI::COLOR is a struct with a constructor that holds 3 or 4 byte values. `FGUI::COLOR(255, 0, 0)` It uses RGBA as a color system.

```cpp
using pGetKeyState = std::add_pointer_t<bool(int key)>;
using pGetMousePos = std::add_pointer_t<const FGUI::POINT&()>;
```

<h6>Now what?</h6>

Now it's the not so fun part. You'll need to have your own drawing/input functions. (If you're using this for a cheat, you will probably be using DirectX and WinAPI functions. So you won't have any trouble finding corresponding functions on the internet.)

**In this example I will be using Valve's DirectX/OpenGL wrapper called Surface and their input interface (IInputSystem).**

### What we will have to do is: 
* Have functions matching the template declared on the aliases header file.
* Replace the templates with your own functions.

<h4>Example:</h4>

```cpp

void DrawRectangle( int x, int y, int w, int h, const FGUI::COLOR &color ) 
{
    ctx::game::surface->draw_set_color( color.m_ucRed, color.m_ucGreen, color.m_ucBlue, color.m_ucAlpha );
    ctx::game::surface->draw_filled_rect( x, y, x + w, y + h );
}
```
or
```cpp
bool GetKeyState(int key) 
{
   return ctx::game::input->is_button_down(key);
}

const FGUI::POINT &GetMousePos() 
{
  static FGUI::POINT temporary_point = {0, 0};

  // get cursor position
  ctx::game::surface->surface_get_cursor_pos(temporary_point.x, temporary_point.y);

  return temporary_point;
}

// or

bool GetKeyState(int key)
{
   return GetAsyncKeyState(key);
}

const FGUI::POINT &GetCursorPos() 
{
  // NOTE: This is the WinAPI POINT struct.
  static POINT temporary_point = { 0, 0 }

  GetCursorPos(&temporary_point)

  return { temporary_point.x, temporary_point.y };
}

```

_NOTE 1.0:_ Note that the first function is following the rectangle template declared on the aliases header file.

After setting up your wrapper functions, or switching the arguments of existing functions to match the templates, you will need to replace the aliases with your own functions.

<h6>How can I do that?</h6>

It's simple. Follow the code below to replace the aliases:

```cpp
FGUI::Render.Rectangle = Rectangle;
FGUI::INPUT.GetKeyState = GetKeyState;
FGUI::INPUT.GetMousePos = GetMousePosition;
```
_NOTE 2.0:_ You will need to do that for every alias that the library is currently using. 

_NOTE 2.1:_ You don't need to have all of them, just the mandatory ones. 

_NOTE 2.2:_ Make sure to do that only once! I recommend doing this before your application starts using the library.


I'll provide more examples on this page later.

***

### What's next?
Next you will learn how to create your first [form](https://github.com/otvv/fgui/wiki/Form).
