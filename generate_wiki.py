#!/usr/bin/env python3
"""Regenerate FGUI GitHub wiki from the current public API."""

from __future__ import annotations

import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent
W = "https://github.com/otvv/fgui/wiki"


def wiki_label(slug: str) -> str:
    return slug.replace("-", " ")


def L(name: str) -> str:
    return f"[{wiki_label(name)}]({W}/{name})"


WIDGET_TO_CLASS = {
    "Button": "CButton",
    "CheckBox": "CCheckBox",
    "ColorPicker": "CColorPicker",
    "ComboBox": "CComboBox",
    "Container": "CContainer",
    "ItemSelector": "CItemSelector",
    "KeyBinder": "CKeyBinder",
    "Label": "CLabel",
    "ListBox": "CListBox",
    "MultiBox": "CMultiBox",
    "Slider": "CSlider",
    "TabPanel": "CTabPanel",
    "TextBox": "CTextBox",
    "Builder-Pattern": "CBuilder",
}

CBUILDER_ONLY_SLUGS = {"SpawnIn", "HREF", "Entries", "Tabs", "CBuilder-Animation"}

GLOBAL_FUNCTION_SLUGS = {"OpenBrowser"}


def function_slug_name(slug: str) -> str:
    if slug.startswith("CBuilder-"):
        return slug[len("CBuilder-") :]
    return slug


def is_shared_function(slug: str) -> bool:
    name = function_slug_name(slug)
    owners = USED_ON.get(slug) or USED_ON.get(name)
    return owners is not None and len(owners) > 1


def sidebar_display(slug: str) -> str:
    if slug.startswith("CRenderer-"):
        return f"CRenderer::{slug[len('CRenderer-'):]}"
    if slug.startswith("CInput-"):
        return f"CInput::{slug[len('CInput-'):]}"
    if slug.startswith("COverlay-"):
        return f"COverlay::{slug[len('COverlay-'):]}"
    if slug.startswith("CAnimation-"):
        return f"CAnimation::{slug[len('CAnimation-'):]}"
    if slug.startswith("CBuilder-"):
        return f"CBuilder::{slug[len('CBuilder-'):]}"

    name = function_slug_name(slug)
    if is_shared_function(slug):
        return name
    if slug in GLOBAL_FUNCTION_SLUGS:
        return name
    if slug in CWIDGETS_BASE:
        return f"CWidgets::{name}"
    if slug in CBUILDER_ONLY_SLUGS:
        return f"CBuilder::{name}"

    owners = USED_ON.get(slug) or USED_ON.get(name)
    if owners and len(owners) == 1:
        owner = owners[0]
        cls = WIDGET_TO_CLASS.get(owner)
        if cls:
            return f"{cls}::{name}"

    return name


SETUP_SLUGS = ["First-Steps", "Builder-Pattern", "Definitions", "Color-Scheme"]

WIDGET_SLUGS = [
    "Button",
    "CheckBox",
    "ColorPicker",
    "ComboBox",
    "Container",
    "ItemSelector",
    "KeyBinder",
    "Label",
    "ListBox",
    "MultiBox",
    "Slider",
    "TabPanel",
    "TextBox",
]

# CBuilder pages that mirror widget setters; sidebar lists the setter page instead.
CBUILDER_DUPLICATE_SLUGS = {
    "CBuilder-Title",
    "CBuilder-Position",
    "CBuilder-Size",
    "CBuilder-Font",
    "CBuilder-Tooltip",
    "CBuilder-Flag",
    "CBuilder-Flow",
    "CBuilder-ScrollBar",
    "CBuilder-Medium",
    "CBuilder-Color",
    "CBuilder-Key",
    "CBuilder-Text",
    "CBuilder-Index",
    "CBuilder-Value",
    "CBuilder-Prefix",
    "CBuilder-State",
    "CBuilder-Style",
    "CBuilder-Callback",
    "CBuilder-Range",
    "CBuilder-Length",
    "CBuilder-Tab",
    "CBuilder-Entry",
    "CBuilder-Pixelation",
}

OVERVIEW_SLUGS = {
    "Home",
    "Renderer",
    "Win32-Input",
    "Overlay",
    "Animation",
    "Color-Scheme",
    "Definitions",
    "First-Steps",
    "Builder-Pattern",
}

# Wiki page links for classes and widgets (shared functions).
USED_ON: dict[str, list[str]] = {
    "SetState": ["Container", "CheckBox", "ComboBox", "MultiBox"],
    "GetState": ["Container", "CheckBox", "ComboBox", "MultiBox"],
    "SetKey": ["Container", "KeyBinder"],
    "GetKey": ["Container", "KeyBinder"],
    "AddCallback": ["Button", "CheckBox", "ComboBox", "ListBox", "Label", "Container"],
    "AddEntry": ["ComboBox", "MultiBox", "ListBox", "ItemSelector"],
    "AddTab": ["TabPanel"],
    "SetIndex": ["ComboBox", "ListBox", "TabPanel", "ItemSelector"],
    "GetIndex": ["ComboBox", "ListBox", "TabPanel", "ItemSelector"],
    "SetValue": ["Slider", "ComboBox", "ItemSelector", "MultiBox"],
    "GetValue": ["Slider", "ListBox", "ComboBox", "MultiBox", "ItemSelector"],
    "SetColor": ["Label", "ColorPicker"],
    "GetColor": ["Label", "ColorPicker"],
    "SetPixelation": ["ColorPicker"],
    "GetPixelation": ["ColorPicker"],
    "SetText": ["TextBox"],
    "GetText": ["TextBox"],
    "SetLength": ["TextBox"],
    "SetStyle": ["Label", "TextBox", "TabPanel", "KeyBinder"],
    "GetStyle": ["Label", "TabPanel"],
    "SetRange": ["Slider"],
    "SetPrefix": ["Slider"],
    "AddLinkCallback": ["Label"],
    "HasAction": ["Label"],
    "IsEditing": ["TextBox"],
    "Select": ["TabPanel"],
    "TabBounds": ["TabPanel"],
    "OpenBrowser": ["Label"],
    "Render": ["Container"],
    "SaveToFile": ["Container"],
    "LoadFromFile": ["Container"],
    "AddWidget": ["Container"],
    "Arrange": ["Container"],
    "SelectTab": ["Container"],
    "SetScrollBarState": ["Container"],
    "GetScrollBarState": ["Container"],
    "GetScrollOffset": ["Container"],
    "GetScrollOffsetX": ["Container"],
    "SetFocusedWidget": ["Container"],
    "GetFocusedWidget": ["Container"],
    "SetChildFlow": ["Container"],
    "SetCursor": ["Container"],
    "GetCursor": ["Container"],
    "CBuilder-Widget": ["Builder-Pattern"],
    "SpawnIn": ["Builder-Pattern"],
    "CBuilder-Animation": ["Builder-Pattern"],
    "HREF": ["Label"],
    "Entries": ["ComboBox", "MultiBox", "ListBox", "TabPanel", "ItemSelector"],
    "Tabs": ["TabPanel"],
}

CWIDGETS_BASE = {
    "SetPosition",
    "IsManualPosition",
    "SetFlow",
    "GetFlow",
    "HasFlow",
    "GetPosition",
    "GetAbsolutePosition",
    "SetSize",
    "GetSize",
    "HasSize",
    "PreferredSize",
    "SetAnimationType",
    "SetAnimationSpeed",
    "SetAnimationEase",
    "UsesAnimation",
    "SetAnimationSupport",
    "SetTitle",
    "GetTitle",
    "SetTooltip",
    "GetTooltip",
    "SetFlags",
    "GetFlags",
    "IsUnlocked",
    "SetMedium",
    "GetMedium",
    "GetType",
    "SetFont",
    "GetFont",
    "GetWindowContainer",
    "SetParentWidget",
    "GetParentWidget",
    "GetParentContainer",
    "InteractiveArea",
    "Place",
    "Resize",
    "Geometry",
    "Update",
    "Input",
    "Save",
    "Load",
    "Tooltip",
}

