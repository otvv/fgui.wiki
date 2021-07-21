## CWidgets::GetWindowContainer

<h4>What it does:</h4>

This function is pretty similar to `CWidgets::GetParentWidget`, where it could return either a Window Container or a GroupBox Container. In this case it will always return an instance of the first Container (Your window).

<h4>Usage:</h4>

This function is currently being used in the [GetAbsolutePosition](https://github.com/otvv/fgui/wiki/GetAbsolutePosition) function.
It will check if the parent widget (See: [GetParentWidget](https://github.com/otvv/fgui/wiki/GetParentWidget)) is the container window.
If so, it will set the initial widget position accordingly. 

***

### What's next?
Next you will learn about the [GetPixelation](https://github.com/otvv/fgui/wiki/GetPixelation) function.