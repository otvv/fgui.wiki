# First Steps

<h4>To start using FGUI:</h4>

1. Clone the repository: `https://github.com/otvv/fgui.git` (branch `fgui-reborn`).
2. Build with CMake (C++17, Windows SDK, D3D12):

```text
cmake -S . -B build
cmake --build build --config Release
```

3. Add the `FGUI` folder to your project.
4. Define `FGUI_IMPLEMENTATION` once, then include the header:

```cpp
#define FGUI_IMPLEMENTATION
#include <FGUI/FGUI.hpp>
```

5. Create a window container and render each frame:

```cpp
auto window = std::make_shared<FGUI::CContainer>();
FGUI::CBuilder ui;
ui.Widget(window).Title("Menu").Size(640, 480).Key(0x2D).State(true);

if (!FGUI::RENDER.Initialize(960, 640, L"FGUI"))
  return 1;

while (FGUI::RENDER.PumpMessages())
{
  FGUI::RENDER.BeginFrame(FGUI::CONFIG.m_clrBackground);
  window->Render();
  FGUI::RENDER.EndFrame();
}

FGUI::RENDER.Shutdown();
```

Run `build/fgui_demo.exe` (or `build/Release/fgui_demo.exe`) to preview the stock menu.

***

### What's next?
Read the [Builder Pattern](https://github.com/otvv/fgui/wiki/Builder-Pattern) page, then walk through the widgets in the sidebar.
