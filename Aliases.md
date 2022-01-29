# Aliases

<h4>Here is where the magic happens:</h4>

So, you're probably wondering how this library can work on multiple graphics APIs right? Well, the answer to that is simple. We will use aliases. (..Or templates/pointers. Honestly, I couldn't came up with a decent name.)
I won't explain what an alias is or does, but in C the closest thing to it, is a `typedef`. If you are familiar with function hooking or variadic templates this won't be a problem for you.

<h4>Setting up:</h4>

Here, you'll understand why this library can work with DirectX 9/10 and OpenGL.

<h6>First things first:</h6>

In the `FGUI/internal` folder you'll find a file called _"aliases.hpp"_. This is the file containing all aliases that the library currently use. (Text, Rectangle, Line, Gradient, etc.)

There you will find something like this:
```cpp 
using pDrawRectangle = std::add_pointer_t<void(int x, int y, int width, int height, FGUI::COLOR color)>;
```
* Where `x and y` being the position where the rectangle will be drawn on the screen;
* `width` and `height` being the size.
* And FGUI::COLOR is a struct with a constructor that can hold 3 or 4 `unsigned char` as arguments. `FGUI::COLOR(255, 0, 0, 255)` It uses RGBA as a color system.

```cpp
using pGetKeyHeld = std::add_pointer_t<bool(unsigned int key)>;
```
* Where `key` being the key that you want to check if it's being held.


<h6>Now what?</h6>

Now it's the not so fun part. You'll need to have your own drawing/input functions.

**In this example I will be using Valve's DirectX wrapper called Surface and their input wrapper (InputSystem).**

### What we will need: 
1. Have functions matching the template declared on the aliases header file.
2. Replace the templates with your own functions.

<h4>Examples:</h4>

```cpp
void DrawRectangle(int x, int y, int w, int h, FGUI::COLOR color) 
{
    ISurface->DrawSetColor(color.m_ucRed, color.m_ucGreen, color.m_ucBlue, color.m_ucAlpha);
    ISurface->DrawFilledRect(x, y, x + w, y + h);
}

```
_NOTE:_ Note that the first function is following the rectangle template declared on the aliases header file.

_NOTE:_ In theory FGUI can work with anything that can draw shapes and text. As long as you have the functions to draw it, you can just point your drawing functions to the FGUI aliases and it should work. Even if FGUI doesn't explicitly supports it. (The same thing goes for the input aliases)

```cpp
bool IsKeyHeld(unsigned int key_code)
{
  return m_prgpCurrentPressedKeys.at(key_code);
}
```
After setting up your wrapper functions, or switching the arguments of existing functions to match the templates, you will need to replace the aliases with your own functions.

<h6>How can I do that?</h6>

It's simple. Follow the code below to replace the aliases:

```cpp
FGUI::RENDER.Rectangle = DrawRectangle;
// 
FGUI::INPUT.IsKeyHeld = IsKeyHeld;
```
_NOTE:_ You will need to do that for the aliases that the library is currently using.

_NOTE:_ Make sure to do that only once! I recommend doing this before your application starts using the library.

***

### What's next?
Next you will learn how to create your first [Container (Window)](https://github.com/otvv/fgui/wiki/Container).
