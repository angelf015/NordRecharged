# Changelog

All notable changes to the Nord Recharged theme plugin will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.1.2] - 2026-12-12

### Fixed
- **Button borders**: every theme now defines a `buttonBorder` color at about
  1.5:1 against the regular button fill. Borders previously measured
  1.00–1.28:1; Nordic Light used the same color for fill and border, so the
  outline was invisible.
- **Button focus rings**: regular-button focus moved to 4.31–9.21:1 and
  default-button focus to 3.10–10.50:1. Five themes previously had a focus ring
  below 1.5:1, which made the default button hard to identify.
- **Settings buttons**: Cancel/Apply now have a visible outline; the default
  button keeps the theme accent with a readable foreground.

### Changed
- **Validation**: `scripts/validate_themes.py` now checks regular-button
  borders, regular-button focus, and default-button focus. The UI contrast
  suite covers 700 pairs.

### Technical
- The seven-theme contract is unchanged: 649 editor attributes, 631 flattened
  UI paths, and 27 icon keys per theme.
- Added 2026.3 Settings evidence for Nord Dark, Nord Light, Nordic Light, and
  OneNord Light.

---

## [2.1.1] - 2026-12-11

### Fixed
- **Island borders**: every theme now defines an `islandBorder` color tuned to
  about 1.55:1 against `bgPrimary`. OneNord previously used `panelColor` for
  `Island.borderColor`, the same color as the island background, so its borders
  were invisible.
- **Inactive island borders**: `Island.inactiveAlpha` moved from `0` to `0.56`,
  so borders remain visible when the IDE window loses focus instead of
  disappearing.
- **Border balance**: Nordic Dark no longer uses the stronger
  `borderPrimary` for islands, and Nord/Nordic Light use a slightly stronger
  border, giving all seven themes a consistent visible-but-restrained frame.

### Changed
- **Validation**: `scripts/validate_themes.py` now checks the island border
  against the island background at 1.5:1 and rejects an inactive alpha below
  0.3. The UI contrast suite covers 679 pairs.

### Technical
- The seven-theme contract is unchanged: 649 editor attributes, 631 flattened
  UI paths, and 27 icon keys per theme.
- Screenshots were refreshed from a clean 2023.3 instance for all seven themes.

---

## [2.1.0] - 2026-12-10

### Fixed
- **Nord Light borders and separators**: restored `borderPrimary`
  (`#C2C8D1`) and `borderSecondary` (`#D0D5DE`). The 58 UI keys that depended
  on them had resolved to the background (`#ECEFF4`, 1.00:1), leaving menus,
  text fields, buttons, tabs, notifications, popups, and separators without a
  visible edge.
- **Nord Light text roles**: links now meet 4.5:1; debugger values,
  live-template shortcuts, and merge status meet 3:1 or better.
- **OneNord Dark selection**: ComboBox selected text now uses `fgBright` on
  `#516394` (4.84:1, previously 2.12:1). Debugger error and exception text
  moved to `#CB7E85` (4.58:1, previously 2.87:1).
- **Selection contrast**: Nord Dark tree selection (`#4D6D95`, 4.63:1) and
  Nord Light ComboBox/tree selection (`#44A9CA`, 4.62:1) now meet 4.5:1.
- **Link contrast**: link variants across all seven themes now meet 4.5:1,
  including Nord Light, Nord Dark pressed/visited, Nordic Dark pressed, and
  OneNord Dark/Light.

### Changed
- **Scrollbars**: the six non-OLED themes now match OLED visibility. Thumbs
  are at least 2.35:1 and hover states at least 3.31:1 (previously 1.17–1.98
  and 1.28–1.98 in the weakest themes). Nord Light no longer has a lighter
  hover than thumb.
- **Line coverage markers**: `LINE_NONE_COVERAGE`, `LINE_FULL_COVERAGE`, and
  `LINE_PARTIAL_COVERAGE` now meet 3:1 in every theme. Nord Dark, Nordic Dark,
  and OneNord Dark previously measured 1.01–2.13:1.
- **Markdown code fences**: `MARKDOWN_CODE_FENCE` now meets 3:1 in every
  theme; five themes previously measured 2.32–2.96:1.
