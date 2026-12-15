# First Steps

<h4>To start using FGUI:</h4>

1. Clone the repository: `https://github.com/otvv/fgui.git` (branch `fgui-reborn`).
2. Open a terminal in the repository folder and build with CMake (C++17, Windows SDK, D3D12):

```text
cmake -S . -B build
cmake --build build --config Release
```

This builds two targets. `fgui` is the static library. `fgui_demo` is the preview window from the README screenshot. The preview executable is `build/fgui_demo.exe`. (Visual Studio puts it in `build/Release/fgui_demo.exe`.) You need a Windows compiler and the Windows SDK, since the renderer is Direct3D 12 and the input is Win32.

3. Add the `FGUI` folder to your project.
4. Define `FGUI_IMPLEMENTATION` in one source file and link the `fgui` target.
5. Create a window container and render each frame:

```cpp
#define FGUI_IMPLEMENTATION
#include "FGUI/FGUI.hpp"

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

<h4>Building a menu:</h4>

A menu is a window container, a few group boxes, and the widgets inside them. Leave `Position()` off and FGUI places the widget. Children stack down the group. Group boxes tile across the window and wrap onto the next row. A button with no `Size()` grows to the width of its row. `Animation()` is optional. A widget already fades, scrolls, or slides from its constructor.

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

<h4>Color scheme:</h4>

The color scheme lives in `FGUI/config.hpp`. Edit the defaults there, or assign `FGUI::CONFIG` at runtime. You do not need a custom `theme.hpp`.

```cpp
FGUI::CONFIG.m_clrAccent = {106, 160, 246};
FGUI::CONFIG.m_clrWindow = {35, 35, 35};
FGUI::CONFIG.m_clrGroup = {42, 42, 42};
FGUI::CONFIG.m_clrField = {28, 28, 28};
FGUI::CONFIG.m_clrButton = {52, 52, 52};
FGUI::CONFIG.m_clrBorder = {70, 70, 70};
FGUI::CONFIG.m_clrText = {230, 230, 230};
FGUI::CONFIG.m_clrBackground = {25, 25, 25};
```

Accent is the highlight (checkboxes, sliders, scroll thumbs, selections). Window and group are the panel fills; they are drawn over the backdrop blur, so a lower alpha on those colors lets more of the blur through. Field, button, border, and text cover the controls. Background is the clear color behind the menu. More detail is on the [Color Scheme](https://github.com/otvv/fgui/wiki/Color-Scheme) page.

<h4>External overlay:</h4>

Hijack the game window. FGUI creates an overlay, keeps it aligned with the target, and samples that window for the backdrop blur. Exclusive fullscreen will not capture. See [Overlay](https://github.com/otvv/fgui/wiki/Overlay).

```cpp
#define FGUI_IMPLEMENTATION
#include "FGUI/FGUI.hpp"

FGUI::OVERLAY.Hijack("Game Title");
// FGUI::OVERLAY.HijackProcess("game.exe");
// FGUI::OVERLAY.Hijack(gameWindow);

while (FGUI::RENDER.PumpMessages() && FGUI::OVERLAY.Follow())
{
  FGUI::RENDER.BeginFrame(FGUI::CONFIG.m_clrBackground);
  menu->Render();
  FGUI::RENDER.EndFrame();
}

FGUI::OVERLAY.Release();
```

<h4>Internal hook:</h4>

Hook `IDXGISwapChain::Present` and the game's window procedure. Present is the render call. The window procedure is the input call. Mouse buttons and keys still come from `GetAsyncKeyState` inside `PullInput`. The wheel does not, so the hooked procedure forwards it. FGUI presents its own swap chain inside `EndFrame`. Do not pass the game window to `Initialize`. That window is already presenting. Call the original `Present` and the original window procedure after FGUI has handled the message.

```cpp
#define FGUI_IMPLEMENTATION
#include "FGUI/FGUI.hpp"

LRESULT CALLBACK HookedWndProc(HWND window, UINT message, WPARAM wparam, LPARAM lparam)
{
  if (message == WM_MOUSEWHEEL)
    FGUI::INPUT.AddWheel(GET_WHEEL_DELTA_WPARAM(wparam));

  return CallWindowProcW(originalWndProc, window, message, wparam, lparam);
}

HRESULT STDMETHODCALLTYPE HookedPresent(IDXGISwapChain *swap, UINT sync, UINT flags)
{
  if (!ready)
  {
    FGUI::RENDER.Initialize(960, 640, L"FGUI");
    ready = true;
  }

  FGUI::RENDER.BeginFrame(FGUI::CONFIG.m_clrBackground);
  menu->Render();
  FGUI::RENDER.EndFrame();
  return originalPresent(swap, sync, flags);
}
```

<h4>Backdrop blur:</h4>

`BeginFrame` screenshots the frame behind FGUI several times a second, keeps it in memory, and draws it under the widgets. The window and group boxes blur that image. You do not pass a picture. Use a borderless game. Exclusive fullscreen does not capture, so the blur stays empty there.

The moving square in `examples/d3d12_demo.cpp` is only there so the preview has something behind the menu. It is not part of the library. On a game, the captured frame is the game.

***

### What's next?
Read the [Builder Pattern](https://github.com/otvv/fgui/wiki/Builder-Pattern) page, then walk through the widgets in the sidebar.
