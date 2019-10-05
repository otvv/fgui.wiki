# Config System

<h4>Introduction:</h4>

You might be wondering how saveving/loading of configs works, since you don't have to use any external variables on elements.

Well, it's actually pretty simple. The framework handles everything for you, all you gotta do is call 2 functions: 
`window->save_config(std::string_view file_name);` and `window->load(std::string_view file_name);`.
<h6>Yeah, the second function is just called "load".</h6>

Where `window` is the pointer of your main [container](https://github.com/iFloody/fgui/wiki/Window). (AKA. window.)
But, you don't specifically need to use the main container. 

But what if you only want the elements of a specific container to be saved? You can just use the pointer of that container instead.

<h4>Elements:</h4>

Most elements can be saved into a config. (Look up the _"SAVABLE"_ flag on `FGUI/dependencies/definitions.hh` or on the element class constructor.
So they need a _identifier_ (The indentifier is the text that will distinguish an element from another on the config file.)

Let's say that we have a [Checkbox](https://github.com/iFloody/fgui/wiki/Checkbox), when adding it on the menu we will face this function: `set_identificator(std::string_view identificator);` (Although the checkbox doesn't need this function to work, but if you want to save it in a config file you will need to set a identifier first.)

<h4>Example:</h4>

```cpp
example_checkbox->set_identificator("my_checkbox");
```
or
```cpp
ADD_CHECKBOX(example_checkbox, 15, 15, "My Checkbox", "my_checkbox" /* this is the identifier */, ...); 
```

Every element that can be saved, have the _"SAVABLE"_ flag attached to it.

_NOTE:_ Make sure to not use the same identificator on other element.

<h4>Saving and loading a config file:</h4>

As I mentioned before, you will need 2 functions: `window->save(std::string_view file_name);` and `window->load_config(std::string_view file_name);`

So, one thing that you can do is to make a external function to save or load your config file. 

<h6>Example:</h6>

```cpp
void save_config() 
{
    window->save_config("config.json"); // "config.json" being the file name.
    // or
    window->save_config("C://FGUI//config.json");
}
```
or 
```cpp
void load_config()
{
    window->load("config.json"); // "config.json" being the file name.
    // or
    window->load("C://FGUI//config.json");
}
```
If you haven't specified a path for the config file, the framework will save the config file on the program's root path.


<h5>Calling these functions:</h5>

If you want to call these functions using the framework, you can crate a [Button](), a [Checkbox](https://github.com/iFloody/fgui/wiki/Checkbox), or a [Combobox](). Just use your imagination.

<h6>Example:</h6>

```cpp
ADD_BUTTON(example_button, 15, 15, "Save Config", 250, 25, title_font, window, -1);
ADD_FUNCTION(example_button, save_config);
```
_NOTE:_ See the [macros](https://github.com/iFloody/fgui/wiki/Macros) wiki page, for more information.