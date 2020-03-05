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
using pGetCursorPos = std::add_pointer_t<const FGUI::POINT&()>;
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

// variables (you can put these inside a struct or w/e place you feel comfortable with.)
std::array<bool, 256> current_pressed_keys, old_pressed_keys;
FGUI::POINT cursor_position, cursor_position_delta;
int cursor_wheel_delta;
```

```cpp
void PullInput()
{
  static FGUI::POINT last_known_position = {0, 0};

  // copy new keys (current being pressed) to old keys (already pressed)
  std::copy(current_pressed_keys.begin(), current_pressed_keys.end(), old_pressed_keys.begin());

  for (std::size_t i = 0; i < 256; i++)
  {
    current_pressed_keys.at(i) = ctx::game::input_system->is_button_down(i);
  }

  // get cursor wheel delta
  cursor_wheel_delta = ctx::game::input_system->get_analog_delta(analog_code_t::MOUSE_WHEEL);

  // get cursor position
  ctx::game::input_system->get_cursor_position(&cursor_position.m_iX, &cursor_position.m_iY);

  // calculate the cursor position delta
  cursor_position_delta = {(cursor_position.m_iX - last_known_position.m_iX), (cursor_position.m_iY - last_known_position.m_iY)};

  // get last known position of the cursor
  last_known_position = cursor_position;
}

// or

void PullInput()
{
  // this is the WinAPI point struct.
  static POINT last_known_position = {0, 0};

  // copy new keys (current being pressed) to old keys (already pressed)
  std::copy(current_pressed_keys.begin(), current_pressed_keys.end(), old_pressed_keys.begin());

  for (std::size_t i = 0; i < 256; i++)
  {
    current_pressed_keys.at(i) = GetAsyncKeyState(i);
  }

  // get cursor wheel delta
  wrapper::get_wheel_delta(cursor_wheel_delta);
  // On WNDPROC: cursor_wheel_delta = (wParam / 120)
  // Just make a function that returns the result of "(wParam / 120)".
  // NOTE: This function is not necessary. If you remove it, you just won't be able to scroll with your mouse wheel.

  // get cursor position (this is the WinAPI 'POINT' struct)
  POINT temporary_pos = {0, 0};
  GetCursorPos(&temporary_pos);
  cursor_position = { temporary_pos.x, temporary_pos.y };

  // calculate the cursor position delta
  cursor_position_delta = {(cursor_position.m_iX - last_known_position.m_iX), (cursor_position.m_iY - last_known_position.m_iY)};

  // get last known position of the cursor
  last_known_position = cursor_position;
}

```

```cpp 
bool GetKeyState(int key_code)
{
  return current_pressed_keys.at(key_code);
}

bool GetKeyRelease(int key_code)
{
  return (!current_pressed_keys.at(key_code) && old_pressed_keys.at(key_code));
}

bool GetKeyPress(int key_code)
{
  return (current_pressed_keys.at(key_code) && !old_pressed_keys.at(key_code));
}

const FGUI::POINT &GetCursorPos() 
{
  return cursor_position;
}

const FGUI::POINT &GetCursorPosDelta()
{
  return cursor_position_delta;
}

int GetCursorWheelDelta()
{
  return cursor_wheel_delta;
}

bool IsCursorInArea(const FGUI::AREA &area)
{
  return (get_cursor_position().m_iX > area.m_iLeft && get_cursor_position().m_iY > area.m_iTop &&
          get_cursor_position().m_iX < area.m_iLeft + area.m_iRight && get_cursor_position().m_iY < area.m_iTop + area.m_iBottom);
}

```

_NOTE:_ Note that the first function is following the rectangle template declared on the aliases header file.

After setting up your wrapper functions, or switching the arguments of existing functions to match the templates, you will need to replace the aliases with your own functions.

<h6>How can I do that?</h6>

It's simple. Follow the code below to replace the aliases:

```cpp
FGUI::RENDER.Rectangle = Rectangle;

//

FGUI::INPUT.PullInput = PullInput;
FGUI::INPUT.GetKeyState = GetKeyState;
FGUI::INPUT.GetKeyRelease = GetKeyRelease;
FGUI::INPUT.GetKeyPress = GetKeyPress;
FGUI::INPUT.GetCursorPos = GetCursorPos;
FGUI::INPUT.GetCursorPosDelta = GetCursorPosDelta;
FGUI::INPUT.GetCursorWheelDelta = GetCursorWheelDelta;
FGUI::INPUT.IsCursorInArea = IsCursorInArea;
```
_NOTE:_ You will need to do that for every alias that the library is currently using.

_NOTE:_ You don't need to have all of them, just the mandatory ones.

_NOTE:_ Make sure to do that only once! I recommend doing this before your application starts using the library.

I'll provide more examples on this page later.

***

### What's next?
Next you will learn how to create your first [form](https://github.com/otvv/fgui/wiki/Form).
