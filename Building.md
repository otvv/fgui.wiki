# Building

FGUI is a C++17 CMake project. The current tree builds on Windows.

<h4>Requirements</h4>

* CMake 3.16 or newer
* A C++17 compiler and the Windows SDK
* Git submodules `dependencies/freetype` (FreeType VER-2-15-0) and `dependencies/json` (nlohmann/json v3.12.0)
* For Vulkan: the Vulkan SDK, with `VULKAN_SDK` set so CMake can find `glslc` or `glslangValidator`

<h4>Configure and build</h4>

```text
git clone --recurse-submodules https://github.com/otvv/fgui.git
cd fgui
git submodule update --init dependencies/freetype dependencies/json
cmake -S . -B build
cmake --build build --config Release
```

This builds `fgui` and, by default, `fgui_demo`. Visual Studio puts the demo in `build/Release/fgui_demo.exe`. Ninja puts it in `build/fgui_demo.exe`.

<h4>CMake options</h4>

| Option | Default | Meaning |
|--------|---------|---------|
| `FGUI_RENDERER` | `D3D12` | `D3D12` or `VULKAN`. Pick one. |
| `FGUI_BUILD_DEMO` | `ON` | Build the overlay demo |
| `FGUI_BUILD_DLL_EXAMPLE` | `OFF` | Build `examples/dll_d3d12.cpp` as a DLL |
| `FGUI_USE_BUNDLED_FREETYPE` | `ON` | Build FreeType from the submodule |

```text
cmake -S . -B build -DFGUI_RENDERER=VULKAN
cmake -S . -B build -DFGUI_BUILD_DEMO=OFF
cmake -S . -B build -DFGUI_BUILD_DLL_EXAMPLE=ON
```

CMake adds the repository root and `dependencies/json/single_include` to the public include path. Link `fgui`. Define `FGUI_IMPLEMENTATION` in one source file of the host project.

`FGUI_RENDERER_D3D12` or `FGUI_RENDERER_VULKAN` is a public compile definition on `fgui`. The host should use the same renderer as the library.

***

### What's next?
See [First Steps](https://github.com/otvv/fgui/wiki/First-Steps).