CUSTOM_WIDGET_API = {
    "SetAnimationSupport",
    "Geometry",
    "Update",
    "Input",
    "Save",
    "Load",
    "Tooltip",
}


def L_slug(slug: str) -> str:
    return f"[{sidebar_display(slug)}]({W}/{slug})"


def fn(
    cls: str,
    name: str,
    does: str,
    *,
    returns: str | None = None,
    params: str | None = None,
    used_on: list[str] | None = None,
    builder: str | None = None,
    example: str | None = None,
    next_name: str | None = None,
    next_page: str | None = None,
) -> str:
    owners = used_on if used_on is not None else USED_ON.get(name)
    shared = owners is not None and len(owners) > 1
    if name in CWIDGETS_BASE:
        title = f"## CWidgets::{name}"
    elif shared or cls in ("Several widgets", ""):
        title = f"## {name}"
    else:
        title = f"## {cls}::{name}"

    lines = [title, "", "<h4>What it does:</h4>", "", does, ""]
    if params:
        lines += ["<h4>Parameters:</h4>", "", params, ""]
    if returns:
        lines += ["<h4>What it returns:</h4>", "", returns, ""]
    if name in CWIDGETS_BASE:
        lines += [
            "<h4>Used on:</h4>",
            "",
            "Every widget. Defined on `CWidgets` and inherited by all controls.",
            "",
        ]
    elif name in CUSTOM_WIDGET_API:
        lines += [
            "<h4>Used on:</h4>",
            "",
            "Custom widgets that inherit `CWidgets`.",
            "",
        ]
    elif cls == "CRenderer":
        lines += ["<h4>Used on:</h4>", "", f"* {L('Renderer')} (`FGUI::RENDER`)", ""]
    elif cls == "CInput":
        lines += ["<h4>Used on:</h4>", "", f"* {L('Win32-Input')} (`FGUI::INPUT`)", ""]
    elif cls == "COverlay":
        lines += ["<h4>Used on:</h4>", "", f"* {L('Overlay')} (`FGUI::OVERLAY`)", ""]
    elif cls == "CAnimation":
        lines += ["<h4>Used on:</h4>", "", f"* {L('Animation')} (`FGUI::ANIM`)", ""]
    elif owners:
        lines += ["<h4>Used on:</h4>", ""]
        for page in owners:
            lines.append(f"* {L(page)}")
        lines.append("")
        if len(owners) > 1:
            lines += ["This function is shared across the types above.", ""]
    if builder:
        lines += ["<h4>Builder:</h4>", "", builder, ""]
    if example:
        lines += ["<h4>Example:</h4>", "", example, ""]
    lines += ["***", ""]
    if next_name and next_page:
        lines += [f"### What's next?", f"Next you will learn about the {L(next_page)} {next_name}."]
    else:
        lines += ["### What's next?", f"See the {L('Home')} page or the sidebar for more topics."]
    lines.append("")
    return "\n".join(lines)


def build_sidebar(page_slugs: set[str]) -> str:
    funcs: list[str] = []
    anim: list[str] = []
    render: list[str] = []
    inp: list[str] = []
    overlay: list[str] = []

    for slug in page_slugs:
        if slug in OVERVIEW_SLUGS or slug in WIDGET_SLUGS or slug.startswith("_"):
            continue
        if slug.startswith("CRenderer-"):
            render.append(slug)
        elif slug.startswith("CInput-"):
            inp.append(slug)
        elif slug.startswith("COverlay-"):
            overlay.append(slug)
        elif slug.startswith("CAnimation-"):
            anim.append(slug)
        elif slug in CBUILDER_DUPLICATE_SLUGS:
            continue
        else:
            funcs.append(slug)

    sort_key = sidebar_display
    funcs.sort(key=sort_key)
    anim.sort(key=sort_key)
    render.sort(key=sort_key)
    inp.sort(key=sort_key)
    overlay.sort(key=sort_key)

    lines = ["<h4>Setup:</h4>", ""]
    for slug in SETUP_SLUGS:
        lines.append(f"* {L(slug)}")
    lines += ["", "<h4>Widgets:</h4>", ""]
    for slug in WIDGET_SLUGS:
        lines.append(f"* {L(slug)}")
    lines += ["", "<h4>Functions:</h4>", ""]
    for slug in funcs:
        lines.append(f"* {L_slug(slug)}")
    lines += ["", "<h4>Animation:</h4>", ""]
    lines.append(f"* {L('Animation')}")
    for slug in anim:
        lines.append(f"* {L_slug(slug)}")
    lines += ["", "<h4>Renderer:</h4>", ""]
    lines.append(f"* {L('Renderer')}")
    for slug in render:
        lines.append(f"* {L_slug(slug)}")
    lines += ["", "<h4>Input System:</h4>", ""]
    lines.append(f"* {L('Win32-Input')}")
    for slug in inp:
        lines.append(f"* {L_slug(slug)}")
    lines += ["", "<h4>External Overlay:</h4>", ""]
    lines.append(f"* {L('Overlay')}")
    for slug in overlay:
        lines.append(f"* {L_slug(slug)}")
    lines.append("")
    return "\n".join(lines)


def widget_page(
    title: str,
    intro: str,
    how: str,
    example: str,
    usage: str | None = None,
    next_page: str | None = None,
) -> str:
    lines = [
        f"# {title}",
        "",
        "<h4>Introduction:</h4>",
        "",
        intro,
        "",
        "<h4>How it works:</h4>",
        "",
        how,
        "",
        "<h6>Example:</h6>",
        "",
        example,
    ]
    if usage:
        lines += ["", "<h5>Usage:</h5>", "", usage]
    lines += ["", "***", "", "### What's next?"]
    if next_page:
        lines.append(f"Next you will learn about the {L(next_page)} widget.")
    lines.append("")
    return "\n".join(lines)


BUILDER_INTRO = f"""FGUI ships a fluent builder, {L('Builder-Pattern')}. Call `Widget()` first, chain setup calls, then `SpawnIn()` on a container.

```cpp
FGUI::CBuilder ui;
ui.Widget(myWidget).Title("Example").Font("Tahoma", 12, true).SpawnIn(group, false);
```"""

CB = "std::make_shared"
WIDGET_CHAIN = [
    ("Button", "CheckBox"),
    ("CheckBox", "ColorPicker"),
    ("ColorPicker", "ComboBox"),
    ("ComboBox", "Container"),
    ("Container", "ItemSelector"),
    ("ItemSelector", "KeyBinder"),
    ("KeyBinder", "Label"),
    ("Label", "ListBox"),
    ("ListBox", "MultiBox"),
    ("MultiBox", "Slider"),
    ("Slider", "TabPanel"),
    ("TabPanel", "TextBox"),
    ("TextBox", "Home"),
]

WIDGET_PAGES: dict[str, str] = {}

