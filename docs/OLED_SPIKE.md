# Nord Recharged OLED — spike

**Status:** prototype on branch `spike/nord-oled`. Not merged, not released.

![Nord Recharged OLED preview](oled/oled-preview.svg)

The preview is a mockup of the palette and editor chrome, not a screenshot from
the IDE.

## What this spike proves

- A seventh theme can live alongside the six existing themes.
- The validator can handle a dark-only theme without dark/light pairing.
- The full contract still holds: **649 attributes**, **638 UI keys**, and
  **27 icon keys** per theme.
- UI contrast checks now cover **434 pairs** across seven themes.
- The plugin builds and verifies against IntelliJ 2023.3, 2024.3, 2025.3, and
  2026.3.

## Design

| Element | Color |
|---|---|
| Editor background | `#000000` |
| Panel / chrome | `#0A0A0A` |
| Elevated surface | `#141414` |
| Border | `#2A2A2A` |
| Selection | `#1E2A38` |
| Primary text | `#D8DEE9` |
| Comment | `#7A8799` |
| Nord accents | `#88C0D0`, `#81A1C1`, `#8FBCBB`, `#A3BE8C`, `#B48EAD` |

Pure black is used for the editor. Panels and popups use near-black shades so
selection, borders, and elevated surfaces remain visible. Console black and gray
outputs were preserved at readable values.

## Files touched in the spike

- `resources/colors/nord-recharged-oled.xml`
- `resources/theme/nord-recharged-oled.theme.json`
- `resources/META-INF/plugin.xml` and `META-INF/plugin.xml` — seventh provider
- `scripts/validate_themes.py` — solo-theme support and expected count 7
- `docs/oled/oled-preview.svg` and this document

The six existing themes are unchanged.

## Validation

```text
Nord OLED XML: 649 attributes, solo theme OK
Nord OLED JSON: 665 UI/icon keys, solo theme OK
Global XML: 649 attributes, order and baseAttributes identical
Global icons: 27 keys, identical across 7 themes
UI top-level keys: 273 keys, identical across 7 themes
UI nested keys: 638 keys, identical across 7 themes
UI contrast: 434 foreground/background pairs checked
Theme providers: 7
All theme checks passed.
```

Build and verification:

```text
./gradlew clean build
./gradlew verifyPlugin -PplatformVersion=2023.3
./gradlew verifyPlugin -PplatformVersion=2024.3
./gradlew verifyPlugin -PplatformVersion=2025.3
./gradlew verifyPlugin -PplatformVersion=2026.3
```

Local artifact:

```text
build/distributions/NordRecharged-1.9.0-oled-spike.zip
SHA-256: 2c6f9b24913ef498046bfd082d12378ec7c8e88baa484be8093b1d78ddcd9caf
```

The artifact keeps the 1.9.0 version because this is a spike, not a release.

## Before committing this to 2.0

- Capture real screenshots in IntelliJ on macOS, Windows, and Linux.
- QA terminal, console, diff, debugger, VCS log, and recent-project gradients.
- Review file colors and disabled states on pure black.
- Decide whether OLED belongs in the main plugin or a separate plugin.
- Choose the version boundary: **1.10.0** (minor feature) or **2.0.0**
  (product milestone paired with the Gradle 2.x migration).
- Update README, README.es, CHANGELOG, plugin description, and Marketplace
  screenshots only when the theme is approved for release.
