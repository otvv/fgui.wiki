# Notification System

<h4>What does it do?</h4>

It draws an animated notification on the top right corner. So you can spawn a notification when you enable something or when you click on a button, etc. The use is endless. 

<h4>Animations</h4>

Currently the framework have 2 animation types: `FADE` and `LINEAR`.

Where the `FADE` animation will fade-in/out the notification, and the `LINEAR` animation will slide the notification to the left and then it will slide back to the right.

<h4>Spawning an animation:</h4>

You will need to register/initialize the notification system first, just like you do with [cursors](https://github.com/iFloody/fgui/wiki/Cursors#enabling-input).

To do that is quite simple: you will need to call this function: `fgui::handler::register_notification(fgui::element_font notification_font);`

<h6>Example:</h6>

```cpp 

fgui::element_font element_font = { "Tahoma", 12, 0x010 /* ANTIALIAS */, true };

fgui::handler::register_notification(title_font);
```
You can use the macro that comes with the framework as well:

```cpp
REGISTER_NOTIFICATIONS(title_font);
```
And now for actually drawing a notification you call this function: `fgui::handler::call_notification(std::string_view notification_text, fgui::animation_type animation_type);`

<h6>Example:</h6>

```cpp
fgui::handler::call_notification("This is a notification.", fgui::animation_type::FADE);
```