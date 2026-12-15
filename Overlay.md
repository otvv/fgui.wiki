# Overlay

<h4>Introduction:</h4>

`FGUI::OVERLAY` builds a topmost popup over another window. Use it when you cannot hook the game's Present.

<h4>Functions:</h4>

* `Hijack(HWND)`, `Hijack(std::string title)`, `HijackProcess(pid)`, `HijackProcess("game.exe")`
* `Follow()` each frame
* `Release()`, `GetTarget()`, `GetWindow()`

Pair with `RENDER.SetBackdrop(target)` so blur matches the hijacked window.

```cpp
FGUI::OVERLAY.Hijack("Game Title");
while (FGUI::RENDER.PumpMessages() && FGUI::OVERLAY.Follow())
{
  FGUI::RENDER.BeginFrame(FGUI::CONFIG.m_clrBackground);
  window->Render();
  FGUI::RENDER.EndFrame();
}
FGUI::OVERLAY.Release();
```

***

### What's next?
Return to [Home](https://github.com/otvv/fgui/wiki/Home).
