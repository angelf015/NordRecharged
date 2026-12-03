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
    required = ("MARKDOWN_TEXT", "SQL_KEYWORD", "JSON.PROPERTY_KEY", "YAML_SCALAR_KEY")
    for name in required:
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
    if len(color_files) != 6 or len(theme_files) != 6:
        fail(f"expected 6 XML schemes and 6 theme JSON files, got {len(color_files)} and {len(theme_files)}")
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