- **Inactive editor selection**: `*.selectionInactiveBackground` now uses
  `bgTertiary` in Nord, Nordic, and OLED instead of the editor background, so
  inactive selections remain visible.
- **Nordic Dark punctuation**: comma, dot, semicolon, and bracket attributes
  moved from 2.97:1 to 3.05:1.
- **Validation**: `scripts/validate_themes.py` now checks 672 UI
  foreground/background pairs (previously 476), plus selection pairs,
  scrollbar thumb/hover states, semantic border visibility, link and debugger
  roles, coverage markers, and Markdown code fences.

### Technical
- The seven-theme contract is unchanged: 649 editor attributes, 631 flattened
  UI paths, and 27 icon keys per theme.
- Build stack and IntelliJ compatibility range are unchanged.

---

## [2.0.1] - 2026-12-10

### Fixed
- **Nord OLED scrollbars**: the thumb moved from `#141414` (1.14:1 on black)
  to `#4A4A4A` (2.37:1), with `#606060` on hover (3.34:1), so long files are
  easier to navigate.
- **Nord OLED Git log hover**: replaced the leftover dark-theme `#3B4252`
  hover with the theme's `bgHover` (`#1A1A1A`).
- **File color contrast**: adjusted Nord and OLED green, Nordic dark yellow,
  and OneNord dark yellow file-color backgrounds to reach at least 4.5:1 with
  their theme foreground. The validator now checks all six file colors in every
  theme.
- **Duplicate UI keys**: removed six duplicate nested/dotted paths (seven
  flattened entries, because `VersionControl.Log.Commit` also contributed a
  parent path) for `MainWindow.background`, `Panel.background`,
  `Plugins.SectionHeader.background`,
  `WelcomeScreen.Projects.actions.background`, and
  `VersionControl.Log.Commit.*`. The effective values are unchanged; the
  validator now rejects duplicate UI keys.

### Changed
- **Nord OLED coverage markers**: `LINE_NONE_COVERAGE`,
  `LINE_FULL_COVERAGE`, and `LINE_PARTIAL_COVERAGE` now meet 3:1 on the pure
  black editor instead of 2.10–2.59:1.
- **Theme contract**: 649 editor attributes, 631 flattened UI paths, and
  27 icon keys per theme. The previous 638 count included seven duplicate
  flattened entries.
- **Contrast coverage**: `scripts/validate_themes.py` now checks 476 UI
  foreground/background pairs (previously 434).

### Technical
- UI key parity remains identical across all seven themes; no visual key was
  removed.
- The build stack and IntelliJ compatibility range are unchanged.

---

## [2.0.0] - 2026-12-08

### Added
- **Nord Recharged OLED**: a seventh, dark-only theme with a pure black editor,
  near-black chrome, and the Nord accent palette.
- **2026.3 New UI QA**: editor, Settings, AI onboarding, Notifications, Home,
  and Debug console verified on IntelliJ IDEA Ultimate 2026.3.
- **Seven-theme contract**: all themes share 649 editor attributes, 638 flattened
  UI keys, and 27 icon keys.

### Changed
- **Build tooling**: migrated to Gradle 9.9.3 and IntelliJ Platform Gradle Plugin
  2.20.1.
- **Target products**: 2023.3/2024.3 use IntelliJ IDEA Community; 2025.3/2026.3
  use IntelliJ IDEA Ultimate because Community is no longer published from 2025.3.
- **Documentation**: README, README.es, architecture, QA checklist, and OLED QA
  report updated for seven themes and the migrated build.

### Fixed
- **QA capture tooling**: the macOS screenshot script uses the 2.x
  `config_runIde` sandbox, generates a valid JDK table, and configures the demo
  module output path for Java debugging.

### Technical
- 649 editor attributes per scheme; 638 flattened UI keys and 27 icon keys,
  identical across all seven themes.
- 434 UI contrast pairs checked by `scripts/validate_themes.py`.
- CI matrix: Community 2023.3/2024.3 and Ultimate 2025.3/2026.3.
- QA evidence: `docs/oled/QA.md` and `docs/oled/qa/`.

