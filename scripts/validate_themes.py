#!/usr/bin/env python3
"""Validate theme structure, color references, contrast and release metadata."""
from __future__ import annotations

import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Iterable

ROOT = Path(__file__).resolve().parents[1]
COLORS_DIR = ROOT / "resources" / "colors"
THEMES_DIR = ROOT / "resources" / "theme"
PLUGIN_XML = ROOT / "resources" / "META-INF" / "plugin.xml"

errors: list[str] = []

DECORATIVE_PATTERNS = (
    "MARKER", "COVERAGE", "FENCE", "HRULE", "TABLE_SEPARATOR",
    "OPERATION_SIGN", "BRACES", "BRACKETS", "PARENTHS", "COMMA",
    "SEMICOLON", "DOT", "WHITESPACE", "LINE_NUMBER", "TEARLINE",
    "FOLDED_TEXT_BORDER", "CARET", "CONSOLE_BLACK_OUTPUT",
    "EXCLUDED_FROM_COMPILE", "NOT_USED_ELEMENT_ATTRIBUTES",
    "LOG_EXPIRED_ENTRY", "INACTIVE_HYPERLINK", "Unresolved reference access",
    "OC.CONDITIONALLY_NOT_COMPILED", "org.rust.CFG_DISABLED_CODE",
    "CONSOLE_DARKGRAY_OUTPUT", "CONSOLE_GRAY_OUTPUT",
)

COMMON_COLORS = [
    "bgPrimary", "bgSecondary", "bgTertiary", "bgPopup", "bgDark", "bgHover",
    "bgSelected", "headerBlue", "fgPrimary", "fgSecondary", "fgBright",
    "fgDisabled", "accentPrimary", "accentSecondary", "borderPrimary",
    "borderSecondary", "error", "warning", "info", "success", "modified",
    "transparent", "inputBackground",
]

REQUIRED_ATTRIBUTES = (
    "MARKDOWN_TEXT", "SQL_KEYWORD", "JSON.PROPERTY_KEY", "YAML_SCALAR_KEY",
    "DOC_CODE_BLOCK", "DOC_CODE_INLINE", "DOC_TIPS_SHORTCUT",
    "INLAY_TEXT_WITHOUT_BACKGROUND", "INLAY_BUTTON_DEFAULT",
    "INLAY_BUTTON_FOCUSED", "INLAY_BUTTON_HOVERED", "MATCHED_TAG_NAME",
    "JS.JSX_CLIENT_COMPONENT", "QUTE_BACKGROUND", "GO_LOCAL_CONSTANT",
    "GO_PACKAGE_EXPORTED_CONSTANT", "GO_PACKAGE_LOCAL_CONSTANT",
    "GHERKIN_PYSTRING", "GROOVY_KEYWORD", "INSTANCE_FIELD_ATTRIBUTES",
    "STATIC_FIELD_ATTRIBUTES", "CUSTOM_NUMBER_ATTRIBUTES",
)

