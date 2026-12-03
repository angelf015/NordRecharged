# Theme architecture

Nord Recharged ships six themes: three families with dark and light variants.

## File layout

```text
resources/
├── theme/                  # IntelliJ UI themes
│   ├── nord-recharged-dark.theme.json
│   ├── nord-recharged-light.theme.json
│   ├── nordic-recharged-dark.theme.json
│   ├── nordic-recharged-light.theme.json
│   ├── onenord-dark-recharged.theme.json
│   └── onenord-light-recharged.theme.json
└── colors/                 # Editor color schemes
    ├── nord-recharged-dark.xml
    ├── nord-recharged-light.xml
    ├── nordic-recharged-dark.xml
    ├── nordic-recharged-light.xml
    ├── onenord-dark-recharged.xml
    └── onenord-light-recharged.xml
```

Each `.theme.json` declares the theme name, parent theme, UI colors, icons, and
the path to its editor scheme. Each `.xml` file defines syntax attributes.

All six schemes currently expose **631 attributes**. The three families share the
same attribute names, order, base attributes, and typography signatures.

## Editor scheme contract

Dark and light files in the same family must have:

- The same attribute names and order.
- The same `baseAttributes` values.
- The same `FONT_TYPE` and `EFFECT_TYPE` values.
- Valid color literals and resolvable base attributes.
- The same language coverage: Markdown, SQL, JSON, and YAML.

`scripts/validate_themes.py` enforces these rules.

## Semantic UI colors

All themes expose a common semantic layer:

`bgPrimary`, `bgSecondary`, `bgTertiary`, `bgPopup`, `bgDark`, `bgHover`,
`bgSelected`, `headerBlue`, `fgPrimary`, `fgSecondary`, `fgBright`, `fgDisabled`,
`accentPrimary`, `accentSecondary`, `borderPrimary`, `borderSecondary`, `error`,
`warning`, `info`, `success`, `modified`, `transparent`, `inputBackground`.

Family-specific palettes (`nord*`, `gray*`, `black*`, etc.) may exist, but new UI
keys should prefer the semantic aliases.

## UI key contract

All six UI theme files share the same **59 top-level** and **424 nested** UI
keys. This keeps New UI, tool windows, popups, notifications, search, debugger,
buttons, tabs, and disabled states consistent.

Some palette entries are intentionally unreferenced. Semantic aliases are part
of the public theme contract, and raw palette hues document the source palette
for future keys. The validator requires the semantic aliases, not every raw hue.

## Adding a language key

1. Add the key to the dark and light scheme of the family.
2. Preserve naming and `baseAttributes` from the IntelliJ color settings page.
3. Use the family's existing semantic colors.
4. Run `python3 scripts/validate_themes.py`.
5. Add a screenshot or update the QA checklist if the change is visible.

## Adding a theme

1. Create the `.theme.json` and `.xml` pair.
2. Register both in `resources/META-INF/plugin.xml` and root `META-INF/plugin.xml`.
3. Add the theme to README, CHANGELOG, and the validator family list.
4. Ensure dark/light parity if the theme has two variants.
5. Capture a screenshot and add it to `docs/`.

## Screenshots and demo

- `docs/demo/` contains the sample Java, Markdown, SQL, JSON, and YAML files.
- `scripts/capture-screenshots.sh` captures the six theme screenshots on macOS.
- `docs/gallery/` contains feature screenshots for Markdown, JSON, YAML,
  terminal, Search Everywhere, and diff view.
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
