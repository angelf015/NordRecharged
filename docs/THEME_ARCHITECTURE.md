# Theme architecture

Nord Recharged ships seven themes: three families with dark and light variants,
plus the dark-only Nord Recharged OLED variant.

## File layout

```text
resources/
├── theme/                  # IntelliJ UI themes
│   ├── nord-recharged-dark.theme.json
│   ├── nord-recharged-light.theme.json
│   ├── nord-recharged-oled.theme.json
│   ├── nordic-recharged-dark.theme.json
│   ├── nordic-recharged-light.theme.json
│   ├── onenord-dark-recharged.theme.json
│   └── onenord-light-recharged.theme.json
└── colors/                 # Editor color schemes
    ├── nord-recharged-dark.xml
    ├── nord-recharged-light.xml
    ├── nord-recharged-oled.xml
    ├── nordic-recharged-dark.xml
    ├── nordic-recharged-light.xml
    ├── onenord-dark-recharged.xml
    └── onenord-light-recharged.xml
```

Each `.theme.json` declares the theme name, parent theme, UI colors, icons, and
the path to its editor scheme. Each `.xml` file defines syntax attributes.

All seven schemes expose **649 attributes**. They share the same attribute names,
order, and base attributes. Typography is family-specific: Nordic console styles
and OneNord's italic/bold choices are intentional; OLED mirrors Nord.

## Editor scheme contract

All seven schemes must have:

- The same attribute names and order.
- The same `baseAttributes` mapping.
- Valid color literals and resolvable base attributes.
- The same language coverage, including the 2026.3 documentation, inlay, Go,
  Groovy, Qute, JSX, and semantic attributes.

Dark and light files in the same family must also have the same `FONT_TYPE` and
`EFFECT_TYPE` values.

`scripts/validate_themes.py` enforces these rules globally.

## Semantic UI colors

All themes expose a common semantic layer:

`bgPrimary`, `bgSecondary`, `bgTertiary`, `bgPopup`, `bgDark`, `bgHover`,
`bgSelected`, `headerBlue`, `fgPrimary`, `fgSecondary`, `fgBright`, `fgDisabled`,
`accentPrimary`, `accentSecondary`, `borderPrimary`, `borderSecondary`, `error`,
`warning`, `info`, `success`, `modified`, `transparent`, `inputBackground`.

Family-specific palettes (`nord*`, `gray*`, `black*`, etc.) may exist, but new UI
keys should prefer the semantic aliases.

## UI key contract

All seven UI theme files share the same **631 flattened UI paths** and
**27 icon keys**. This keeps New UI, recent projects, tool windows, popups,
notifications, tooltips, badges, AI/help, search, debugger, buttons, tabs, and
status bar states consistent. New component paths are stored as dotted keys, so
the raw top-level JSON entry count (271) is an implementation detail; the
flattened contract is what the validator enforces. The validator also rejects
duplicate nested/dotted aliases so a key has exactly one definition, and its
contrast suite covers matching selection pairs, scrollbar thumb/hover states,
semantic border visibility, and the meaningful coverage and code-fence roles.

Some palette entries are intentionally unreferenced. Semantic aliases are part
of the public theme contract, and raw palette hues document the source palette
for future keys. The validator requires the semantic aliases, not every raw hue.

## Island borders

Each theme defines an `islandBorder` semantic color tuned to about **1.55:1**
against `bgPrimary`. `Island.borderColor` points at it, and
`Island.inactiveAlpha` is **0.56** so the border remains visible when the
window loses focus without turning into a heavy frame. The validator checks
both the active contrast and the inactive alpha.

## Buttons

Each theme defines a `buttonBorder` color at about **1.5:1** against the
regular button fill. `Button.borderColor`, `startBorderColor`, and
`endBorderColor` point at it. Focus rings are tuned separately: regular buttons
use `fgPrimary` or `accentPrimary` and the default button uses `fgPrimary` or
`bgPrimary`, whichever is visible against the accent fill. The validator checks
the border, regular focus, and default focus.

## Adding a language key

1. Add the key to all seven schemes; OLED mirrors Nord in attribute values.
2. Preserve naming and `baseAttributes` from the IntelliJ color settings page.
3. Use the family's existing semantic colors.
4. Run `python3 scripts/validate_themes.py`.
5. Add a screenshot or update the QA checklist if the change is visible.

## Adding a theme

1. Create the `.theme.json` and `.xml` pair.
2. Register both in `resources/META-INF/plugin.xml` and root `META-INF/plugin.xml`.
3. Add the theme to README, CHANGELOG, and the validator family list.
4. Ensure dark/light parity if the theme has two variants; for a solo dark
   theme, add it to `solo_families` in `scripts/validate_themes.py`.
5. Capture a screenshot and add it to `docs/`.

## Screenshots and demo

- `docs/demo/` contains the sample Java, Markdown, SQL, JSON, and YAML files.
- `scripts/capture-screenshots.sh` captures the seven theme screenshots on macOS.
- `docs/gallery/` contains feature screenshots for Markdown, JSON, YAML,
  terminal, Search Everywhere, and diff view.
- `docs/oled/QA.md` documents the OLED real-IDE QA with screenshots under
  `docs/oled/qa/`.
- `docs/marketplace/` contains the 1200×400 banner and 128×128 icon.
- `docs/demo/src/demo/Demo.kt` provides a Kotlin sample; Python, TypeScript,
  Go, Rust, and SQL screenshots require their corresponding IDE or plugin.
- SQL highlighting requires IntelliJ IDEA Ultimate; the demo file is included
  for manual verification there.

## Release flow

1. Write the CHANGELOG section and plugin change-notes content.
2. Run `python3 scripts/release.py X.Y.Z` to update version references.
   Add `--commit` and `--tag` to create the release commit and annotated tag.
3. Run `python3 scripts/validate_themes.py`.
4. Run `./gradlew clean build verifyPlugin`.
5. Sign with `./gradlew signPlugin` if publishing locally.
6. Publish from JetBrains Marketplace or with `./gradlew publishPlugin`.

## Build tooling

The build uses **Gradle 9.9.3** and **IntelliJ Platform Gradle Plugin 2.20.1**.
Targets 2023.3 and 2024.3 use IntelliJ IDEA Community; targets 2025.3 and
2026.3 use IntelliJ IDEA Ultimate because Community is no longer published from
2025.3 onward. `-PplatformVersion=X.Y` selects the target for build and
verification.