# Foreground/background pairs that must remain readable in the UI.
# Disabled and decorative states are intentionally excluded.
UI_CONTRAST_PAIRS = [
    ("*.foreground", "*.background", "base text", 4.5),
    ("Button.foreground", "Button.background", "button", 4.5),
    ("Button.default.foreground", "Button.default.background", "default button", 4.5),
    ("Menu.foreground", "Menu.background", "menu", 4.5),
    ("MenuItem.foreground", "MenuItem.background", "menu item", 4.5),
    ("Popup.foreground", "Popup.background", "popup", 4.5),
    ("ToolTip.foreground", "ToolTip.background", "tooltip", 4.5),
    ("Notification.foreground", "Notification.background", "notification", 4.5),
    ("Notification.Button.foreground", "Notification.Button.background", "notification button", 4.5),
    ("Notification.MoreButton.foreground", "Notification.MoreButton.background", "notification more", 4.5),
    ("Notification.linkForeground", "Notification.background", "notification link", 4.5),
    ("StatusBar.foreground", "StatusBar.background", "status bar", 4.5),
    ("StatusBar.Widget.foreground", "StatusBar.background", "status widget", 4.5),
    ("StatusBar.Breadcrumbs.foreground", "StatusBar.background", "breadcrumbs", 4.5),
    ("StatusBar.Breadcrumbs.hoverForeground", "StatusBar.Breadcrumbs.hoverBackground", "breadcrumbs hover", 4.5),
    ("TextField.foreground", "TextField.background", "text field", 4.5),
    ("TextArea.foreground", "TextArea.background", "text area", 4.5),
    ("List.foreground", "List.background", "list", 4.5),
    ("Tree.foreground", "Tree.background", "tree", 4.5),
    ("Table.foreground", "Table.background", "table", 4.5),
    ("CompletionPopup.foreground", "CompletionPopup.background", "completion popup", 4.5),
    ("CompletionPopup.Advertiser.foreground", "CompletionPopup.Advertiser.background", "completion advertiser", 3.0),
    ("SearchEverywhere.foreground", "SearchEverywhere.background", "search everywhere", 4.5),
    ("SearchEverywhere.Advertiser.foreground", "SearchEverywhere.Advertiser.background", "search advertiser", 3.0),
    ("SearchEverywhere.SearchField.infoForeground", "SearchEverywhere.SearchField.background", "search info", 3.0),
    ("GotItTooltip.foreground", "GotItTooltip.background", "got it tooltip", 4.5),
    ("GotItTooltip.Header.foreground", "GotItTooltip.background", "got it header", 4.5),
    ("GotItTooltip.codeForeground", "GotItTooltip.codeBackground", "got it code", 4.5),
    ("GotItTooltip.Button.foreground", "GotItTooltip.Button.contrastBackground", "got it button", 4.5),
    ("GotItTooltip.linkForeground", "GotItTooltip.background", "got it link", 4.5),
    ("Editor.ToolTip.foreground", "Editor.ToolTip.background", "editor tooltip", 4.5),
    ("Editor.ToolTip.foreground", "Editor.ToolTip.errorBackground", "editor tooltip error", 4.5),
    ("Editor.ToolTip.foreground", "Editor.ToolTip.warningBackground", "editor tooltip warning", 4.5),
    ("Editor.ToolTip.foreground", "Editor.ToolTip.successBackground", "editor tooltip success", 4.5),
    ("ParameterInfo.foreground", "ParameterInfo.background", "parameter info", 4.5),
    ("ParameterInfo.currentParameterForeground", "ParameterInfo.currentOverloadBackground", "parameter current", 4.5),
    ("ParameterInfo.infoForeground", "ParameterInfo.background", "parameter info secondary", 3.0),
    ("MainWindow.Tab.foreground", "MainWindow.Tab.background", "main tab", 4.5),
    ("MainWindow.Tab.selectedForeground", "MainWindow.Tab.selectedBackground", "main tab selected", 4.5),
    ("MainWindow.Tab.hoverForeground", "MainWindow.Tab.hoverBackground", "main tab hover", 4.5),
    ("ValidationTooltip.errorForeground", "ValidationTooltip.errorBackground", "validation error", 4.5),
    ("ValidationTooltip.warningForeground", "ValidationTooltip.warningBackground", "validation warning", 4.5),
    ("Tooltip.foreground", "Tooltip.background", "tooltip learning base", 4.5),
    ("Tooltip.Learning.foreground", "Tooltip.Learning.background", "learning tooltip", 4.5),
    ("Tooltip.Learning.spanForeground", "Tooltip.Learning.spanBackground", "learning span", 4.5),
    ("Tooltip.Learning.linkForeground", "Tooltip.Learning.background", "learning link", 4.5),
    ("Tooltip.Learning.stepNumberForeground", "Tooltip.Learning.background", "learning step", 3.0),
    ("Tooltip.Learning.secondaryActionForeground", "Tooltip.Learning.background", "learning secondary", 3.0),
    ("Badge.blueForeground", "Badge.blueBackground", "badge blue", 4.5),
    ("Badge.greenForeground", "Badge.greenBackground", "badge green", 4.5),
    ("Badge.graySecondaryForeground", "Badge.graySecondaryBackground", "badge gray secondary", 3.0),
    ("Badge.blueSecondaryForeground", "Badge.blueSecondaryBackground", "badge blue secondary", 3.0),
    ("Badge.greenSecondaryForeground", "Badge.greenSecondaryBackground", "badge green secondary", 3.0),
    ("Badge.purpleSecondaryForeground", "Badge.purpleSecondaryBackground", "badge purple secondary", 3.0),
    ("Badge.greenOutlineForeground", "*.background", "badge green outline", 4.5),
    ("HelpBrowser.UserMessage.Snippet.MoreLines.foreground", "HelpBrowser.UserMessage.Snippet.MoreLines.background", "help user snippet", 3.0),
    ("HelpBrowser.HelpBrowserMessage.Snippet.MoreLines.foreground", "HelpBrowser.HelpBrowserMessage.Snippet.MoreLines.background", "help message snippet", 3.0),
    ("HelpBrowser.titleHighlightForeground", "*.background", "help title highlight", 4.5),
    ("VersionControl.Log.Commit.Reference.foreground", "*.background", "vcs reference", 3.0),
    ("Debugger.Variables.typeForeground", "*.background", "debugger type", 3.0),
    ("Debugger.Variables.collectingDataForeground", "*.background", "debugger collecting", 3.0),
    ("Debugger.Variables.evaluatingExpressionForeground", "*.background", "debugger evaluating", 3.0),
    ("SpeedSearch.foreground", "SpeedSearch.background", "speed search", 4.5),
    ("Link.activeForeground", "*.background", "link active", 4.5),
    ("Link.hoverForeground", "*.background", "link hover", 4.5),
    ("Link.pressedForeground", "*.background", "link pressed", 4.5),
    ("Link.visitedForeground", "*.background", "link visited", 4.5),
    ("Debugger.Variables.valueForeground", "*.background", "debugger value", 3.0),
    ("Debugger.Variables.modifyingValueForeground", "*.background", "debugger modifying", 3.0),
    ("Debugger.Variables.changedValueForeground", "*.background", "debugger changed", 3.0),
    ("Debugger.Variables.errorMessageForeground", "*.background", "debugger error message", 3.0),
    ("Debugger.Variables.exceptionForeground", "*.background", "debugger exception", 3.0),
    ("LiveTemplate.shortcutForeground", "*.background", "live template shortcut", 3.0),
    ("VersionControl.Merge.Status.NoConflicts.foreground", "*.background", "merge no conflicts", 3.0),
    ("Separator.foreground", "Separator.background", "separator", 1.1),
    ("ScrollBar.thumbColor", "ScrollBar.background", "scrollbar thumb", 2.0),
    ("ScrollBar.hoverThumbColor", "ScrollBar.background", "scrollbar hover thumb", 3.0),
    ("ScrollBar.Transparent.thumbColor", "ScrollBar.background", "scrollbar transparent thumb", 2.0),
    ("ScrollBar.Transparent.hoverThumbColor", "ScrollBar.background", "scrollbar transparent hover", 3.0),
    ("*.foreground", "FileColor.Blue", "file color blue", 4.5),
    ("*.foreground", "FileColor.Green", "file color green", 4.5),
    ("*.foreground", "FileColor.Orange", "file color orange", 4.5),
    ("*.foreground", "FileColor.Rose", "file color rose", 4.5),
    ("*.foreground", "FileColor.Violet", "file color violet", 4.5),
    ("*.foreground", "FileColor.Yellow", "file color yellow", 4.5),
]


