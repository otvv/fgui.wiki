## CRenderer::Initialize

<h4>What it does:</h4>

Creates a device and swap chain for a native window. Hosts usually call this through `Inject::External::Initialize`. Internal composite uses `AttachD3D12` or `AttachVulkan` instead.

<h4>Parameters:</h4>

* D3D12: `void *window`
* Vulkan: `void *window, int width, int height`

<h4>What it returns:</h4>

`bool` success.

<h4>Used on:</h4>

* [Renderer](https://github.com/otvv/fgui/wiki/Renderer) (`FGUI::RENDER`)
* [Injection](https://github.com/otvv/fgui/wiki/Injection)

***

### What's next?
Next you will learn about the [CRenderer Shutdown](https://github.com/otvv/fgui/wiki/CRenderer-Shutdown) function.
