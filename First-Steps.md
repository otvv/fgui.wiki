# Introduction

<h4>To start using FGUI:</h4>

1. Clone or download the repository: `https://github.com/otvv/fgui.git`
2. Open the cloned folder: `cd fgui` (Or extract it if you decided to download the repository directly.)
3. move/copy the folder _'FGUI'_ into your project.
4. Include the main header file on your project.
```cpp
#define FGUI_IMPLEMENTATION // make sure this is defined before
                            // you include the header file
#include <FGUI/FGUI.hpp>
```

<h4>Renderer helpers:</h4>

If you plan to use DirectX or OpenGL to render FGUI, make sure to use `#define FGUI_USE_D3D9/10` or `#define FGUI_USE_OPENGL` pre-processor options inside the aliases file. (`FGUI/internal/aliases.hpp`)

This is how it should look like:
```cpp
// library includes
#define FGUI_USE_D3D9 // tell FGUI that you are going to be using DirectX 9
#include "definitions.hpp"
#include "helpers.hpp"
```

***

### What's next?
Next we will learn how to set up [aliases/templates](https://github.com/otvv/fgui/wiki/Aliases).