def fail(message: str) -> None:
    errors.append(message)


def parse_xml(path: Path) -> ET.Element:
    try:
        return ET.parse(path).getroot()
    except ET.ParseError as exc:
        fail(f"{path.relative_to(ROOT)}: invalid XML: {exc}")
        return ET.Element("invalid")


def xml_attributes(root: ET.Element) -> list[ET.Element]:
    attrs = root.find("attributes")
    return list(attrs) if attrs is not None else []


def attr_options(option: ET.Element) -> dict[str, str]:
    values: dict[str, str] = {}
    value = option.find("value")
    if value is None:
        return values
    for item in value.findall("option"):
        name = item.get("name")
        if name is not None:
            values[name] = item.get("value", "")
    return values


def attr_by_name(root: ET.Element, name: str) -> ET.Element | None:
    for option in xml_attributes(root):
        if option.get("name") == name:
            return option
    return None


def color_options(root: ET.Element) -> dict[str, str]:
    colors = root.find("colors")
    return {o.get("name"): o.get("value", "") for o in colors} if colors is not None else {}


HEX_RE = re.compile(r"^[0-9a-fA-F]{6}([0-9a-fA-F]{2})?$")


def parse_color(value: str) -> tuple[int, int, int] | None:
    value = value.lstrip("#")
    if value == "0":
        return (0, 0, 0)
    if not HEX_RE.fullmatch(value):
        return None
    return tuple(int(value[i : i + 2], 16) for i in (0, 2, 4))  # type: ignore[return-value]


def luminance(rgb: tuple[int, int, int]) -> float:
    channels = []
    for channel in rgb:
        c = channel / 255
        channels.append(c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4)
    return 0.2126 * channels[0] + 0.7152 * channels[1] + 0.0722 * channels[2]


def contrast(fg: str, bg: str) -> float | None:
    a, b = parse_color(fg), parse_color(bg)
    if a is None or b is None:
        return None
    l1, l2 = luminance(a), luminance(b)
    return (max(l1, l2) + 0.05) / (min(l1, l2) + 0.05)


def check_contrast(theme: str, label: str, fg: str, bg: str, minimum: float) -> None:
    ratio = contrast(fg, bg)
    if ratio is None:
        fail(f"{theme}: cannot compute contrast for {label} ({fg} on {bg})")
    elif ratio < minimum:
        fail(f"{theme}: {label} contrast {ratio:.2f}:1 < {minimum:.2f}:1 ({fg} on {bg})")


def check_xml(path: Path) -> ET.Element | None:
    root = parse_xml(path)
    if root.tag == "invalid":
        return None
    theme = path.name
    scheme_name = root.get("name", "")
    if "-" in scheme_name or not scheme_name:
        fail(f"{theme}: scheme name should be human-readable, got {scheme_name!r}")
    attrs = xml_attributes(root)
    names = [o.get("name") for o in attrs]
    duplicates = sorted({n for n in names if names.count(n) > 1})
    if duplicates:
        fail(f"{theme}: duplicate attributes: {duplicates}")
    name_set = set(names)
    for option in attrs:
        base = option.get("baseAttributes")
        if base and base not in name_set:
            fail(f"{theme}: {option.get('name')} references missing baseAttributes={base}")
    for option in attrs:
        for key in ("FOREGROUND", "BACKGROUND", "EFFECT_COLOR", "ERROR_STRIPE_COLOR"):
            value = attr_options(option).get(key)
            if value and parse_color(value) is None:
                fail(f"{theme}: invalid {key} value {value!r} in {option.get('name')}")
    colors_element = root.find("colors")
    if colors_element is not None:
        for option in colors_element:
            value = option.get("value", "")
            if parse_color(value) is None:
                fail(f"{theme}: invalid color section value {value!r} in {option.get('name')}")
    return root


def flatten_keys(obj, prefix="") -> set[str]:
    keys: set[str] = set()
    if isinstance(obj, dict):
        for key, value in obj.items():
            path = f"{prefix}/{key}" if prefix else key
            keys.add(path)
            keys.update(flatten_keys(value, path))
    elif isinstance(obj, list):
        for index, value in enumerate(obj):
            keys.update(flatten_keys(value, f"{prefix}[{index}]"))
    return keys