---

## [1.9.0] - 2026-12-07

### Added
- **UI coverage 2.0**: 214 new UI color keys across recent-project cards,
  notifications, Got It tooltips, tooltips, badges, AI/help surfaces, VCS,
  editor chrome, tabs, status bar, debugger, parameter info, validation
  tooltips, speed search, and completion/search advertisers.
- **Editor attribute coverage**: 18 attributes from the 2026.3 base schemes,
  including documentation code blocks, inlay buttons, matched tags, JSX client
  components, Qute backgrounds, Go constants, Groovy keywords, Gherkin strings,
  and semantic field/number attributes.
- **UI contrast validation**: the accessibility report now checks 372
  foreground/background pairs across the six themes, including hover, selected,
  tooltip, parameter, validation, and badge states.
- **Global parity validation**: the validator now enforces identical attribute
  order, `baseAttributes`, and icon keys across all six themes, in addition to
  the existing UI key checks.
- **Release hardening**: manual workflow dispatch with an optional `publish`
  flag, concurrency control, GitHub Release creation, and Dependabot updates.

### Changed
- **OneNord parity**: aligned all `baseAttributes` with Nord/Nordic (63 missing
  plus 5 extra mappings), added the 19 missing `ColorPalette` icon keys, and
  reordered attributes to the canonical sequence.
- **Global attribute order**: all six editor schemes now follow the same
  canonical attribute order.
- **Typography contract**: documentation now states that typography is
  family-specific while names, order, inheritance, UI keys, and icon keys are
  global.
- **Default buttons**: improved foreground contrast in Nord Light and OneNord
  Dark/Light.
- **Workflow actions**: updated checkout, Java setup, Gradle setup, artifact
  upload, and GitHub Release actions to current major versions.
- **Documentation**: README, README.es, accessibility guide, architecture guide,
  QA checklist, and release scope updated for 649 attributes and 638 UI keys.

### Fixed
- **OneNord inheritance and icons**: restored the missing `baseAttributes` and
  `ColorPalette` mappings that made OneNord diverge from the other families.
- **Contrast report upload**: the release workflow regenerates the report after
  `clean build`, so the upload step no longer fails.
- **Low-contrast UI text**: corrected badge, link, advertiser, and default-button
  pairs below the configured UI thresholds.

### Technical
- 649 editor attributes per scheme.
- 638 flattened UI keys and 27 icon keys, identical across all six themes.
- 372 UI contrast pairs checked by `scripts/validate_themes.py`.
- CI matrix: IntelliJ 2023.3, 2024.3, 2025.3, and 2026.3.
- Built with Gradle 8.5 and Java 17.

---

## [1.8.1] - 2026-12-02

### Added
- **Full language parity**: Nord and Nordic gained the remaining 206 language attributes from OneNord, so all six schemes now expose **631 attributes**
- **Full UI parity**: all six themes now share **59 top-level** and **424 nested** UI keys
- **Common semantic color layer**: consistent `bg*`, `fg*`, `accent*`, `border*`, `error`, `warning`, `success`, and related aliases
- **Accessibility pass 2**: non-decorative text now stays at or above 3:1, including comments, reds, punctuation, debugger values, and console black
- **Compatibility matrix**: CI builds and verifies against IntelliJ 2023.3, 2024.3, 2025.3, and 2026.3
- **Release workflow**: tag-driven GitHub Actions workflow for build, sign, verify, and publish
- **Contrast report**: `build/reports/theme-contrast.md` is generated by the validator and uploaded by CI
- **Marketplace assets**: 1200×400 banner, 128×128 icon, Spanish README, and a six-theme comparison table
- **Feature gallery and demo**: Markdown, JSON, YAML, terminal, Search Everywhere, and diff screenshots, plus Java, Kotlin, Markdown, SQL, JSON, and YAML samples
- **Contributor tooling**: QA checklist, theme architecture guide, issue forms, PR template, and `scripts/release.py`

