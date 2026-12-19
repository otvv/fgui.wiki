# Injection

`FGUI/inject/inject.hpp` is the host entry point. Pick one renderer at configure time, then pick one inject path.

| Path | API | Host hook | Behavior |
|------|-----|-----------|----------|
| External | `Inject::External` | Optional `WndProc` for the wheel | Topmost overlay window with its own swap chain |
| Internal D3D12 | `Inject::Internal` | `IDXGISwapChain::Present` | Composite the UI into the game back buffer |
| Internal Vulkan | `Inject::Internal` | `vkQueuePresentKHR` | Same composite model |

Include:

```cpp
#define FGUI_IMPLEMENTATION
#include "FGUI/FGUI.hpp"
#include "FGUI/inject/inject.hpp"
```

<h4>External overlay</h4>

FGUI creates a topmost window over `gameWindow` and draws with its own device. Pass the game `HWND`. The desktop demo passes `GetDesktopWindow()`.

```cpp
if (!ready)
{
  ready = FGUI::Inject::External::Initialize(gameWindow);
  InitMenu();
}

FGUI::Inject::External::Frame([&] {
  if (menu->GetState())
    menu->Render();
});
```

`OverlayWindow()` returns the overlay `HWND`. `Shutdown()` destroys it.

<h4>Internal D3D12</h4>

The host already owns the device, queue, and swap chain. Call `Initialize` with the game window, then `OnSwapchain` when the swap chain is created or resized. Each frame, before the game presents, call `Frame` with the current back-buffer index.

```cpp
if (!ready)
{
  ready = FGUI::Inject::Internal::Initialize(gameWindow);
  FGUI::Inject::Internal::D3D12SwapchainInfo info = { device, queue, swap, width, height };
  ready = FGUI::Inject::Internal::OnSwapchain(info) && ready;
  InitMenu();
}

UINT backBuffer = 0;
IDXGISwapChain3 *swap3 = nullptr;
if (SUCCEEDED(swap->QueryInterface(IID_PPV_ARGS(&swap3))))
{
  backBuffer = swap3->GetCurrentBackBufferIndex();
  swap3->Release();
}

FGUI::Inject::Internal::Frame(backBuffer, [&] {
  if (menu->GetState())
    menu->Render();
});
```

<h4>Internal Vulkan</h4>

Fill `Inject::Internal::SwapchainInfo` with the instance, device, queue, swap chain, images, views, format, and size. Then call `OnSwapchain` and `Frame(imageIndex, drawUi)`.

```cpp
ready = FGUI::Inject::Internal::Initialize(gameWindow);
ready = FGUI::Inject::Internal::OnSwapchain(swapInfo) && ready;

FGUI::Inject::Internal::Frame(imageIndex, [&] {
  if (menu->GetState())
    menu->Render();
});
```

<h4>Mouse wheel</h4>

Keys and mouse buttons come from the platform poller. The wheel does not. Forward `WM_MOUSEWHEEL` to the matching path:

```cpp
FGUI::Inject::External::OnMouseWheel(wparam);
FGUI::Inject::Internal::OnMouseWheel(wparam);
```

A host can also feed input itself. See [Input System](https://github.com/otvv/fgui/wiki/Win32-Input).

<h4>Shutdown</h4>

Call `Inject::External::Shutdown()` or `Inject::Internal::Shutdown()` before the DLL unloads. Restore the original window procedure if you subclassed it.

A full injected D3D12 sketch is on [DLL Example](https://github.com/otvv/fgui/wiki/DLL-Example) and in `examples/dll_d3d12.cpp`.

***

### What's next?
See [DLL Example](https://github.com/otvv/fgui/wiki/DLL-Example).