def check_duplicate_ui_keys(path: Path, data: dict) -> None:
    seen: dict[str, object] = {}

    def walk(obj, prefix: str = "") -> None:
        if not isinstance(obj, dict):
            return
        for key, value in obj.items():
            key_path = f"{prefix}.{key}" if prefix else key
            if isinstance(value, dict):
                walk(value, key_path)
            elif key_path in seen:
                fail(
                    f"{path.name}: duplicate UI key {key_path!r}: "
                    f"{seen[key_path]!r} vs {value!r}"
                )
            else:
                seen[key_path] = value

    walk(data.get("ui", {}))


def check_border_visibility(path: Path, data: dict) -> None:
    colors = data.get("colors", {})
    bg_raw = colors.get("bgPrimary")
    if not isinstance(bg_raw, str):
        return
    bg = resolve_ui_color(colors, bg_raw)
    if not bg:
        return
    for key in ("borderPrimary", "borderSecondary"):
        raw = colors.get(key)
        if not isinstance(raw, str):
            continue
        fg = resolve_ui_color(colors, raw)
        if not fg:
            continue
        ratio = contrast(fg, bg)
        if ratio is not None and ratio < 1.10:
            fail(f"{path.name}: {key} contrast {ratio:.2f}:1 < 1.10:1 ({fg} on {bg})")


def check_project_gradients(path: Path, data: dict) -> None:
    ui = data.get("ui", {})
    gradients = ui.get("ProjectGradients")
    if not isinstance(gradients, dict):
        fail(f"{path.name}: missing ProjectGradients")
        return

    groups = [f"Group{i}" for i in range(1, 10)]
    if set(gradients) != set(groups):
        fail(f"{path.name}: ProjectGradients groups differ: {sorted(gradients)}")
        return

    for group_name in groups:
        group = gradients[group_name]
        if not isinstance(group, dict) or set(group) != {
            "DiagonalGradient", "RadialGradient", "HorizontalGradient", "VerticalGradient"
        }:
            fail(f"{path.name}: {group_name} has an unexpected gradient shape")
            continue
        diagonal = group["DiagonalGradient"]
        expected_diagonal = {
            "Color1", "Color2", "Color3", "Color4",
            "Fraction1", "Fraction2", "Fraction3", "Fraction4",
        }
        if not isinstance(diagonal, dict) or set(diagonal) != expected_diagonal:
            fail(f"{path.name}: {group_name}.DiagonalGradient has an unexpected shape")
            continue
        fractions = [diagonal.get(f"Fraction{i}") for i in range(1, 5)]
        if fractions != [0.0, 0.13, 0.3, 1.0]:
            fail(f"{path.name}: {group_name}.DiagonalGradient fractions are {fractions}")
        for subtype in ("RadialGradient", "HorizontalGradient", "VerticalGradient"):
            sub = group[subtype]
            if not isinstance(sub, dict) or set(sub) != {"Color1", "Color2"}:
                fail(f"{path.name}: {group_name}.{subtype} has an unexpected shape")

    colors = data.get("colors", {})
    expected_colors = {
        f"grad-g{i}-{suffix}"
        for i in range(1, 10)
        for suffix in ("a1", "a1-secondary", "a1-transparent", "a2", "bg")
    } | {"grad-hor-left", "grad-hor-right", "grad-ver-top", "grad-ver-bottom"}
    actual_colors = {key for key in colors if key.startswith("grad-")}
    if actual_colors != expected_colors:
        fail(
            f"{path.name}: gradient colors differ: "
            f"missing={sorted(expected_colors - actual_colors)}, "
            f"extra={sorted(actual_colors - expected_colors)}"
        )
    color_pattern = re.compile(r"^#(?:[0-9a-fA-F]{6}|[0-9a-fA-F]{8})$")
    for key in sorted(expected_colors):
        value = colors.get(key)
        if not isinstance(value, str) or not color_pattern.fullmatch(value):
            fail(f"{path.name}: gradient color {key!r} is not a valid hex value: {value!r}")


def check_json(path: Path, color_files: set[str]) -> dict | None:
    theme = path.name
    try:
        data = json.loads(path.read_text())
    except json.JSONDecodeError as exc:
        fail(f"{theme}: invalid JSON: {exc}")
        return None
    for key in ("name", "author", "dark", "editorScheme", "parentTheme", "colors", "ui"):
        if key not in data:
            fail(f"{theme}: missing top-level key {key}")
    scheme = data.get("editorScheme", "")
    if scheme:
        scheme_path = ROOT / "resources" / scheme.lstrip("/")
        if not scheme_path.exists():
            fail(f"{theme}: editorScheme does not exist: {scheme}")
        elif scheme_path.name not in color_files:
            fail(f"{theme}: editorScheme {scheme_path.name} is not a registered color file")
    colors = set(data.get("colors", {}))
    for key in COMMON_COLORS:
        if key not in colors:
            fail(f"{theme}: missing common semantic color {key}")
    refs: set[str] = set()

    def walk(obj):
        if isinstance(obj, dict):
            for value in obj.values():
                walk(value)
        elif isinstance(obj, list):
            for value in obj:
                walk(value)
        elif isinstance(obj, str) and not obj.startswith("#"):
            if re.fullmatch(r"[-0-9][0-9,.\-]*", obj):
                return
            refs.add(obj)

    walk(data.get("ui", {}))
    walk(data.get("icons", {}))
    for ref in sorted(refs):
        if ref not in colors:
            fail(f"{theme}: unresolved color reference {ref!r}")
    check_duplicate_ui_keys(path, data)
    check_border_visibility(path, data)
    check_project_gradients(path, data)
    return data


