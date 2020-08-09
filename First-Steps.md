# Introduction

<h4>To start using FGUI:</h4>

1. Clone or download the repository: `https://github.com/otvv/fgui.git`
2. Open the cloned folder: `cd fgui` (Or extract it if you decided to download the repository.)
3. Go to the folder called `FGUI`, move/copy it into your project.
4. Include the main header file on your project.
```cpp
#define FGUI_IMPLEMENTATION // make sure this is defined before
                            // you include the header file
#include <FGUI/FGUI.hpp>
```

<h4>Renderer helpers:</h4>

If you plan on using DirectX or OpenGL as your render back-end, make sure to use `#define FGUI_USE_D3D9`, `#define FGUI_USE_D3D10` or `#define FGUI_USE_OPENGL` pre-processor options inside the aliases file. (`FGUI/internal/aliases.hpp`) 

```cpp
// library includes
#define FGUI_USE_D3D9 // tell FGUI that we are using DirectX 9
#include "definitions.hpp"
#include "helpers.hpp"
```

***

### What's next?
Next we will learn how to set up [aliases/templates](https://github.com/otvv/fgui/wiki/Aliases).