for i, (cur, nxt) in enumerate(WIDGET_CHAIN):
    if cur == "Button":
        WIDGET_PAGES[cur] = widget_page(
            "Button",
            "Buttons trigger a callback when clicked.",
            "Attach a `std::function<void()>` with `AddCallback` or the builder `Callback()`.",
            f"""```cpp
std::shared_ptr<FGUI::CButton> apply = {CB}<FGUI::CButton>();

void OnApply() {{ /* ... */ }}

FGUI::CBuilder ui;
ui.Widget(apply).Title("Apply").Font("Tahoma", 12, true).Callback(OnApply).SpawnIn(group, false);
```""",
            next_page=nxt,
        )
    elif cur == "CheckBox":
        WIDGET_PAGES[cur] = widget_page(
            "CheckBox",
            "A checkbox is a boolean toggle.",
            "Use `GetState()` while your game logic runs, or `SetState()` to change it from code.",
            f"""```cpp
std::shared_ptr<FGUI::CCheckBox> enabled = {CB}<FGUI::CCheckBox>();
FGUI::CBuilder ui;
ui.Widget(enabled).Title("Enabled").State(true).SpawnIn(group, false);
```""",
            "```cpp\nif (enabled->GetState()) { /* on */ }\n```",
            next_page=nxt,
        )
    elif cur == "ColorPicker":
        WIDGET_PAGES[cur] = widget_page(
            "ColorPicker",
            "HSB color picker with hex entry and swatch history.",
            "The picked color is read with `GetColor()`. Lower `Pixelation()` keeps cells sharper.",
            f"""```cpp
std::shared_ptr<FGUI::CColorPicker> accent = {CB}<FGUI::CColorPicker>();
FGUI::CBuilder ui;
ui.Widget(accent).Title("Accent").Color(106, 160, 246).Pixelation(2).SpawnIn(group, false);
FGUI::CONFIG.m_clrAccent = accent->GetColor();
```""",
            next_page=nxt,
        )
    elif cur == "ComboBox":
        WIDGET_PAGES[cur] = widget_page(
            "ComboBox",
            "Dropdown list. Entries use `AddEntry` or builder `Entry()`.",
            "The list scrolls when it overflows. `AddCallback` runs when the selection changes.",
            f"""```cpp
std::shared_ptr<FGUI::CComboBox> mode = {CB}<FGUI::CComboBox>();
FGUI::CBuilder ui;
ui.Widget(mode).Title("Mode").Size(240, 20).Entry("Solid").Entry("Glass").Index(0).SpawnIn(group, false);
```""",
            next_page=nxt,
        )
    elif cur == "Container":
        WIDGET_PAGES[cur] = widget_page(
            "Container",
            "Containers are windows and group boxes. No parent means a top-level window. With a parent, the container is a group.",
            "Call `Render()` on the root window each frame. Toggle visibility with `Key()` on the window and `GetState()` / `SetState()`.",
            f"""```cpp
std::shared_ptr<FGUI::CContainer> window = {CB}<FGUI::CContainer>();
std::shared_ptr<FGUI::CContainer> general = {CB}<FGUI::CContainer>();
FGUI::CBuilder ui;
ui.Widget(window).Title("FGUI").Size(900, 560).Key(0x2D).State(true);
ui.Widget(general).Title("General").SpawnIn(window, false);

while (FGUI::RENDER.PumpMessages()) {{
  FGUI::RENDER.BeginFrame(FGUI::CONFIG.m_clrBackground);
  window->Render();
  FGUI::RENDER.EndFrame();
}}
```""",
            f"Auto placement stacks children. Group boxes tile and wrap. See {L('SetFlow')}, {L('Arrange')}, and {L('SpawnIn')}.",
            next_page=nxt,
        )
    elif cur == "ItemSelector":
        WIDGET_PAGES[cur] = widget_page(
            "ItemSelector",
            "Left and right arrows pick one entry from a list.",
            "Entries are added like a combo box. The widget slides between items when animation is enabled.",
            f"""```cpp
std::shared_ptr<FGUI::CItemSelector> side = {CB}<FGUI::CItemSelector>();
FGUI::CBuilder ui;
ui.Widget(side).Title("Side").Entry("Left").Entry("Right").Index(0).SpawnIn(group, false);
```""",
            next_page=nxt,
        )
    elif cur == "KeyBinder":
        WIDGET_PAGES[cur] = widget_page(
            "KeyBinder",
            "Captures a virtual-key for hold, click, or toggle styles.",
            "Use `KEY_BINDER_STYLE` with the builder `Style()` call.",
            f"""```cpp
std::shared_ptr<FGUI::CKeyBinder> toggle = {CB}<FGUI::CKeyBinder>();
FGUI::CBuilder ui;
ui.Widget(toggle).Title("Toggle").Key(0x2D).Style(FGUI::KEY_BINDER_STYLE::TOGGLE).SpawnIn(group, false);
```""",
            next_page=nxt,
        )
    elif cur == "Label":
        WIDGET_PAGES[cur] = widget_page(
            "Label",
            "Text label. Supports normal, colored, separator, and link styles.",
            "Link labels use `HREF()` with a tab title (switches tabs) or an `https://` URL. `Medium()` can show a label only on one tab page.",
            f"""```cpp
std::shared_ptr<FGUI::CLabel> link = {CB}<FGUI::CLabel>();
FGUI::CBuilder ui;
ui.Widget(link).Title("Open site").Style(FGUI::LABEL_STYLE::LINK).HREF("https://example.com").SpawnIn(group, false);
```""",
            next_page=nxt,
        )
    elif cur == "ListBox":
        WIDGET_PAGES[cur] = widget_page(
            "ListBox",
            "Scrollable list of entries with its own scrollbar.",
            "`GetValue()` returns the custom value passed to `AddEntry`. `AddCallback` runs when the selection changes.",
            f"""```cpp
std::shared_ptr<FGUI::CListBox> players = {CB}<FGUI::CListBox>();
FGUI::CBuilder ui;
ui.Widget(players).Title("Players").Size(280, 120).Entry("alpha").Entry("bravo").Index(0).SpawnIn(group, false);
```""",
            next_page=nxt,
        )
    elif cur == "MultiBox":
        WIDGET_PAGES[cur] = widget_page(
            "MultiBox",
            "Multi-select dropdown. Each entry is a checkbox inside the list.",
            "Read flags with `GetValue(index)`. Toggle the dropdown with `GetState()` / `SetState()`.",
            f"""```cpp
std::shared_ptr<FGUI::CMultiBox> flags = {CB}<FGUI::CMultiBox>();
FGUI::CBuilder ui;
ui.Widget(flags).Title("Flags").Entry("Aim", true).Entry("Visuals").SpawnIn(group, false);
```""",
            next_page=nxt,
        )
    elif cur == "Slider":
        WIDGET_PAGES[cur] = widget_page(
            "Slider",
            "Draggable float value between a min and max range.",
            "Use `Prefix()` for units shown next to the value (`%`, `deg`, etc).",
            f"""```cpp
std::shared_ptr<FGUI::CSlider> amount = {CB}<FGUI::CSlider>();
FGUI::CBuilder ui;
ui.Widget(amount).Title("Amount").Range(0.f, 100.f).Value(35.f).Prefix("%").SpawnIn(group, false);
```""",
            next_page=nxt,
        )
    elif cur == "TabPanel":
        WIDGET_PAGES[cur] = widget_page(
            "TabPanel",
            "Tab headers that control which child widgets are visible through `Medium()`.",
            "Add tabs with `Tab()` or `AddTab()`. Children use `Medium(tabPanel, pageIndex)`.",
            f"""```cpp
std::shared_ptr<FGUI::CTabPanel> tabs = {CB}<FGUI::CTabPanel>();
std::shared_ptr<FGUI::CListBox> list = {CB}<FGUI::CListBox>();
FGUI::CBuilder ui;
ui.Widget(tabs).Tab("Players").Tab("Labels").Index(0).SpawnIn(group, false);
ui.Widget(list).Medium(tabs, 0).Entry("alpha").SpawnIn(group, false);
```""",
            next_page=nxt,
        )
    elif cur == "TextBox":
        WIDGET_PAGES[cur] = widget_page(
            "TextBox",
            "Single-line text field with undo, clipboard shortcuts, and optional password or uppercase styles.",
            "Limit length with `Length()`. Read the string with `GetText()`.",
            f"""```cpp
std::shared_ptr<FGUI::CTextBox> name = {CB}<FGUI::CTextBox>();
FGUI::CBuilder ui;
ui.Widget(name).Title("Name").Text("player").Length(24).SpawnIn(group, false);
```""",
            next_page=nxt,
        )