def attr_signature(root: ET.Element) -> list[tuple[str, str | None, tuple[tuple[str, str], ...]]]:
    signature = []
    for option in xml_attributes(root):
        value_element = option.find("value")
        styles = tuple(
            (item.get("name"), item.get("value"))
            for item in (value_element if value_element is not None else [])
            if item.get("name") in ("FONT_TYPE", "EFFECT_TYPE")
        )
        signature.append((option.get("name"), option.get("baseAttributes"), styles))
    return signature


def check_family_xml(label: str, dark_file: Path, light_file: Path) -> None:
    dark = check_xml(dark_file)
    light = check_xml(light_file)
    if dark is None or light is None:
        return
    dark_names = [o.get("name") for o in xml_attributes(dark)]
    light_names = [o.get("name") for o in xml_attributes(light)]
    if dark_names != light_names:
        fail(f"{label}: dark/light attribute order or names differ")
    if attr_signature(dark) != attr_signature(light):
        fail(f"{label}: dark/light baseAttributes or font/effect styles differ")
    for name in REQUIRED_ATTRIBUTES:
        if attr_by_name(dark, name) is None:
            fail(f"{label}: dark scheme is missing {name}")
        if attr_by_name(light, name) is None:
            fail(f"{label}: light scheme is missing {name}")
    print(f"  {label:8} XML: {len(dark_names)}/{len(light_names)} attributes, parity OK")


def check_family_json(label: str, dark_file: Path, light_file: Path, color_files: set[str]) -> None:
    dark = check_json(dark_file, color_files)
    light = check_json(light_file, color_files)
    if dark is None or light is None:
        return
    dark_keys = flatten_keys(dark.get("ui", {})) | flatten_keys(dark.get("icons", {}))
    light_keys = flatten_keys(light.get("ui", {})) | flatten_keys(light.get("icons", {}))
    if dark_keys != light_keys:
        fail(f"{label}: dark/light JSON UI or icon keys differ")
    print(f"  {label:8} JSON: {len(dark_keys)} UI/icon keys, parity OK")


def check_solo_xml(label: str, path: Path) -> None:
    root = check_xml(path)
    if root is None:
        return
    names = [option.get("name") for option in xml_attributes(root)]
    for name in REQUIRED_ATTRIBUTES:
        if attr_by_name(root, name) is None:
            fail(f"{label}: scheme is missing {name}")
    print(f"  {label:8} XML: {len(names)} attributes, solo theme OK")


def check_solo_json(label: str, path: Path, color_files: set[str]) -> None:
    data = check_json(path, color_files)
    if data is None:
        return
    keys = flatten_keys(data.get("ui", {})) | flatten_keys(data.get("icons", {}))
    print(f"  {label:8} JSON: {len(keys)} UI/icon keys, solo theme OK")


def check_global_xml_parity(color_files: list[Path]) -> None:
    sequences: list[tuple[str, list[tuple[str | None, str | None]]]] = []
    for path in color_files:
        root = parse_xml(path)
        if root.tag == "invalid":
            return
        sequences.append((
            path.name,
            [(option.get("name"), option.get("baseAttributes")) for option in xml_attributes(root)],
        ))
    if not sequences:
        return
    reference_name, reference = sequences[0]
    reference_names = [name for name, _ in reference]
    for name, sequence in sequences[1:]:
        names = [item for item, _ in sequence]
        if names != reference_names:
            fail(f"{name}: attribute order differs from {reference_name}")
            for index, (expected, actual) in enumerate(zip(reference_names, names)):
                if expected != actual:
                    fail(f"{name}: first attribute order difference at {index}: {expected!r} != {actual!r}")
                    break
        elif sequence != reference:
            for index, (expected, actual) in enumerate(zip(reference, sequence)):
                if expected != actual:
                    fail(f"{name}: baseAttributes differ at {expected[0]}: {expected[1]!r} != {actual[1]!r}")
                    break
    print(f"  Global XML: {len(reference_names)} attributes, order and baseAttributes identical")


def check_global_icon_parity(theme_files: list[Path]) -> None:
    icon_sets: list[tuple[str, set[str]]] = []
    for path in theme_files:
        try:
            data = json.loads(path.read_text())
        except json.JSONDecodeError:
            return
        icon_sets.append((path.name, flatten_keys(data.get("icons", {}))))
    if not icon_sets:
        return
    reference_name, reference = icon_sets[0]
    for name, keys in icon_sets[1:]:
        if keys != reference:
            missing = sorted(reference - keys)
            extra = sorted(keys - reference)
            fail(f"{name}: icon keys differ from {reference_name}: missing={missing}, extra={extra}")
    print(f"  Global icons: {len(reference)} keys, identical across {len(icon_sets)} themes")


def flatten_values(obj, prefix: str = "") -> dict[str, object]:
    values: dict[str, object] = {}
    if isinstance(obj, dict):
        for key, value in obj.items():
            path = f"{prefix}.{key}" if prefix else key
            values[path] = value
            if isinstance(value, dict):
                values.update(flatten_values(value, path))
    elif isinstance(obj, list):
        for index, value in enumerate(obj):
            values[f"{prefix}[{index}]"] = value
            if isinstance(value, dict):
                values.update(flatten_values(value, f"{prefix}[{index}]"))
    return values


