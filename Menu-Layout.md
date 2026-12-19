# Menu Layout

A menu starts with a `CContainer` that has no parent. That container is the window. A `CContainer` spawned inside it is a group box.

Leave `Position()` off and FGUI places the widget. `Position()` keeps a manual spot and opts that widget out of auto placement.

* Children stack down the group by default.
* Group boxes tile across the window and wrap onto the next row.
* `Flow(HORIZONTAL)` uses that same wrap on any widget.
* A button with no `Size()` grows to the width of its row.
* `ScrollBar(true)` on a group enables the group scroll bars.
* `Medium(tabPanel, page)` shows a widget on one tab page.

```cpp
ui.Widget(window).Title("Menu").Font("Tahoma", 12).Size(420, 280).Position(40, 40).Key(0x2D).State(true);
ui.Widget(general).Title("General").Font("Tahoma", 12, true).SpawnIn(window, false);
ui.Widget(enabled).Title("Enabled").Font("Tahoma", 12).State(true).SpawnIn(general, false);
ui.Widget(apply).Title("Apply").Font("Tahoma", 12, true).SpawnIn(general, false);
```

`SpawnIn(container, false)` is the usual call. The second argument only stretches widgets that were placed by hand.

`Animation()` is optional. A widget already fades, scrolls, or slides from its constructor. See [Animation](https://github.com/otvv/fgui/wiki/Animation).

***

### What's next?
See [Builder Pattern](https://github.com/otvv/fgui/wiki/Builder-Pattern).