### Changed
- **OneNord coverage and UI**: completed missing attributes and aligned UI keys with the rest of the themes
- **Nord and Nordic coverage**: completed the 206 attributes inherited from OneNord, reaching 631 attributes each
- **UI contract**: nested UI structures are now identical across all six themes
- **Documentation**: README and README.es updated with 1.8.1 highlights, marketplace assets, gallery, and coverage details

### Fixed
- **Low-contrast text**: corrected comments, reds, punctuation, debugger values, console black, and bad-character backgrounds
- **OneNord metadata**: standardized metadata property formatting
- **Theme validation**: full attribute parity, nested UI parity, and non-decorative text contrast are now enforced in CI

### Technical
- Version bumped to 1.8.1 for JetBrains Marketplace publication
- Nord, Nordic, and OneNord schemes: 631 attributes each
- All six UI themes: 59 top-level and 424 nested keys
- CI matrix: IntelliJ 2023.3, 2024.3, 2025.3, and 2026.3
- Built with Gradle 8.5 and Java 17

---

## [1.8.0] - 2026-12-01

### Added
- **Language coverage across all six themes**: Markdown, SQL, JSON, and YAML attributes are now available in Nord, Nordic, and OneNord dark/light schemes
- **OneNord UI parity**: tooltips, menus, text fields, scrollbars, search match, diff view, checkboxes, radio buttons, code lens, live templates, notification states, and complete file colors
- **Automated theme validation**: `scripts/validate_themes.py` checks structure, color references, contrast, base attributes, dark/light parity, and release metadata in CI
- **Unified editor scheme names**: schemes are now displayed as *Nord Recharged Dark*, *Nord Recharged Light*, *Nordic Recharged Dark*, and *Nordic Recharged Light*

### Changed
- **Nordic Dark contrast**: comments `1.98:1 → 4.62:1`, inlay hints `1.36:1 → 4.41:1`, parameter hints `1.75:1 → 5.13:1`, plus brighter line numbers, whitespace, disabled text, search, and occurrence states
- **Nordic Light contrast**: current parameter hint `4.01:1 → 5.02:1`, plus distinct search and occurrence states
- **OneNord Dark contrast**: comments `2.89:1 → 4.90:1`, inlay/parameter hints `2.48:1 → 4.88:1`, brighter line numbers and purple accents, and distinct search/occurrence states
- **OneNord Light contrast**: inlay/parameter hints `4.30:1 → 4.98:1`, plus distinct search and occurrence states
- **Nordic and OneNord language coverage**: Nordic gained 97 new attributes (`328 → 425`); OneNord gained Markdown/SQL and missing JSON/YAML keys (`507 → 597`)
- **OneNord UI**: aligned editor chrome and notification/file-color behavior with the other themes
- **Documentation**: README updated with 1.8.0 highlights, OneNord Light palette, language coverage, and scheme-name upgrade notes

### Fixed
- **OneNord cleanup**: removed a duplicate `DEFAULT_TEMPLATE_LANGUAGE_COLOR` definition and filled empty `FOLDED_TEXT_BORDER_COLOR` / `SEPARATOR_BELOW_COLOR` values
- **Dark/light parity**: all three theme families now have matching attribute order, base attributes, and typography signatures
- **CI validation**: theme regressions now fail the build before packaging

### Technical
- Version bumped to 1.8.0 for JetBrains Marketplace publication
- Nord and Nordic schemes: 425 attributes each, 0 missing `baseAttributes`
- OneNord schemes: 597 attributes each, 0 missing `baseAttributes`
- Compatible with IntelliJ IDEA 2023.3 - 2026.3 (build 233 - 263.*)
- Built with Gradle 8.5 and Java 17

---

## [1.7.0] - 2026-12-01

### Added
- **Nordic Recharged Light**: new light variant of the Nordic theme, mirroring the full Nordic Dark structure (328 attributes, all base attributes, same UI keys) with soft Polar Night surfaces, darkened Aurora syntax colors, and visible indent guides
- **Nordic light registration**: `com.nordrecharged.nordic.light` is exposed through the plugin descriptor
- **Nord Dark/Light language coverage**: dedicated Markdown, SQL, JSON, and YAML attributes so these files no longer fall back to the parent theme
- **Six-theme set**: Nord, Nordic, and OneNord now each include dark and light variants