def resolve_ui_color(colors: dict, value: str, seen: set[str] | None = None) -> str | None:
    seen = seen or set()
    if value in seen:
        return None
    seen.add(value)
    if value.startswith("#"):
        return value
    referenced = colors.get(value)
    if not isinstance(referenced, str):
        return None
    return resolve_ui_color(colors, referenced, seen)


def ui_contrast_rows(path: Path) -> list[tuple[float, str, str, str, float]]:
    try:
        data = json.loads(path.read_text())
    except json.JSONDecodeError:
        return []
    ui = flatten_values(data.get("ui", {}))
    colors = data.get("colors", {})
    rows: list[tuple[float, str, str, str, float]] = []
    for fg_key, bg_key, label, minimum in UI_CONTRAST_PAIRS:
        fg_raw = ui.get(fg_key)
        bg_raw = ui.get(bg_key)
        if not isinstance(fg_raw, str) or not isinstance(bg_raw, str):
            continue
        fg = resolve_ui_color(colors, fg_raw)
        bg = resolve_ui_color(colors, bg_raw)
        if not fg or not bg:
            continue
        fg_hex = fg.lstrip("#").lower()
        bg_hex = bg.lstrip("#").lower()
        if len(fg_hex) == 8 and fg_hex[6:] != "ff":
            continue
        if len(bg_hex) == 8 and bg_hex[6:] != "ff":
            continue
        ratio = contrast(fg, bg)
        if ratio is None:
            continue
        rows.append((ratio, label, fg, bg, minimum))
    return rows


def selection_contrast_rows(path: Path) -> list[tuple[float, str, str, str, float]]:
    try:
        data = json.loads(path.read_text())
    except json.JSONDecodeError:
        return []
    ui = flatten_values(data.get("ui", {}))
    colors = data.get("colors", {})
    rows: list[tuple[float, str, str, str, float]] = []
    for key, bg_raw in ui.items():
        if not key.endswith(".selectionBackground"):
            continue
        prefix = key[: -len("selectionBackground")]
        fg_raw = (
            ui.get(f"{prefix}selectionForeground")
            or ui.get("*.selectionForeground")
            or ui.get("*.foreground")
        )
        if not isinstance(fg_raw, str) or not isinstance(bg_raw, str):
            continue
        fg = resolve_ui_color(colors, fg_raw)
        bg = resolve_ui_color(colors, bg_raw)
        if not fg or not bg:
            continue
        fg_hex = fg.lstrip("#").lower()
        bg_hex = bg.lstrip("#").lower()
        if len(fg_hex) == 8 and fg_hex[6:] != "ff":
            continue
        if len(bg_hex) == 8 and bg_hex[6:] != "ff":
            continue
        ratio = contrast(fg, bg)
        if ratio is None:
            continue
        rows.append((ratio, f"selection {prefix.rstrip('.')}", fg, bg, 4.5))
    return rows


def gradient_contrast_rows(path: Path) -> list[tuple[float, str, str, str, float]]:
    try:
        data = json.loads(path.read_text())
    except json.JSONDecodeError:
        return []
    ui = flatten_values(data.get("ui", {}))
    colors = data.get("colors", {})
    fg_raw = ui.get("*.foreground") or colors.get("fgPrimary")
    if not isinstance(fg_raw, str):
        return []
    fg = resolve_ui_color(colors, fg_raw)
    if not fg:
        return []
    rows: list[tuple[float, str, str, str, float]] = []
    for group in range(1, 10):
        for key in (
            "DiagonalGradient.Color4",
            "HorizontalGradient.Color1",
            "HorizontalGradient.Color2",
            "VerticalGradient.Color1",
            "VerticalGradient.Color2",
        ):
            raw = ui.get(f"ProjectGradients.Group{group}.{key}")
            if not isinstance(raw, str):
                continue
            bg = resolve_ui_color(colors, raw)
            if not bg:
                continue
            ratio = contrast(fg, bg)
            if ratio is None:
                continue
            rows.append((ratio, f"gradient group {group} {key}", fg, bg, 4.5))
    return rows


def check_ui_contrast(path: Path) -> int:
    rows = ui_contrast_rows(path) + selection_contrast_rows(path) + gradient_contrast_rows(path)
    for ratio, label, fg, bg, minimum in rows:
        if ratio < minimum:
            fail(f"{path.stem}: UI {label} contrast {ratio:.2f}:1 < {minimum:.2f}:1 ({fg} on {bg})")
    return len(rows)


