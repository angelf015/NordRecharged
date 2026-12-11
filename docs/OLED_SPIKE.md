# Nord Recharged OLED — spike

**Status:** shipped in **2.0.0**; polished in **2.0.1** and **2.1.0**; gradient
prototype in **2.2.0**.

![Nord Recharged OLED preview](oled/oled-preview.svg)

The preview is a mockup of the palette and editor chrome, not a screenshot from
the IDE. The real IDE QA evidence is in [`oled/QA.md`](oled/QA.md).

## What this spike proves

- A seventh theme can live alongside the six existing themes.
- The validator can handle a dark-only theme without dark/light pairing.
- The full contract still holds: **649 attributes**, **803 flattened UI paths**,
  and **27 icon keys** per theme.
- UI contrast checks now cover **987 pairs** across seven themes.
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
- `scripts/capture-screenshots.sh` — OLED-only capture, platform selection, and
  a valid sandbox `jdk.table.xml`
- `docs/oled/oled-preview.svg`, `docs/oled/QA.md`, and the QA screenshots
- This document

The six existing themes keep their structure; 2.0.1 adjusted four file-color
values, 2.1.0 added the cross-theme contrast pass, and 2.2.0 adds the shared
ProjectGradients subsystem.

## Validation

```text
Nord OLED XML: 649 attributes, solo theme OK
Nord OLED JSON: 658 UI/icon keys, solo theme OK
Global XML: 649 attributes, order and baseAttributes identical
Global icons: 27 keys, identical across 7 themes
UI top-level keys: 272 keys, identical across 7 themes
UI nested keys: 803 keys, identical across 7 themes
UI contrast: 987 foreground/background pairs checked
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
(local spike build; rebuild after dependency updates)
```

The artifact keeps the 1.9.0 version because this is a spike, not a release.

## Real IDE QA

The visual pass on IntelliJ IDEA 2023.3 covers the editor, terminal ANSI colors,
diff viewer, Git log, Settings, and the welcome screen. See
[`oled/QA.md`](oled/QA.md) for the evidence and findings.

The 2.x migration resolved the previous `runIde` blocker. IntelliJ IDEA
Ultimate 2026.3 now launches with the plugin, and Settings confirms both the
OLED theme and editor scheme. The 2026.3 pass also covers the AI onboarding
panel, Notifications tool window, Home screen, and Debug console. AI chat after
Junie sign-in, recent-project gradients, breakpoint variables, and dedicated
file-color scopes remain.

## Path to 2.0.0

- Gradle 9.9.3 + IntelliJ Platform Gradle Plugin 2.20.1 migration: done.
- 2026.3 editor, Settings, AI onboarding, Notifications, Home, and Debug
  console visual QA: done.
- Decide whether to implement `ProjectGradients` for recent-project gradients.
- Complete AI chat after Junie sign-in, breakpoint variables, and dedicated
  file-color scope QA.
- Capture Windows and Linux screenshots.
- Review disabled states and file colors on pure black.
- Decide whether OLED ships in the main plugin or a separate plugin.
- Update CHANGELOG and Marketplace assets when the 2.0.0 release is prepared;
  README, README.es, and architecture are already updated.