### Changed
- **Nord Recharged Dark refreshed**: enhanced with a stronger semantic hierarchy while keeping the official Nord palette
- **Nord Recharged Light refreshed**: mirrored the refreshed Dark hierarchy, state separation, language coverage, and accent changes
- **Editor hierarchy**: neutral operators/delimiters, bold class and function declarations, italic fields/parameters, and regular locals
- **Aurora accents**: orange annotations, yellow TODOs and warnings, amber string escapes, and light-purple numbers
- **State separation**: distinct backgrounds for search results, selection, matched braces, occurrences, folded text, and inlay hints
- **Contrast improvements**: brighter comments, line numbers, whitespace, inlay hints, parameter hints, and numbers
- **Nordic Light palette**: syntax and UI colors tuned for contrast on `#ECEFF4`, `#E5E9F0`, and `#D8DEE9` surfaces
- **Nordic indent guides**: regular, visual, and selected-scope guides use visible light-theme colors
- **File colors**: project file colors use muted light shades matching the Nordic surface hierarchy
- **Documentation**: plugin description, README, contributing guide, and changelog updated for six themes and the refreshed Nord schemes

### Technical
- Version bumped to 1.7.0 for JetBrains Marketplace publication
- Compatible with IntelliJ IDEA 2023.3 - 2026.3 (build 233 - 263.*)
- Built with Gradle 8.5 and Java 17
- Nordic Light mirrors Nordic Dark: 328 attributes, 0 missing `baseAttributes`, identical UI key set
- Nord Dark and Nord Light share 425 attributes, 0 missing `baseAttributes`, identical typography and effect signature

### Planned
- Additional language support enhancements
- Community feedback integration
- Potential new theme variants based on user requests

---

## [1.6.0] - 2026-10-30

### Added
- **Nordic Recharged Dark**: new dark theme based on the Nordic Neovim palette, with darker Polar Night surfaces, Aurora accents, orange keywords, yellow types, blue functions, and Nordic typography
- **Nordic theme registration**: the new theme is exposed through the plugin descriptor
- **Nord Light parity**: `nord-recharged-light.xml` now mirrors the full `nord-recharged-dark.xml` structure (328 attributes, all base attributes, and the same JSON key set)
- **OneNord Light parity**: `onenord-light-recharged.xml` now mirrors the updated OneNord Dark structure

### Changed
- **Nord Dark/Light**: refreshed editor schemes and UI palettes, including the One Dark Vivid layout, updated attributes, and a consistent surface hierarchy
- **OneNord Dark/Light**: refreshed editor schemes, typography, and UI configuration
- **Indent guides**: regular, visual, selected-scope, and matched-brace guides now use visible colors in Nord Dark and Nord Light
- **Documentation**: README, plugin description, and theme listings updated for five themes

### Fixed
- **Missing baseAttributes**: completed inherited attributes in Nord Dark and Nord Light
- **Console magenta**: corrected blue output to the Nord magenta color
- **Contrast**: improved notification, tooltip, search match, run widget, selection, and excluded-code contrast
- **Editor tabs**: selected tab background now differs from the tab strip in Nord themes

### Technical
- Version bumped to 1.6.0 for JetBrains Marketplace publication
- Compatible with IntelliJ IDEA 2023.3 - 2026.3 (build 233 - 263.*)
- Built with Gradle 8.5 and Java 17

---

## [1.5.1] - 2026-10-21

### Changed
- **Nord UI Model Refactor**: `nord-recharged-dark.theme.json` and `nord-recharged-light.theme.json` were migrated from flat dotted UI keys to nested UI objects to match the OneNord configuration model and simplify future maintenance
- **Editor/UI Background Alignment**: Menus, tool windows, status/main bars, popups and related surfaces were aligned to the editor color-scheme background model for both Nord themes, removing inconsistent inherited tones
- **Dark/Light Island Hierarchy**: Restored clear Island-vs-window layering in Nord Dark and Nord Light (`MainWindow` vs `Island`) so islands render as distinct surfaces again