PAGES: dict[str, str] = dict(WIDGET_PAGES)

# --- CWidgets base ---
base_fns = [
    ("SetPosition", "Stores the widget position in pixels inside its parent. Manual positions skip auto placement.", "Two `unsigned int` values: `x` and `y`.", None, "Every widget.", "`Position(x, y)` on the builder.", "```cpp\nwidget->SetPosition(10, 20);\n```"),
    ("IsManualPosition", "Returns whether `SetPosition` or builder `Position()` was used.", None, "`true` when the widget keeps a manual position.", "Every widget.", None, None),
    ("SetFlow", "Sets how this widget flows when auto placement runs inside a horizontal container.", "`FGUI::LAYOUT_FLOW` value.", None, "Every widget.", "`Flow(flow)` on non-container widgets.", None),
    ("GetFlow", "Returns the flow direction for this widget.", None, "`FGUI::LAYOUT_FLOW`.", "Every widget.", None, None),
    ("HasFlow", "Returns whether `SetFlow` was called.", None, "`true` when flow was set.", "Every widget.", None, None),
    ("GetPosition", "Returns the widget position relative to its parent container.", None, "`FGUI::POINT` with `m_iX` and `m_iY`.", "Every widget.", "No builder alias. Set with `Position()`.", "```cpp\nauto pt = widget->GetPosition();\n```"),
    ("GetAbsolutePosition", "Returns screen-space position of the widget.", None, "`FGUI::POINT`.", "Every widget.", None, None),
    ("SetSize", "Sets width and height in pixels.", "Two overloads: `(width, height)` or `FGUI::DIMENSION`.", None, "Every widget.", "`Size(width, height)`.", None),
    ("GetSize", "Returns the widget size.", None, "`FGUI::DIMENSION` with `m_iWidth` and `m_iHeight`.", "Every widget.", None, None),
    ("HasSize", "Returns whether an explicit size was set.", None, "`true` when `SetSize` ran.", "Every widget.", None, None),
    ("PreferredSize", "Returns the size from the constructor or from `SetSize`.", None, "`FGUI::DIMENSION`.", "Every widget.", None, None),
    ("SetAnimationType", "Chooses fade, scroll, slide, or none for this widget.", "`FGUI::ANIMATION` flags combined with `|`.", None, "Widgets that support the chosen type.", "`Animation(type, ms, ease)`.", None),
    ("SetAnimationSpeed", "Forwards to `FGUI::ANIM.SetSpeed`. Static helper on `CWidgets`.", "`int milliseconds`.", "Static.", "All widgets.", "Second argument of builder `Animation()`, or call `ANIM.SetSpeed` directly.", None),
    ("SetAnimationEase", "Forwards to `FGUI::ANIM.SetEase`. Static helper on `CWidgets`.", "`bool enabled`.", "Static.", "All widgets.", "Third argument of builder `Animation()`, or call `ANIM.SetEase` directly.", None),
    ("UsesAnimation", "Checks whether this widget runs a given animation flag.", "`FGUI::ANIMATION type`.", "`true` when supported and enabled.", "Every widget.", None, None),
    ("SetAnimationSupport", "Marks which animation types a custom widget allows.", "`FGUI::ANIMATION` mask.", None, "Custom widgets.", None, None),
    ("SetTitle", "Sets the widget label shown in chrome.", "`std::string title`.", None, "Every widget.", "`Title(title)`.", None),
    ("GetTitle", "Returns the title string.", None, "`std::string`.", "Every widget.", None, None),
    ("SetTooltip", "Sets hover tooltip text.", "`std::string tooltip`.", None, "Every widget.", "`Tooltip(text)`.", None),
    ("GetTooltip", "Returns tooltip text.", None, "`std::string`.", "Every widget.", None, None),
    ("SetFlags", "Replaces widget flags (`WIDGET_FLAG`).", "`int flags`.", None, "Every widget.", "`Flag(flag)`.", None),
    ("GetFlags", "Tests a single flag.", "`FGUI::WIDGET_FLAG`.", "`true` when present.", "Every widget.", None, None),
    ("IsUnlocked", "Returns whether the widget is allowed to draw and receive input.", None, "`true` when unlocked.", "Every widget.", None, None),
    ("SetMedium", "Hooks this widget to a controller (tab panel, combo index, etc).", "Controller widget pointer and `int page`.", None, "Every widget.", "`Medium(medium, page)`.", None),
    ("GetMedium", "Returns the controller widget.", None, "`std::shared_ptr<FGUI::CWidgets>`.", "Every widget.", None, None),
    ("GetType", "Returns the `WIDGET_TYPE` value.", None, "`int`.", "Every widget.", None, None),
    ("SetFont", "Creates or assigns the widget font.", "Family string, size, flags, bold, or a `WIDGET_FONT` struct.", None, "Every widget.", "`Font(...)`.", None),
    ("GetFont", "Returns the font handle used for drawing.", None, "`FGUI::FONT`.", "Every widget.", None, None),
    ("GetWindowContainer", "Walks parents until it finds the root window container.", None, "Window container pointer.", "Every widget.", None, None),
    ("SetParentWidget", "Sets the parent link. Usually done by `AddWidget`.", "Parent widget pointer.", None, "Every widget.", None, None),
    ("GetParentWidget", "Returns the direct parent widget.", None, "Parent pointer or null.", "Every widget.", None, None),
    ("GetParentContainer", "Returns the parent when it is a `CContainer`.", None, "`std::shared_ptr<CContainer>` or null.", "Every widget.", None, None),
    ("InteractiveArea", "Screen rectangle that blocks clicks through focused widgets.", None, "`FGUI::AREA`.", "Widgets with popups (`CColorPicker`, etc).", None, None),
    ("Place", "Writes position during auto layout without marking manual placement.", "`int x`, `int y`.", None, "Used internally; custom layout code.", None, None),
    ("Resize", "Writes size during auto layout.", "Width and height.", None, "Used internally.", None, None),
]

for i, tup in enumerate(base_fns):
    name = tup[0]
    nxt = base_fns[i + 1][0] if i + 1 < len(base_fns) else "Render"
    PAGES[name] = fn(
        "CWidgets",
        name,
        tup[1],
        params=tup[2],
        returns=tup[3],
        builder=tup[5],
        example=tup[6],
        next_name="function",
        next_page=nxt,
    )

