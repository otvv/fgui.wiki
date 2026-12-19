# DLL Example

`examples/dll_d3d12.cpp` is a D3D12 DLL sample. `DllMain` only starts a worker thread. FGUI setup and the Present hook belong on that thread.

The sample expects the host to fill:

* `g_device` and `g_queue` from the game
* `g_originalPresent` before installing `HookedPresent`

<h4>Attach</h4>

On the first Present, read the swap-chain description, take `OutputWindow`, then:

```cpp
FGUI::Inject::Internal::Initialize(gameWindow);

FGUI::Inject::Internal::D3D12SwapchainInfo info = {};
info.device = device;
info.queue = queue;
info.swapchain = swap;
info.width = desc.BufferDesc.Width;
info.height = desc.BufferDesc.Height;
FGUI::Inject::Internal::OnSwapchain(info);
```

If the game recreates or resizes the swap chain, call that attach path again. `OnSwapchain` shuts the previous attach down first.

<h4>Frame</h4>

```cpp
FGUI::Inject::Internal::Frame(backBuffer, [] {
  if (menu && menu->GetState())
    menu->Render();
});
return originalPresent(swap, sync, flags);
```

`Insert` toggles the window because the sample sets `Key(VK_INSERT)` on the container.

<h4>Wheel and unload</h4>

Subclass the game window and forward `WM_MOUSEWHEEL` to `Inject::Internal::OnMouseWheel`. On `DLL_PROCESS_DETACH`, restore the original `WndProc` and call `Inject::Internal::Shutdown()`.

<h4>Build</h4>

```text
cmake -S . -B build -DFGUI_BUILD_DLL_EXAMPLE=ON
cmake --build build --config Release
```

Link a real mod the same way: include the repository root, define `FGUI_IMPLEMENTATION` in one file, link `fgui`, and compile with `FGUI_RENDERER_D3D12=1`.

The overlay demo in `examples/demo.cpp` is the External path. Use that when the DLL should not touch the game device.

***

### What's next?
See [Injection](https://github.com/otvv/fgui/wiki/Injection) and [Platform Files](https://github.com/otvv/fgui/wiki/Platform-Files).
