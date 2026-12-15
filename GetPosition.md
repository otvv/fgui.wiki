## CWidgets::GetPosition

<h4>What it does:</h4>

Returns the widget position relative to its parent container.

<h4>What it returns:</h4>

`FGUI::POINT` with `m_iX` and `m_iY`.

<h4>Used on:</h4>

Every widget. Defined on `CWidgets` and inherited by all controls.

<h4>Builder:</h4>

No builder alias. Set with `Position()`.

<h4>Example:</h4>

```cpp
auto pt = widget->GetPosition();
```

***

### What's next?
Next you will learn about the [GetAbsolutePosition](https://github.com/otvv/fgui/wiki/GetAbsolutePosition) function.