# Container methods
container_fns = [
    ("Render", "Draws the container, runs input, and renders children.", None, None, "`CContainer` windows and groups.", None, "```cpp\nwindow->Render();\n```"),
    ("SaveToFile", "Writes widget state to a JSON file.", "`std::string file` path.", None, "Root containers.", None, "```cpp\nwindow->SaveToFile(\"menu.json\");\n```"),
    ("LoadFromFile", "Loads widget state from JSON.", "File path.", None, "Root containers.", None, None),
    ("SetState", "Opens or closes a window container.", "`bool state`.", None, "Window `CContainer`. Also checkboxes, combo/multi dropdowns.", "`State(bool)`.", None),
    ("GetState", "Returns open/checked/dropdown state depending on widget type.", None, "`bool`.", "Window, `CCheckBox`, `CComboBox`, `CMultiBox`.", None, None),
    ("SetScrollBarState", "Enables vertical scrolling inside a group.", "`bool`.", None, "`CContainer` groups.", "`ScrollBar(bool)`.", None),
    ("GetScrollBarState", "Returns whether the group scrollbar is enabled.", None, "`bool`.", "`CContainer`.", None, None),
    ("GetScrollOffset", "Vertical scroll offset in pixels.", None, "`int`.", "`CContainer`.", None, None),
    ("GetScrollOffsetX", "Horizontal scroll offset in pixels.", None, "`int`.", "`CContainer`.", None, None),
    ("SetFocusedWidget", "Focuses a child widget.", "Widget pointer.", None, "`CContainer`.", None, None),
    ("GetFocusedWidget", "Returns the focused child.", None, "Widget pointer.", "`CContainer`.", None, None),
    ("AddCallback", "Runs a function while a window container stays open.", "`std::function<void()>`.", None, "Window `CContainer`, `CButton`, `CCheckBox`, `CComboBox`, `CListBox`, `CLabel`.", "`Callback(fn)`.", None),
    ("SetKey", "Toggle key for the root window.", "Virtual-key `unsigned int`.", None, "Window `CContainer`, `CKeyBinder`.", "`Key(vk)`.", None),
    ("GetKey", "Reads the bound virtual-key.", None, "`unsigned int` on windows. `CKeyBinder` uses a different getter signature.", "Window, `CKeyBinder`.", "`Key(vk)`.", None),
    ("AddWidget", "Adds a child widget to the container.", "Widget pointer and `bool padding`.", None, "`CContainer`.", "`SpawnIn(container, padding)`.", None),
    ("SetChildFlow", "Default flow for children without their own `SetFlow`.", "`FGUI::LAYOUT_FLOW`.", None, "`CContainer`.", "`Flow(flow)` on containers.", None),
    ("Arrange", "Runs auto placement for children without manual positions.", None, None, "`CContainer`.", None, None),
    ("SetCursor", "Forces a container cursor style.", "`FGUI::CURSOR_STYLE`.", None, "`CContainer`.", None, None),
    ("GetCursor", "Cursor chosen after hover tests.", None, "`FGUI::CURSOR_STYLE`.", "`CContainer`.", None, None),
    ("SelectTab", "Selects a tab by title in this container subtree.", "Tab title string.", "`true` when found.", "`CContainer` windows.", None, "```cpp\nwindow->SelectTab(\"Players\");\n```"),
]
SHARED_MULTI = {"AddCallback", "SetState", "GetState", "SetKey", "GetKey"}
for i, tup in enumerate(container_fns):
    name = tup[0]
    nxt = container_fns[i + 1][0] if i + 1 < len(container_fns) else "AddEntry"
    cls = "Several widgets" if name in SHARED_MULTI else "CContainer"
    PAGES[name] = fn(
        cls,
        name,
        tup[1],
        params=tup[2],
        returns=tup[3],
        builder=tup[5],
        example=tup[6],
        next_name="function",
        next_page=nxt,
    )

# Shared widget methods
shared = [
    ("AddEntry", "Adds a row to list-style widgets.", "`std::string name`, optional `unsigned int` or `bool` value.", None, "`CComboBox`, `CMultiBox`, `CListBox`, `CItemSelector`. `CTabPanel` uses `AddTab` instead.", "`Entry(title, value)` or `Entries(vector)`.", None),
    ("AddTab", "Adds a tab button.", "`std::string title`.", None, "`CTabPanel`.", "`Tab(title)` or `Tabs(vector)`.", None),
    ("SetIndex", "Selects an entry by index.", "`std::size_t index`.", None, "`CComboBox`, `CListBox`, `CTabPanel`, `CItemSelector`.", "`Index(i)`.", None),
    ("GetIndex", "Returns the selected index.", None, "`std::size_t`.", "Same as `SetIndex`.", None, None),
    ("SetValue", "Sets slider value or per-entry payload.", "Depends on widget.", None, "`CSlider`, `CComboBox`, `CItemSelector`, `CMultiBox`.", "`Value(float)` on sliders.", None),
    ("GetValue", "Reads slider value or entry payload.", None, "Type depends on widget.", "`CSlider`, `CListBox`, `CComboBox`, `CMultiBox`, `CItemSelector`.", None, None),
    ("SetColor", "Sets label or picker color.", "`FGUI::COLOR` or RGBA bytes.", None, "`CLabel`, `CColorPicker`.", "`Color(...)`.", None),
    ("GetColor", "Returns widget color.", None, "`FGUI::COLOR`.", "`CLabel`, `CColorPicker`.", None, None),
    ("SetPixelation", "Color picker cell size.", "`unsigned int`.", None, "`CColorPicker`.", "`Pixelation(n)`.", None),
    ("GetPixelation", "Returns picker cell size.", None, "`unsigned int`.", "`CColorPicker`.", None, None),
    ("SetText", "Sets text box contents.", "`std::string`.", None, "`CTextBox`. Labels use `SetTitle` / builder `Text()`.", "`Text(string)`.", None),
    ("GetText", "Reads text box contents.", None, "`std::string`.", "`CTextBox`.", None, None),
    ("SetLength", "Maximum text box length.", "`unsigned int`.", None, "`CTextBox`.", "`Length(n)`.", None),
    ("SetStyle", "Widget-specific style enum.", "Label, text box, tab, or key binder style.", None, "Those widget types.", "`Style(enum)`.", None),
    ("GetStyle", "Reads style as `int`.", None, "`int`.", "`CLabel`, `CTabPanel`.", None, None),
    ("SetRange", "Slider min and max.", "Two `float` values.", None, "`CSlider`.", "`Range(min, max)`.", None),
    ("SetPrefix", "Suffix shown beside slider value.", "`std::string`.", None, "`CSlider`.", "`Prefix(text)`.", None),
    ("AddLinkCallback", "Sets link target for `LABEL_STYLE::LINK`.", "Tab title or URL.", None, "`CLabel`.", "`HREF(target)`.", None),
    ("HasAction", "Whether the label runs a callback or link.", None, "`bool`.", "`CLabel`.", None, None),
    ("IsEditing", "Whether a text box has focus for typing.", None, "`bool`.", "`CTextBox`.", None, None),
    ("Select", "Selects a tab on a panel by title.", "Tab title.", "`true` when found.", "`CTabPanel`.", None, None),
    ("TabBounds", "Returns the screen rectangle of a tab button.", "Tab index.", "`FGUI::AREA`.", "`CTabPanel`.", None, None),
    ("OpenBrowser", "Opens a URL with the shell.", "URL string.", None, "Global helper declared with labels.", None, None),
]
for name, *rest in shared:
    PAGES[name] = fn(
        "Several widgets",
        name,
        rest[0],
        params=rest[1],
        returns=rest[2],
        builder=rest[4],
        example=rest[5],
    )

