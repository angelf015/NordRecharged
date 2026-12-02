# Changelog

All notable changes to the Nord Recharged theme plugin will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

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

[1.8.0]: https://github.com/angelf015/NordRecharged/releases/tag/v1.8.0
[1.7.0]: https://github.com/angelf015/NordRecharged/releases/tag/v1.7.0
[1.6.0]: https://github.com/angelf015/NordRecharged/releases/tag/v1.6.0
[1.5.1]: https://github.com/angelf015/NordRecharged/releases/tag/v1.5.1
[1.4.0]: https://github.com/angelf015/NordRecharged/releases/tag/v1.4.0
[1.3.0]: https://github.com/angelf015/NordRecharged/releases/tag/v1.3.0
[1.2.0]: https://github.com/angelf015/NordRecharged/releases/tag/v1.2.0
[1.1.0]: https://github.com/angelf015/NordRecharged/releases/tag/v1.1.0
[1.0.0]: https://github.com/angelf015/NordRecharged/releases/tag/v1.0.0