### Fixed
- **Nord Dark Side Menu Consistency**: Added explicit `ToolWindow` stripe/button/header tab overrides in Nord Dark to avoid fallback colors from the parent theme and keep lateral UI surfaces consistent
- **Panel Separation Visibility**: Rebalanced subtle borders/separators in Nord Dark after background unification so windows are distinguishable without breaking the darker aesthetic

### Technical
- Removed pseudo-comment JSON keys (`"// ...": ""`) from Nord theme JSON files used for Marketplace packaging
- Version bumped to 1.5.1 for JetBrains Marketplace publication
- Compatible with IntelliJ IDEA 2023.3 - 2026.3 (build 233 - 263.*)

---

## [1.4.0] - 2026-09-10

### Added
- **VCS File Status Colors**: All four editor schemes now define the file-status text colors (added, modified, deleted, merged, unknown, ignored), so the Project View labels match each theme in light and dark mode

### Changed
- **WCAG AA Contrast Review (Light Themes)**: Every foreground color in Nord Recharged Light and OneNord Light Recharged now reaches at least 4.5:1 contrast against its effective background
  - Standard syntax (keywords, strings, numbers, classes, methods, parameters) minimally darkened while keeping the Nord hues
  - Line numbers, console output, inline parameter hints and file-status colors also included
  - Contrast audit now reports 0 failing foregrounds on both light schemes

### Fixed
- **README light color references**: The documented highlight hexes for both light themes were outdated and now match the shipped schemes

### Technical
- Version bumped to 1.4.0 for JetBrains Marketplace publication
- Compatible with IntelliJ IDEA 2023.3 - 2026.3 (build 233 - 263.*)

---

## [1.3.0] - 2026-09-09

### Added
- **Light Theme Caret Colors**: Both light themes now use a visible blue caret `#5589C9` for better cursor contrast in bright environments (works with IdeaVim block cursor)

### Changed
- **OneNord Light Complete Overhaul**: Full light-palette adaptation for genuine light theme rendering
  - Dark text `#3B4252` on light backgrounds `#ECEFF4` for optimal readability
  - All backgrounds converted to light tones (editor, gutters, popups, panels, selection)
  - OneNord identity colors darkened and saturated for light contrast (keywords `#8D5FB0`, classes `#B5822E`, instances `#BF3A47`, methods `#5589C9`)
  - Explicit XML/HTML syntax colors refreshed to match the light palette
  - Buttons, toggles, lists, tables and selection with dark-on-light contrast
  - Light icon color palette for consistent toolbar rendering

### Fixed
- **Generated Files & Folders Color**: The orange used to highlight generated/build folders in the Project View was clashing with each theme; now matches the theme palette
  - Added a proper `FileColor` palette to Nord Recharged Dark (previously inherited the default)
  - Pastel light tones for OneNord Light, muted dark tones for OneNord Dark and Nord Dark

### Technical
- Version bumped to 1.3.0 for JetBrains Marketplace publication
- Compatible with IntelliJ IDEA 2023.3 - 2026.3 (build 233 - 263.*)

---

## [1.2.0] - 2026-08-12

### Changed
- **XML/HTML Syntax Visibility (OneNord Light)**: Explicit XML and HTML syntax colors for maximum readability
  - Tag names: cyan `#88C0D0` bold — instant visual identification
  - Angle brackets: blue `#81A1C1` — clearly distinct from tag content
  - Attribute names: orange `#D08F70` — differentiated from tag names
  - Attribute values: green `#A3BE8C` — aligned with string color philosophy
  - Tag data (text content): bright `#ECEFF4` — high contrast against editor background
  - XML prologue: yellow `#EBCB8B` italic — clearly marks XML declarations

### Technical
- Compatible with IntelliJ IDEA 2023.3 - 2026.3 (build 233 - 263.*)

---

## [1.1.0] - 2026-08-12

### Added
- **Custom Plugin Icons**: New Nord-style 'R' logo icons (light and dark variants) for the JetBrains Marketplace

### Changed
- **Extended IDE Compatibility**: Updated until-build to 263 (IntelliJ 2026.3)
- **Nord Light Improvements**: Improved contrast and saturation for better readability in bright environments
- **OneNord Light Overhaul**: Applied official OneNord Light color palette by @rmehri01; refined keywords, backgrounds, and all syntax colors
- **OneNord Refactor**: Cleaned up and consolidated OneNord Dark and Light schemes