BUILDER_METHODS = [
    ("Widget", "Selects the widget that the next chained calls configure.", "`std::shared_ptr<CWidgets>` — must be constructed first.", None, "Start of every chain.", None, None),
    ("Title", "Calls `SetTitle` on the queued widget.", "`std::string`.", None, "All widgets.", None, None),
    ("Position", "Calls `SetPosition`.", "x, y in pixels.", None, "All widgets.", None, None),
    ("Size", "Calls `SetSize`.", "width, height.", None, "All widgets.", None, None),
    ("Font", "Calls `SetFont`.", "family, size, bold, flags, or `WIDGET_FONT`.", None, "All widgets.", None, None),
    ("Tooltip", "Calls `SetTooltip`.", "`std::string`.", None, "All widgets.", None, None),
    ("Flag", "Calls `SetFlags` with one `WIDGET_FLAG`.", "Flag enum.", None, "All widgets.", None, None),
    ("Flow", "Calls `SetChildFlow` on containers or `SetFlow` on widgets.", "`LAYOUT_FLOW`.", None, "Containers and widgets.", None, None),
    ("ScrollBar", "Calls `SetScrollBarState` on group containers.", "`bool`.", None, "Group `CContainer`.", None, None),
    ("Medium", "Calls `SetMedium`.", "Controller widget and page index.", None, "All widgets.", None, None),
    ("Color", "Sets color on labels and pickers.", "RGBA or `FGUI::COLOR`.", None, "`CLabel`, `CColorPicker`.", None, None),
    ("Key", "Sets window toggle key or key binder key.", "Virtual-key.", None, "Window, `CKeyBinder`.", None, None),
    ("Text", "Sets text box text or label title.", "`std::string`.", None, "`CTextBox`, `CLabel`.", None, None),
    ("Index", "Selects list/tab/combo index.", "`std::size_t`.", None, "List widgets.", None, None),
    ("Value", "Sets slider value.", "`float`.", None, "`CSlider`.", None, None),
    ("Prefix", "Sets slider suffix.", "`std::string`.", None, "`CSlider`.", None, None),
    ("State", "Sets open/checked/dropdown state.", "`bool`.", None, "Window, checkbox, combo, multibox.", None, None),
    ("Style", "Sets widget-specific style enum.", "Label, text box, tab, or binder style.", None, "Those types.", None, None),
    ("Callback", "Registers `AddCallback` where supported.", "`std::function<void()>`", None, "Button, checkbox, combo, list, label, window.", None, None),
    ("Range", "Sets slider min/max.", "Two floats.", None, "`CSlider`.", None, None),
    ("Length", "Sets text box limit.", "`unsigned int`.", None, "`CTextBox`.", None, None),
    ("Tab", "Adds one tab.", "Title string.", None, "`CTabPanel`.", None, None),
    ("Entry", "Adds one list entry.", "Title and optional value.", None, "List-style widgets.", None, None),
]
for name, *rest in BUILDER_METHODS:
    page = f"CBuilder-{name}"
    PAGES[page] = fn(
        "CBuilder",
        name,
        rest[0],
        params=rest[1],
        returns=rest[2],
        builder=rest[4],
        example=rest[5],
    )

# Builder-only pages
builder_only = [
    ("SpawnIn", "Adds the current widget to a container.", "`std::shared_ptr<CContainer>` and optional `bool padding` (default `true`).", None, "End of every builder chain.", None, "```cpp\nui.Widget(box).Title(\"General\").SpawnIn(window, false);\n```"),
    ("HREF", "Link label destination.", "Tab name or `https://` URL.", None, "`CLabel` only.", None, None),
    ("Entries", "Adds many strings at once.", "`std::vector<std::string>`.", None, "List-style widgets.", None, None),
    ("Tabs", "Adds many tab titles.", "String vector.", None, "`CTabPanel`.", None, None),
]
for name, *rest in builder_only:
    PAGES[name] = fn("CBuilder", name, rest[0], params=rest[1], returns=rest[2], builder=rest[4], example=rest[5])

PAGES["CBuilder-Animation"] = fn(
    "CBuilder",
    "Animation",
    "Sets animation type, duration, and easing for the queued widget.",
    params="See `CWidgets::SetAnimationType`.",
    builder="Calls `SetAnimationSpeed`, `SetAnimationEase`, and `SetAnimationType`.",
    example="```cpp\nui.Widget(group).Animation(FGUI::ANIMATION::SLIDE).SpawnIn(window, false);\n```",
)

# Virtual overrides (protected methods on CWidgets)
for display, does in [
    ("Geometry", "Draw the widget. Override in custom widgets."),
    ("Update", "Per-frame logic before input."),
    ("Input", "Handle mouse and keyboard inside the widget."),
    ("Save", "Write JSON state for config save."),
    ("Load", "Read JSON state for config load."),
    ("Tooltip", "Draw tooltip when hovered."),
]:
    PAGES[display] = fn(
        "CWidgets",
        display,
        does + " Called by the library; do not call from game code.",
    )

RENDER_FNS = [
    ("Initialize", "Creates the device and swap chain, or attaches to an existing `HWND`.", "Two overloads: `HWND` or `(width, height, title)`.", "`bool` success.", None, None),
    ("Shutdown", "Tears down D3D12 and the window.", None, None, None, None),
    ("Resize", "Resizes the swap chain backing buffers.", "Width and height in pixels.", None, None, None),
    ("PumpMessages", "Runs the Win32 message loop for the FGUI window.", None, "`false` when the window closes.", None, None),
    ("BeginFrame", "Captures backdrop for blur and clears the render target.", "Optional clear `FGUI::COLOR`.", None, None, None),
    ("EndFrame", "Presents the frame.", None, None, None, None),
    ("PushClip", "Pushes a rectangular clip rect.", "x, y, width, height.", None, None, None),
    ("PopClip", "Restores the previous clip rect.", None, None, None, None),
    ("Window", "Returns the `HWND` owned or attached by the renderer.", None, "`HWND`.", None, None),
    ("SetBackdrop", "Window sampled by `BlurredRectangle`.", "Target `HWND`.", None, None, None),
    ("CreateFont", "Registers a font for `Text()`.", "Family, size, flags, bold.", None, None, None),
    ("BoldFont", "Derives a bold variant from a font handle.", None, "`FGUI::FONT`.", None, None),
    ("GetScreenSize", "Client size of the render target.", None, "`FGUI::DIMENSION`.", None, None),
    ("GetTextSize", "Pixel size of a string.", "Font handle and text.", "`FGUI::DIMENSION`.", None, None),
    ("Rectangle", "Filled axis-aligned rectangle.", "Position, size, color.", None, None, None),
    ("Outline", "1px rectangle border.", None, None, None, None),
    ("Gradient", "Two-color gradient fill.", "Colors and horizontal flag.", None, None, None),
    ("RoundedRectangle", "Rounded or square panel fill.", "Radius, optional glass and corner flags.", None, None, None),
    ("RoundedBlurredRectangle", "Frosted rounded panel.", None, None, None, None),
    ("BlurredRectangle", "Square frosted panel.", None, None, None, None),
    ("RoundedGradient", "Rounded gradient fill.", None, None, None, None),
    ("Line", "Single line segment.", None, None, None, None),
    ("Text", "Draws text with a font handle.", None, None, None, None),
]
def _tup7(tup: tuple) -> tuple:
    return (*tup, *[None] * (7 - len(tup)))[:7]


for i, tup in enumerate(RENDER_FNS):
    name, does, params, returns, widgets, builder, example = _tup7(tup)
    nxt = f"CRenderer-{RENDER_FNS[i + 1][0]}" if i + 1 < len(RENDER_FNS) else "CInput-Attach"
    page = f"CRenderer-{name}"
    PAGES[page] = fn(
        "CRenderer",
        name,
        does,
        params=params,
        returns=returns,
        builder=builder,
        example=example,
        next_name="function",
        next_page=nxt,
    )

INPUT_FNS = [
    ("Attach", "Binds input sampling to a window.", "`HWND`.", None, None, None),
    ("PullInput", "Samples keyboard, mouse, and wheel for the frame.", None, None, None, None),
    ("IsKeyHeld", "Key down this frame.", "Virtual-key code.", "`bool`.", None, None),
    ("IsKeyPressed", "Key edge pressed.", "Virtual-key code.", "`bool`.", None, None),
    ("IsKeyReleased", "Key edge released.", "Virtual-key code.", "`bool`.", None, None),
    ("GetCursorPos", "Client cursor position.", None, "`FGUI::POINT`.", None, None),
    ("GetCursorPosDelta", "Movement since last `PullInput`.", None, "`FGUI::POINT`.", None, None),
    ("IsCursorInArea", "Hit-tests a rectangle.", "`FGUI::AREA`.", "`bool`.", None, None),
    ("AddWheel", "Accumulates wheel delta (hook path).", "Signed delta.", None, None, None),
    ("GetWheelDelta", "Peek wheel notches.", None, "`int`.", None, None),
    ("ConsumeWheel", "Returns wheel notches and clears them.", None, "`int`.", None, None),
]
for i, tup in enumerate(INPUT_FNS):
    name, does, params, returns, widgets, builder, example = _tup7(tup)
    nxt = f"CInput-{INPUT_FNS[i + 1][0]}" if i + 1 < len(INPUT_FNS) else "COverlay-Hijack"
    page = f"CInput-{name}"
    PAGES[page] = fn(
        "CInput",
        name,
        does,
        params=params,
        returns=returns,
        builder=builder,
        example=example,
        next_name="function",
        next_page=nxt,
    )

