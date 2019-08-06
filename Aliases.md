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
using poll_input_alias = std::add_pointer_t<void()>;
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
void poll_input() 
{

	// copy new keys (currently being pressed) to old keys (already pressed)
	std::copy( input_variables.keys.begin(), input_variables.keys.end(), input_variables.old_keys.begin() );

	for ( std::size_t i = 0; i < 256; i++ )
		input_variables.keys[ i ] = ctx::game::input_system->is_button_down( button_code_t( i ) );

	// mouse position
	fgui::input.get_mouse_position( input_variables.cursor.x, input_variables.cursor.y );
}
```

_NOTE 1.0:_ Note that the first function is following the rectangle template declared on the aliases header file.

_NOTE 1.1_ The second function doesn't have any arguments.

_NOTE 1.2:_ "input_variables.keys" and "input_variables.old_keys" being a boolean array with size 256 and input_variables.cursor being a fgui::point variable. (Take a look at: `FGUI/dependencies/definitions.hh`.)

After setting up your wrapper functions, or switching the arguments to match the templates, you will need to replace the aliases with your functions.

<h6>How can I do that?</h6>

It's simple. Follow the code above and replace the aliases with your own functions. 

```cpp
fgui::render.rectangle = rectangle;
fgui::input.poll_input = poll_input;
```

_NOTE 2.0:_ You Will need to do that for every alias that the framework is currently using. 
(The ones that are mandatory, are marked with a "*".)

_NOTE 2.1:_ Also, you don't need to have all aliases, just the ones that the framework is using. 

_NOTE 2.2:_ Make sure to do that only once! I recommend doing this before your application starts using the framework. (If you are using this for a cheat, call that on your DLL/SO entry point.)

_NOTE 2.3:_ I'll provide more examples on this page later.

***

### What's next?
Next you will learn how to create your first [window](https://github.com/iFloody/fgui/wiki/Window).