def check_contrast_for_theme(path: Path) -> None:
    root = parse_xml(path)
    if root.tag == "invalid":
        return
    label = path.stem
    text_option = attr_by_name(root, "TEXT")
    text = attr_options(text_option) if text_option is not None else {}
    bg = text.get("BACKGROUND")
    fg = text.get("FOREGROUND")
    if not bg or not fg:
        fail(f"{label}: TEXT foreground/background missing")
        return
    check_contrast(label, "TEXT", fg, bg, 7.0)
    for name in ("DEFAULT_KEYWORD", "DEFAULT_STRING", "DEFAULT_NUMBER", "DEFAULT_CLASS_NAME", "DEFAULT_FUNCTION_CALL"):
        option = attr_by_name(root, name)
        value = attr_options(option).get("FOREGROUND") if option is not None else None
        if value:
            check_contrast(label, name, value, bg, 4.5)
    comment = attr_by_name(root, "DEFAULT_LINE_COMMENT")
    comment_fg = attr_options(comment).get("FOREGROUND") if comment is not None else None
    if comment_fg:
        check_contrast(label, "DEFAULT_LINE_COMMENT", comment_fg, bg, 3.5)
    for name in ("INLAY_DEFAULT", "INLINE_PARAMETER_HINT"):
        option = attr_by_name(root, name)
        values = attr_options(option) if option is not None else {}
        if values.get("FOREGROUND") and values.get("BACKGROUND"):
            check_contrast(label, name, values["FOREGROUND"], values["BACKGROUND"], 4.0)
    # All non-decorative text must stay above 3:1. Key roles are checked at 4.5:1 above.
    for option in xml_attributes(root):
        name = option.get("name", "")
        if any(pattern in name for pattern in DECORATIVE_PATTERNS):
            continue
        values = attr_options(option)
        fg = values.get("FOREGROUND")
        attr_bg = values.get("BACKGROUND", fg and bg)
        if fg and attr_bg:
            check_contrast(label, f"text:{name}", fg, attr_bg, 3.0)
    # Decorative exclusions above are broad; these specific roles are meaningful.
    for name in ("LINE_NONE_COVERAGE", "LINE_FULL_COVERAGE", "LINE_PARTIAL_COVERAGE"):
        option = attr_by_name(root, name)
        fg = attr_options(option).get("FOREGROUND") if option is not None else None
        if fg:
            check_contrast(label, name, fg, bg, 3.0)
    fence = attr_by_name(root, "MARKDOWN_CODE_FENCE")
    fence_values = attr_options(fence) if fence is not None else {}
    fence_fg = fence_values.get("FOREGROUND")
    fence_bg = fence_values.get("BACKGROUND", bg)
    if fence_fg and fence_bg:
        check_contrast(label, "MARKDOWN_CODE_FENCE", fence_fg, fence_bg, 3.0)
    colors = color_options(root)
    if colors.get("SELECTION_FOREGROUND") and colors.get("SELECTION_BACKGROUND"):
        check_contrast(label, "selection", colors["SELECTION_FOREGROUND"], colors["SELECTION_BACKGROUND"], 4.5)


def generate_contrast_report() -> Path:
    report_dir = ROOT / "build" / "reports"
    report_dir.mkdir(parents=True, exist_ok=True)
    report = report_dir / "theme-contrast.md"
    lines = ["# Theme contrast report", "", "Generated by `scripts/validate_themes.py`.", ""]
    for path in sorted(COLORS_DIR.glob("*.xml")):
        root = parse_xml(path)
        if root.tag == "invalid":
            continue
        text_option = attr_by_name(root, "TEXT")
        text = attr_options(text_option) if text_option is not None else {}
        editor_bg = text.get("BACKGROUND", "2e3440")
        rows = []
        for option in xml_attributes(root):
            values = attr_options(option)
            fg = values.get("FOREGROUND")
            bg = values.get("BACKGROUND", editor_bg)
            if not fg or not bg:
                continue
            ratio = contrast(fg, bg)
            if ratio is None:
                continue
            rows.append((ratio, option.get("name", ""), fg, bg))
        passed = sum(1 for ratio, *_ in rows if ratio >= 4.5)
        review = sum(1 for ratio, *_ in rows if 3.0 <= ratio < 4.5)
        low = sum(1 for ratio, *_ in rows if ratio < 3.0)
        lines.extend([
            f"## {path.stem}",
            "",
            f"- Text attributes: **{len(rows)}**",
            f"- Pass >= 4.5:1: **{passed}**",
            f"- Review 3.0-4.5:1: **{review}**",
            f"- Low < 3.0:1: **{low}**",
            "",
        ])
        below = sorted((row for row in rows if row[0] < 4.5), key=lambda row: row[0])
        if below:
            lines.extend([
                "| Ratio | Attribute | Foreground | Background |",
                "|---:|---|---|---|",
            ])
            for ratio, name, fg, bg in below:
                lines.append(f"| {ratio:.2f}:1 | `{name}` | `{fg}` | `{bg}` |")
            lines.append("")
        ui_rows = ui_contrast_rows(path)
        if ui_rows:
            ui_failed = [row for row in ui_rows if row[0] < row[4]]
            lines.extend([
                "### UI text contrast",
                "",
                f"- Pairs checked: **{len(ui_rows)}**",
                f"- Pass: **{len(ui_rows) - len(ui_failed)}**",
                f"- Fail: **{len(ui_failed)}**",
                "",
            ])
            if ui_failed:
                lines.extend([
                    "| Ratio | Minimum | Pair | Foreground | Background |",
                    "|---:|---:|---|---|---|",
                ])
                for ratio, label, fg, bg, minimum in sorted(ui_failed):
                    lines.append(f"| {ratio:.2f}:1 | {minimum:.1f}:1 | {label} | `{fg}` | `{bg}` |")
                lines.append("")
    report.write_text("\n".join(lines) + "\n")
    return report