OVERLAY_FNS = [
    ("Hijack", "Finds or takes a target window and creates the overlay.", "HWND, title string, pid, or process name overloads.", "`bool` success.", None, None),
    ("Follow", "Matches overlay size and position to the target.", None, "`false` when the target is gone.", None, None),
    ("Release", "Destroys the overlay window.", None, None, None, None),
    ("GetTarget", "Returns the hijacked `HWND`.", None, "`HWND`.", None, None),
    ("GetWindow", "Returns the overlay `HWND`.", None, "`HWND`.", None, None),
]
for i, tup in enumerate(OVERLAY_FNS):
    name, does, params, returns, widgets, builder, example = _tup7(tup)
    nxt = f"COverlay-{OVERLAY_FNS[i + 1][0]}" if i + 1 < len(OVERLAY_FNS) else "CAnimation-SetSpeed"
    page = f"COverlay-{name}"
    PAGES[page] = fn(
        "COverlay",
        name,
        does,
        params=params,
        returns=returns,
        builder=builder,
        example=example,
        next_name="function",
        next_page=nxt,
    )

ANIMATION_FNS = [
    (
        "SetSpeed",
        "Sets how long fade, scroll, and slide motion take across the UI.",
        "`int milliseconds` (clamped to at least 1).",
        None,
        None,
        "```cpp\nFGUI::ANIM.SetSpeed(220);\n```",
    ),
    ("GetSpeed", "Returns the animation duration.", None, "`int` milliseconds.", None, None, None),
    (
        "SetEase",
        "When false, scroll and slide jump straight to the target.",
        "`bool enabled`.",
        None,
        None,
        None,
    ),
    ("GetEase", "Returns whether easing is enabled.", None, "`bool`.", None, None, None),
]
for i, tup in enumerate(ANIMATION_FNS):
    name, does, params, returns, widgets, builder, example = _tup7(tup)
    nxt = f"CAnimation-{ANIMATION_FNS[i + 1][0]}" if i + 1 < len(ANIMATION_FNS) else "Home"
    page = f"CAnimation-{name}"
    PAGES[page] = fn(
        "CAnimation",
        name,
        does,
        params=params,
        returns=returns,
        builder=builder,
        example=example,
        next_name="function",
        next_page=nxt,
    )

# System pages
PAGES["Home"] = f"""<p align="center">
  <img width="178" src="https://github.com/otvv/fgui/blob/fgui-reborn/resources/repo/fgui_logo.png" alt="logo">
</p>

Welcome to the **FGUI** wiki.

This library ships a Direct3D 12 renderer, Win32 input, optional window hijacker (for external overlay), JSON save/load config system and auto widget positioning.

<h4>Start here</h4>

* {L('First-Steps')}: CMake, `FGUI_IMPLEMENTATION`, demo loop
* {L('Builder-Pattern')}: fluent widget setup
* [Basic Theming]({W}/Color-Scheme): `FGUI::CONFIG` colors
* {L('Animation')}: `FGUI::ANIM` timing
* {L('Renderer')}: `FGUI::RENDER`
* [Input System]({W}/Win32-Input): `FGUI::INPUT`
* [External Overlay]({W}/Overlay): external `FGUI::OVERLAY`

<h4>Widgets</h4>

See the sidebar for Button, CheckBox, ColorPicker, ComboBox, Container, ItemSelector, KeyBinder, Label, ListBox, MultiBox, Slider, TabPanel, and TextBox documentation.

<h4>Functions/API</h4>

You can also check for the documentation of every public function from the library in the sidebar.

<h4>Notes</h4>

* Virtual-key codes are Windows VK values (ex: `0x2D` is Insert).
* Group boxes are `CContainer` widgets spawned inside a CContainer (window) parent.
* Leave out `Position()` to let FGUI stack or tile children automatically.
"""

PAGES["First-Steps"] = f"""# First Steps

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
{{
  FGUI::RENDER.BeginFrame(FGUI::CONFIG.m_clrBackground);
  window->Render();
  FGUI::RENDER.EndFrame();
}}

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

See the {L('Builder-Pattern')} page for the rest of the builder calls.

<h4>Color scheme:</h4>

The color scheme lives in `FGUI/config.hpp`. Edit the defaults there, or assign `FGUI::CONFIG` at runtime. You do not need a custom `theme.hpp`.

```cpp
FGUI::CONFIG.m_clrAccent = {{106, 160, 246}};
FGUI::CONFIG.m_clrWindow = {{35, 35, 35}};
FGUI::CONFIG.m_clrGroup = {{42, 42, 42}};
FGUI::CONFIG.m_clrField = {{28, 28, 28}};
FGUI::CONFIG.m_clrButton = {{52, 52, 52}};
FGUI::CONFIG.m_clrBorder = {{70, 70, 70}};
FGUI::CONFIG.m_clrText = {{230, 230, 230}};
FGUI::CONFIG.m_clrBackground = {{25, 25, 25}};
```

Accent is the highlight (checkboxes, sliders, scroll thumbs, selections). Window and group are the panel fills; they are drawn over the backdrop blur, so a lower alpha on those colors lets more of the blur through. Field, button, border, and text cover the controls. Background is the clear color behind the menu. More detail is on the {L('Color-Scheme')} page.

<h4>External overlay:</h4>

Hijack the game window. FGUI creates an overlay, keeps it aligned with the target, and samples that window for the backdrop blur. Exclusive fullscreen will not capture. See {L('Overlay')}.

```cpp
#define FGUI_IMPLEMENTATION
#include "FGUI/FGUI.hpp"

FGUI::OVERLAY.Hijack("Game Title");
// FGUI::OVERLAY.HijackProcess("game.exe");
// FGUI::OVERLAY.Hijack(gameWindow);

while (FGUI::RENDER.PumpMessages() && FGUI::OVERLAY.Follow())
{{
  FGUI::RENDER.BeginFrame(FGUI::CONFIG.m_clrBackground);
  menu->Render();
  FGUI::RENDER.EndFrame();
}}

FGUI::OVERLAY.Release();
```

<h4>Internal hook:</h4>

Hook `IDXGISwapChain::Present` and the game's window procedure. Present is the render call. The window procedure is the input call. Mouse buttons and keys still come from `GetAsyncKeyState` inside `PullInput`. The wheel does not, so the hooked procedure forwards it. FGUI presents its own swap chain inside `EndFrame`. Do not pass the game window to `Initialize`. That window is already presenting. Call the original `Present` and the original window procedure after FGUI has handled the message.

```cpp
#define FGUI_IMPLEMENTATION
#include "FGUI/FGUI.hpp"

LRESULT CALLBACK HookedWndProc(HWND window, UINT message, WPARAM wparam, LPARAM lparam)
{{
  if (message == WM_MOUSEWHEEL)
    FGUI::INPUT.AddWheel(GET_WHEEL_DELTA_WPARAM(wparam));

  return CallWindowProcW(originalWndProc, window, message, wparam, lparam);
}}

HRESULT STDMETHODCALLTYPE HookedPresent(IDXGISwapChain *swap, UINT sync, UINT flags)
{{
  if (!ready)
  {{
    FGUI::RENDER.Initialize(960, 640, L"FGUI");
    ready = true;
  }}

  FGUI::RENDER.BeginFrame(FGUI::CONFIG.m_clrBackground);
  menu->Render();
  FGUI::RENDER.EndFrame();
  return originalPresent(swap, sync, flags);
}}
```

<h4>Backdrop blur:</h4>

`BeginFrame` screenshots the frame behind FGUI several times a second, keeps it in memory, and draws it under the widgets. The window and group boxes blur that image. You do not pass a picture. Use a borderless game. Exclusive fullscreen does not capture, so the blur stays empty there.

The moving square in `examples/d3d12_demo.cpp` is only there so the preview has something behind the menu. It is not part of the library. On a game, the captured frame is the game.

***

### What's next?
Read the {L('Builder-Pattern')} page, then walk through the widgets in the sidebar.
"""

