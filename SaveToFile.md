## CContainer::SaveToFile

<h4>What it does:</h4>

Writes savable widget state to a JSON file. Nested groups flatten into the same object. See [Configs](https://github.com/otvv/fgui/wiki/Configs).

<h4>Parameters:</h4>

`std::string file` path.

<h4>Used on:</h4>

* [Container](https://github.com/otvv/fgui/wiki/Container)

<h4>Example:</h4>

```cpp
window->SaveToFile("menu.json");
```

***

### What's next?
Next you will learn about the [LoadFromFile](https://github.com/otvv/fgui/wiki/LoadFromFile) function.
