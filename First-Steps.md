# First Steps

<h4>To start using FGUI:</h4>

1. Clone with submodules and build. See [Building](https://github.com/otvv/fgui/wiki/Building).
2. Add the repository root to your include path and link the `fgui` target.
3. Define `FGUI_IMPLEMENTATION` in one source file.
4. Create a window container and render it from the host frame.

The demo uses `Inject::External`. A game DLL usually uses `Inject::Internal`. Both paths are on the [Injection](https://github.com/otvv/fgui/wiki/Injection) page.

```cpp
#define FGUI_IMPLEMENTATION
#include "FGUI/FGUI.hpp"
#include "FGUI/inject/inject.hpp"

auto window = std::make_shared<FGUI::CContainer>();
FGUI::CBuilder ui;
ui.Widget(window).Title("Menu").Font("Tahoma", 12).Size(420, 280).Position(40, 40).Key(0x2D).State(true);

if (!FGUI::Inject::External::Initialize(gameWindow))
  return;

FGUI::Inject::External::Frame([&] {
  if (window->GetState())
    window->Render();
});
```

`CContainer::Render()` polls input and draws the menu when the window is open. `Key(0x2D)` toggles it with Insert.

<h4>Building a menu:</h4>

A menu is a window container, a few group boxes, and the widgets inside them. Leave `Position()` off and FGUI places the widget. See [Menu Layout](https://github.com/otvv/fgui/wiki/Menu-Layout).

```cpp
auto window = std::make_shared<FGUI::CContainer>();
auto general = std::make_shared<FGUI::CContainer>();
auto enabled = std::make_shared<FGUI::CCheckBox>();
auto amount = std::make_shared<FGUI::CSlider>();
auto apply = std::make_shared<FGUI::CButton>();

FGUI::CBuilder ui;
ui.Widget(window).Title("Menu").Font("Tahoma", 12).Size(420, 280).Position(40, 40).Key(0x2D).State(true);
ui.Widget(general).Title("General").Font("Tahoma", 12, true).SpawnIn(window, false);
ui.Widget(enabled).Title("Enabled").Font("Tahoma", 12).State(true).SpawnIn(general, false);
ui.Widget(amount).Title("Amount").Font("Tahoma", 12).Range(0.f, 100.f).Value(35.f).SpawnIn(general, false);
ui.Widget(apply).Title("Apply").Font("Tahoma", 12, true).SpawnIn(general, false);
```

See the [Builder Pattern](https://github.com/otvv/fgui/wiki/Builder-Pattern) page for the rest of the builder calls.

***

### What's next?
Read [Building](https://github.com/otvv/fgui/wiki/Building), then [Injection](https://github.com/otvv/fgui/wiki/Injection).