### Technical
- Marketplace publication preparation (plugin metadata and description polish)
- Removed emojis from plugin.xml for Marketplace compliance
- Compatible with IntelliJ IDEA 2023.3 - 2026.3 (build 233 - 263.*)

---

## [1.0.0] - 2026-07-20

### Added
- **4 Complete Themes**: Nord Recharged Dark, Nord Recharged Light, OneNord Dark Recharged, OneNord Light Recharged
- **Official Color Palettes**: 100% Nord official colors + OneNord official colors by @rmehri01
- **Full Islands UI Support**: Complete support for JetBrains' modern Islands UI
- **Comprehensive Java Syntax**: Full Java language support with optimized colors (JAVA_* attributes for Nord themes; DEFAULT_* for OneNord themes)
- **Bold Keywords & Italic Comments**: Enhanced readability for long coding sessions
- **Multiple Language Support**: Java, Kotlin, Python, JavaScript, TypeScript, and more

### Features
- **Nord Recharged Themes**: Pure Nord palette with minimalist aesthetic
  - Keywords in bold blue (#81A1C1) for better visibility
  - Comments in italic gray for clear distinction
  - Cyan tree selections (#88C0D0) for better highlighting
  - Subtle blue accent on ToolWindow headers (#4C5A6E)

- **OneNord Recharged Themes**: One Dark/Light style with Nord colors
  - Purple keywords (#B589D3) like One Dark
  - Yellow classes (#EBCB8B) for instant recognition
  - Red variables (#D57780) for better distinction
  - Blue methods (#81A1C1)
  - More colorful and vibrant than pure Nord

- **UI Enhancements**:
  - Custom popup background color (#323846) for better separation
  - Corrected button colors matching official themes
  - Improved scrollbar contrast
  - Consistent selection colors across all components
  - ToolWindow headers with subtle blue accent for visual identity

### Technical
- Compatible with IntelliJ IDEA 2023.3 - 2026.3 (build 233 - 263.*)
- Built with Gradle 8.5 and Java 17
- Supports all JetBrains IDEs (IntelliJ IDEA, PyCharm, WebStorm, PhpStorm, etc.)

### Credits
- Nord color palette: Arctic Ice Studio & Sven Greb
- OneNord color palette: Ryan Mehri (@rmehri01)
- Inspired by Nord JetBrains and OneNord JetBrains themes

[2.1.2]: https://github.com/angelf015/NordRecharged/releases/tag/v2.1.2
[2.1.1]: https://github.com/angelf015/NordRecharged/releases/tag/v2.1.1
[2.1.0]: https://github.com/angelf015/NordRecharged/releases/tag/v2.1.0
[2.0.1]: https://github.com/angelf015/NordRecharged/releases/tag/v2.0.1
[2.0.0]: https://github.com/angelf015/NordRecharged/releases/tag/v2.0.0
[1.9.0]: https://github.com/angelf015/NordRecharged/releases/tag/v1.9.0
[1.8.1]: https://github.com/angelf015/NordRecharged/releases/tag/v1.8.1
[1.8.0]: https://github.com/angelf015/NordRecharged/releases/tag/v1.8.0
[1.7.0]: https://github.com/angelf015/NordRecharged/releases/tag/v1.7.0
[1.6.0]: https://github.com/angelf015/NordRecharged/releases/tag/v1.6.0
[1.5.1]: https://github.com/angelf015/NordRecharged/releases/tag/v1.5.1
[1.4.0]: https://github.com/angelf015/NordRecharged/releases/tag/v1.4.0
[1.3.0]: https://github.com/angelf015/NordRecharged/releases/tag/v1.3.0
[1.2.0]: https://github.com/angelf015/NordRecharged/releases/tag/v1.2.0
[1.1.0]: https://github.com/angelf015/NordRecharged/releases/tag/v1.1.0
[1.0.0]: https://github.com/angelf015/NordRecharged/releases/tag/v1.0.0
