# Aliases

<h4>Here is where the magic happens:</h4>

So, you're probably wondering how this framework can work on so many graphics APIs right? Well, the answer to that is simple. We will use aliases. (..Or templates. Honestly, I couldn't came up with a better name.)
I won't explain what an alias is or does, but in C the closest thing you can find is a `typedef`. If you are familiar with function hooking this won't be a problem for you.

<h4>Setting up:</h4>

Here, you'll understand why this framework can work with DirectX, OpenGL, Vulkan or anything that can draw shapes and text on your screen.

<h6>First things first:</h6>

In the `FGUI/dependencies` folder you'll find a file called _"aliases.hh"_. This is the file containing all aliases that the framework can use. (Text, Rectangles, Lines, etc.)

There you will find something like this:
```cpp 
using rectangle_alias = std::add_pointer_t<void(int x, int y, int width, int height, fgui::color color)>;
```
* Where `x and y` being the position where the rectangle will be drawned on the screen;
* `width` and `height` being the size.
* And color is a class with a constructor that holds 3 or 4 integer values. `(fgui::color(255, 0, 0)` It uses RGBA as a color system.

```cpp
using key_held_alias = std::add_pointer_t<fgui::state(const fgui::key &key)>;
using mouse_position_alias = std::add_pointer_t<fgui::point()>;
```

<h6>Now what?</h6>

Now it's the not so fun part. You'll need to have your own drawing/input functions. (If you're using this for a cheat, you will probably be using DirectX and WinAPI functions. So you won't have any trouble finding corresponding functions on the internet.)

**In this example I will be using Valve's DirectX/OpenGL wrapper called Surface and their input interface (IInputSystem).**

### What we will have to do is: 
* Have functions matching the template declared on the aliases header file.
* Replace the templates with your own functions.

<h4>Example:</h4>

```cpp

void rectangle( int x, int y, int w, int h, fgui::color color ) 
{
    ctx::game::surface->draw_set_color( color.m_red, color.m_green, color.m_blue, color.m_alpha );
    ctx::game::surface->draw_filled_rect( x, y, x + w, y + h );
}
```
or
```cpp
bool get_key_state(int key) 
{
   return ctx::game::input->is_button_down(key);
}

fgui::point get_mouse_position() 
{
  static fgui::point temporary_point = {0, 0};

  // get cursor position
  ctx::game::surface->surface_get_cursor_pos(temporary_point.x, temporary_point.y);

  return temporary_point;
}

// or

bool get_key_state(int key)
{
   return GetAsyncKeyState(key);
}

fgui::point get_mouse_position() 
{
  // NOTE: This is the Win API POINT struct.
  POINT temporary_point = { 0, 0 }

  // get cursor position
  GetCursorPos(&temporary_point)

  return { temporary_point.x, temporary_point.y };
}

```

_NOTE 1.0:_ Note that the first function is following the rectangle template declared on the aliases header file.

After setting up your wrapper functions, or switching the arguments of existing functions to match the templates, you will need to replace the aliases with your own functions.

<h6>How can I do that?</h6>

It's simple. Follow the code above to replace the aliases:

```cpp
fgui::render.rectangle = rectangle;
fgui::input.get_key_state = get_key_state;
fgui::input.get_mouse_position = get_mouse_position;
```

_NOTE 2.0:_ You will need to do that for every alias that the framework is currently using. 
(The ones that are mandatory are marked with a "\\*".)

_NOTE 2.1:_ You don't need to have all of them, just the mandatory ones. 

_NOTE 2.2:_ Make sure to do that only once! I recommend doing this before your application starts using the framework. (If you are using this for a cheat, call that on your cheat entry point.)


I'll provide more examples on this page later.

***

### What's next?
Next you will learn how to create your first [window](https://github.com/iFloody/fgui/wiki/Window).
