# Animation

<h4>Introduction:</h4>

`FGUI::ANIM` is a `FGUI::CAnimation` instance. It stores shared timing for fades, scroll easing, and slides. Each widget still chooses its own motion flags through `CWidgets::SetAnimationType` or the builder `Animation()` call.

<h4>Functions:</h4>

* `SetSpeed`, `GetSpeed`, `SetEase`, `GetEase`

`CWidgets::SetAnimationSpeed` and `CWidgets::SetAnimationEase` forward to this object.

```cpp
FGUI::ANIM.SetSpeed(180);
FGUI::ANIM.SetEase(true);
```

`ANIMATION` flags are `FADE`, `SCROLL`, `SLIDE`, and `NONE`. Combine them with `|`.

See the **CAnimation** section in the sidebar for each function.

***

### What's next?
See [Renderer](https://github.com/otvv/fgui/wiki/Renderer).
