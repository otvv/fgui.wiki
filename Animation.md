# Animation

<h4>Introduction:</h4>

`FGUI::ANIM` is a `FGUI::CAnimation` instance. It stores shared timing for fades, scroll easing, and slides. Each widget still chooses its own motion flags through `CWidgets::SetAnimationType`.

<h4>Functions:</h4>

* `SetSpeed`, `GetSpeed`, `SetEase`, `GetEase`

`CWidgets::SetAnimationSpeed` and `CWidgets::SetAnimationEase` forward to this object. The builder `Animation()` call does the same before it sets the widget type.

```cpp
FGUI::ANIM.SetSpeed(180);
FGUI::ANIM.SetEase(true);
```

See the **Animation** section in the sidebar for each function.

***

### What's next?
See [Renderer](https://github.com/otvv/fgui/wiki/Renderer).
