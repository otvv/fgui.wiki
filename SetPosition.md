## CWidgets::SetPosition

<h4>What it does:</h4>

Stores the widget position in pixels inside its parent. Manual positions skip auto placement.

<h4>Parameters:</h4>

Two `unsigned int` values: `x` and `y`.

<h4>Used on:</h4>

Every widget. Defined on `CWidgets` and inherited by all controls.

<h4>Builder:</h4>

`Position(x, y)` on the builder.

<h4>Example:</h4>

```cpp
widget->SetPosition(10, 20);
```

***

### What's next?
Next you will learn about the [IsManualPosition](https://github.com/otvv/fgui/wiki/IsManualPosition) function.