PAGES["Builder-Pattern"] = f"""# Builder Pattern

<h4>Introduction:</h4>

`FGUI::CBuilder` chains setup calls. Pick a widget with `Widget()`, configure it, then `SpawnIn()` on a container.

<h4>Functions:</h4>

* `Widget`, `Title`, `Position`, `Size`, `Font`, `Tooltip`, `Flag`, `Flow`, `ScrollBar`, `Medium`, `Animation`
* `Color`, `Pixelation`, `Key`, `Text`, `Index`, `Value`, `Prefix`, `State`, `Range`, `Length`
* `Entry`, `Entries`, `Tab`, `Tabs`, `Style`, `Callback`, `HREF`
* `SpawnIn`

Each name above has a wiki page under **Functions** in the sidebar.

<h4>Example:</h4>

```cpp
FGUI::CBuilder ui;
ui.Widget(check).Title("Team check").State(true).SpawnIn(group, false);
ui.Widget(slider).Title("FOV").Range(0.f, 180.f).Value(90.f).Prefix("deg").SpawnIn(group, false);
```

***

### What's next?
Continue with the {L('Button')} widget.
"""

PAGES["Color-Scheme"] = f"""# Color Scheme

<h4>Introduction:</h4>

Colors live in `FGUI/config.hpp` as public fields on `FGUI::CConfig`. The global `FGUI::CONFIG` object is editable at runtime.

<h4>Fields:</h4>

* `m_clrAccent`: highlights, thumbs, selections
* `m_clrBackground`: `BeginFrame` clear color
* `m_clrWindow`, `m_clrGroup`: frosted panels (alpha controls blur strength)
* `m_clrSurface`, `m_clrField`, `m_clrButton`, `m_clrButtonHovered`
* `m_clrBorder`, `m_clrHairline`, `m_clrText`, `m_clrTextMuted`, `m_clrTrack`, `m_clrOverlay`

<h4>Example:</h4>

```cpp
FGUI::CONFIG.m_clrAccent = {{106, 160, 246}};
FGUI::CONFIG.m_clrWindow = {{35, 35, 35}};
FGUI::RENDER.BeginFrame(FGUI::CONFIG.m_clrBackground);
```

You do not need a custom `theme.hpp` for normal projects.

***

### What's next?
See {L('Animation')}.
"""

PAGES["Animation"] = f"""# Animation

<h4>Introduction:</h4>

`FGUI::ANIM` is a `FGUI::CAnimation` instance. It stores shared timing for fades, scroll easing, and slides. Each widget still chooses its own motion flags through `CWidgets::SetAnimationType`.

<h4>Functions:</h4>

* `SetSpeed`, `GetSpeed`, `SetEase`, `GetEase`

`CWidgets::SetAnimationSpeed` and `CWidgets::SetAnimationEase` forward to this object. The builder `Animation()` call does the same before it sets the widget type.

```cpp
FGUI::ANIM.SetSpeed(180);
FGUI::ANIM.SetEase(true);
```

See the **Animation** section in the sidebar for each function.

***

### What's next?
See {L('Renderer')}.
"""

PAGES["Renderer"] = f"""# Renderer

<h4>Introduction:</h4>

`FGUI::RENDER` is a `FGUI::CRenderer` instance. It owns the swap chain when you call `Initialize(width, height, title)` or attaches to your `HWND`.

<h4>Lifecycle</h4>

* `Initialize(HWND)` / `Initialize(int, int, const wchar_t*)`
* `Shutdown()`, `Resize`, `PumpMessages`, `BeginFrame`, `EndFrame`
* `Window()`, `SetBackdrop(HWND)` for blur sampling
* `PushClip` / `PopClip`

<h4>Drawing</h4>

* `Rectangle`, `Outline`, `Gradient`, `Line`, `Text`
* `RoundedRectangle`, `RoundedGradient`
* `BlurredRectangle`, `RoundedBlurredRectangle`
* `CreateFont`, `BoldFont`, `GetTextSize`, `GetScreenSize`

Custom drawing should stay inside widget `Geometry()` overrides.

***

### What's next?
See {L('Win32-Input')}.
"""

PAGES["Win32-Input"] = f"""# Win32 Input

<h4>Introduction:</h4>

`FGUI::INPUT` samples keyboard and mouse once per frame via `PullInput()`.

<h4>Functions:</h4>

* `Attach(HWND)`
* `PullInput()`
* `IsKeyHeld`, `IsKeyPressed`, `IsKeyReleased`
* `GetCursorPos`, `GetCursorPosDelta`, `IsCursorInArea`
* `AddWheel`, `GetWheelDelta`, `ConsumeWheel`

Call `PullInput()` before `CContainer::Render()`. Forward `WM_MOUSEWHEEL` into `AddWheel` when you hook an external game window.

***

### What's next?
See {L('Overlay')}.
"""

PAGES["Overlay"] = f"""# Overlay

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
{{
  FGUI::RENDER.BeginFrame(FGUI::CONFIG.m_clrBackground);
  window->Render();
  FGUI::RENDER.EndFrame();
}}
FGUI::OVERLAY.Release();
```

***

### What's next?
Return to {L('Home')}.
"""

PAGES["Definitions"] = f"""# Definitions

<h4>Structs:</h4>

* `FGUI::POINT`: `m_iX`, `m_iY`
* `FGUI::DIMENSION`: `m_iWidth`, `m_iHeight`
* `FGUI::AREA`: `m_iLeft`, `m_iTop`, `m_iRight`, `m_iBottom`
* `FGUI::COLOR`: `m_ucRed`, `m_ucGreen`, `m_ucBlue`, `m_ucAlpha`
* `FGUI::RANGE`: `m_flMin`, `m_flMax`

<h4>Enums:</h4>

* `WIDGET_TYPE`, `WIDGET_FLAG`, `WIDGET_STATUS`
* `LAYOUT_FLOW`: vertical stack vs horizontal wrap
* `ANIMATION`: `FADE`, `SCROLL`, `SLIDE`, combinable with `|`
* `LABEL_STYLE`, `TEXTBOX_STYLE`, `TAB_STYLE`, `KEY_BINDER_STYLE`

Headers live in `FGUI/internal/definitions.hpp`.

***

### What's next?
See {L('First-Steps')}.
"""

PAGES["_Footer"] = "[FGUI on GitHub](https://github.com/otvv/fgui) | [Issues](https://github.com/otvv/fgui/issues)"


def main() -> None:
    remove = {
        "Aliases.md",
        "Under-Construction.md",
    }
    for name in remove:
        path = ROOT / name
        if path.exists():
            path.unlink()

    # Map internal keys to filenames
    file_key = {
        "WidgetInput": "Input",
        "WidgetTooltip": "Tooltip",
        "Win32-Input": "Win32-Input",
        "Color-Scheme": "Color-Scheme",
        "Builder-Pattern": "Builder-Pattern",
        "First-Steps": "First-Steps",
    }

    slug_keys = {file_key.get(k, k) for k in PAGES if not k.startswith("_")}
    sidebar = build_sidebar(slug_keys)
    PAGES["_Sidebar"] = sidebar

    for key, content in PAGES.items():
        fname = file_key.get(key, key) + ".md"
        (ROOT / fname).write_text(content, encoding="utf-8", newline="\n")

    print(f"Wrote {len(PAGES)} pages to {ROOT}")


if __name__ == "__main__":
    main()