def check_release_metadata(theme_files: list[Path]) -> None:
    build = (ROOT / "build.gradle.kts").read_text()
    build_version = re.search(r'version\s*=\s*"([^"]+)"', build)
    plugin_text = PLUGIN_XML.read_text()
    plugin_version = re.search(r"<version>([^<]+)</version>", plugin_text)
    readme = (ROOT / "README.md").read_text()
    readme_version = re.search(r"version-([0-9]+\.[0-9]+\.[0-9]+)-", readme)
    readme_zip = re.search(r"NordRecharged-([0-9]+\.[0-9]+\.[0-9]+)\.zip", readme)
    changelog = (ROOT / "CHANGELOG.md").read_text()
    changelog_version = re.search(r"##\s*\[([0-9]+\.[0-9]+\.[0-9]+)\]", changelog)
    versions = {
        "build.gradle.kts": build_version.group(1) if build_version else None,
        "plugin.xml": plugin_version.group(1) if plugin_version else None,
        "README badge": readme_version.group(1) if readme_version else None,
        "README artifact": readme_zip.group(1) if readme_zip else None,
        "CHANGELOG": changelog_version.group(1) if changelog_version else None,
    }
    values = {v for v in versions.values() if v}
    if len(values) != 1 or any(v is None for v in versions.values()):
        fail(f"release versions are inconsistent: {versions}")
    else:
        print(f"  Release version: {values.pop()}")

    providers = [
        element
        for element in ET.parse(PLUGIN_XML).getroot().iter()
        if str(element.tag).endswith("themeProvider")
    ]
    if len(providers) != len(theme_files):
        fail(f"plugin.xml has {len(providers)} themeProvider entries for {len(theme_files)} theme files")
    for provider in providers:
        path = provider.get("path", "")
        resolved = ROOT / "resources" / path.lstrip("/")
        if not resolved.exists():
            fail(f"themeProvider path missing: {path}")
    print(f"  Theme providers: {len(providers)}")


def main() -> int:
    print("Validating themes...")
    color_files = sorted(COLORS_DIR.glob("*.xml"))
    theme_files = sorted(THEMES_DIR.glob("*.theme.json"))
    if len(color_files) != 7 or len(theme_files) != 7:
        fail(f"expected 7 XML schemes and 7 theme JSON files, got {len(color_files)} and {len(theme_files)}")
    color_names = {p.name for p in color_files}
    for path in color_files:
        check_contrast_for_theme(path)
    families = [
        ("Nord", COLORS_DIR / "nord-recharged-dark.xml", COLORS_DIR / "nord-recharged-light.xml",
         THEMES_DIR / "nord-recharged-dark.theme.json", THEMES_DIR / "nord-recharged-light.theme.json"),
        ("Nordic", COLORS_DIR / "nordic-recharged-dark.xml", COLORS_DIR / "nordic-recharged-light.xml",
         THEMES_DIR / "nordic-recharged-dark.theme.json", THEMES_DIR / "nordic-recharged-light.theme.json"),
        ("OneNord", COLORS_DIR / "onenord-dark-recharged.xml", COLORS_DIR / "onenord-light-recharged.xml",
         THEMES_DIR / "onenord-dark-recharged.theme.json", THEMES_DIR / "onenord-light-recharged.theme.json"),
    ]
    for label, dark_xml, light_xml, dark_json, light_json in families:
        check_family_xml(label, dark_xml, light_xml)
        check_family_json(label, dark_json, light_json, color_names)
    solo_families = [
        ("Nord OLED", COLORS_DIR / "nord-recharged-oled.xml",
         THEMES_DIR / "nord-recharged-oled.theme.json"),
    ]
    for label, xml_path, json_path in solo_families:
        check_solo_xml(label, xml_path)
        check_solo_json(label, json_path, color_names)
    check_global_xml_parity(color_files)
    check_global_icon_parity(theme_files)
    ui_sets = []
    flat_ui_sets = []
    for theme_file in theme_files:
        data = json.loads(theme_file.read_text())
        ui_sets.append((theme_file.name, set(data.get("ui", {}))))
        flat_ui_sets.append((theme_file.name, flatten_keys(data.get("ui", {}))))
    if ui_sets:
        reference_name, reference = ui_sets[0]
        for name, keys in ui_sets[1:]:
            if keys != reference:
                fail(f"{name}: top-level UI keys differ from {reference_name}: missing={sorted(reference - keys)}, extra={sorted(keys - reference)}")
        print(f"  UI top-level keys: {len(reference)} keys, identical across {len(ui_sets)} themes")
    if flat_ui_sets:
        reference_name, reference = flat_ui_sets[0]
        for name, keys in flat_ui_sets[1:]:
            if keys != reference:
                fail(f"{name}: nested UI keys differ from {reference_name}: missing={sorted(reference - keys)}, extra={sorted(keys - reference)}")
        print(f"  UI nested keys: {len(reference)} keys, identical across {len(flat_ui_sets)} themes")
    ui_checked = sum(check_ui_contrast(path) for path in theme_files)
    print(f"  UI contrast: {ui_checked} foreground/background pairs checked")
    report_path = generate_contrast_report()
    print(f"  Contrast report: {report_path.relative_to(ROOT)}")
    check_release_metadata(theme_files)
    if errors:
        print("\nFAILED:")
        for error in errors:
            print(f"  - {error}")
        return 1
    print("\nAll theme checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
