## CBuilder::Animation

<h4>What it does:</h4>

Sets animation type, duration, and easing for the queued widget.

<h4>Parameters:</h4>

See `CWidgets::SetAnimationType`.

<h4>Used on:</h4>

* [Builder-Pattern](https://github.com/otvv/fgui/wiki/Builder-Pattern)

<h4>Builder:</h4>

Calls `SetAnimationSpeed`, `SetAnimationEase`, and `SetAnimationType`.

<h4>Example:</h4>

```cpp
ui.Widget(group).Animation(FGUI::ANIMATION::SLIDE).SpawnIn(window, false);
```

***

### What's next?
See the [Home](https://github.com/otvv/fgui/wiki/Home) page or the sidebar for more topics.
