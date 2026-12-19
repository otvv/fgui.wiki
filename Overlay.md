# Overlay

The old `FGUI::OVERLAY` hijacker is gone. External overlay now lives in `FGUI::Inject::External`.

```cpp
FGUI::Inject::External::Initialize(gameWindow);
FGUI::Inject::External::Frame([&] {
  if (menu->GetState())
    menu->Render();
});
FGUI::Inject::External::Shutdown();
```

See [Injection](https://github.com/otvv/fgui/wiki/Injection).
