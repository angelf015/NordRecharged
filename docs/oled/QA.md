# Nord Recharged OLED — QA report

- **Date:** 2026-12-08
- **Branches:** `spike/nord-oled` (2023.3), `qa/oled-2026.3` (2026.3)
- **Theme:** Nord Recharged OLED
- **Target:** 2.0.0
- **IDEs:** IntelliJ IDEA Community 2023.3 (IC-233.11799.241) and IntelliJ IDEA Ultimate 2026.3 (IU-263.7307.200, New UI)
- **OS:** macOS, Apple Silicon, 4K display
- **Plugin:** seven-theme build, Gradle 9.9.3 + IntelliJ Platform Gradle Plugin 2.20.1

## Evidence

| Area | Screenshot | Result |
|---|---|---|
| Editor | [`editor.png`](qa/editor.png) | Pure black editor, Nord syntax colors, inlay hints, gutter |
| Editor with VCS markers | [`editor-git.png`](qa/editor-git.png) | Blame annotations, changed-line markers, usage hints |
| Terminal ANSI | [`terminal-ansi.png`](qa/terminal-ansi.png) | Red, green, blue, and magenta ANSI backgrounds visible |
| Diff viewer | [`diff.png`](qa/diff.png) | Side-by-side diff, changed-line highlight, gutters readable |
| Git log | [`git-log.png`](qa/git-log.png) | Commit list, branch label, author, and date readable |
| Settings | [`settings.png`](qa/settings.png) | Theme selector shows **Nord Recharged OLED** |
| Welcome screen | [`welcome.png`](qa/welcome.png) | Black background, project card, sidebar, and search field |
| 2026.3 editor | [`editor-2026.3.png`](qa/editor-2026.3.png) | New UI editor with the OLED theme and editor scheme |
| 2026.3 Settings | [`settings-2026.3.png`](qa/settings-2026.3.png) | Theme and Editor color scheme both show **Nord Recharged OLED** |

## Checks performed

### Theme and editor

- The theme appears in **Settings → Appearance → Appearance** as
  **Nord Recharged OLED**.
- The editor background is pure black (`#000000`); panels and tabs use
  near-black surfaces.
- Syntax colors, strings, comments, numbers, inlay hints, blame annotations,
  change markers, and current-line highlighting are readable.
- The bundled editor scheme is selected and matches the UI theme.

### Terminal

- ANSI background colors are visible on the OLED surface: red, green, blue, and
  magenta.
- The terminal background and default foreground match the theme; no low
  contrast default text was observed.

### Diff and VCS

- The diff viewer opens side-by-side with readable changed-line highlighting
  and gutter markers.
- The Git log shows the commit list, branch, author, and date with sufficient
  contrast.
- Changed-file markers in the editor gutter are visible.

### UI chrome

- Project tree, tabs, status bar, settings controls, and the welcome screen use
  the OLED surfaces.
- The settings dialog shows the selected theme and the New UI page correctly.
- No theme-related error or exception was observed.

### IntelliJ IDEA Ultimate 2026.3

- The migrated 2.x `runIde` task launches the 2026.3 New UI with the plugin.
- **Settings → Appearance** confirms both **Theme = Nord Recharged OLED** and
  **Editor color scheme = Nord Recharged OLED**.
- The 2026.3 editor screenshot uses the New UI chrome, the OLED surfaces, and the
  bundled editor scheme.
- The first automated capture can happen before the New UI settles; the final
  2026.3 evidence uses the settings and editor captures above.
- A local Ultimate license key was seeded into the isolated QA sandbox; no
  license or credential is committed to the repository.

## Automated validation

```text
7 themes
649 editor attributes per scheme
638 flattened UI keys
27 icon keys
434 UI contrast pairs
Release version: 1.9.0 (spike; not bumped)
All theme checks passed.
```

OLED editor contrast:

```text
Text attributes: 459
Pass >= 4.5:1: 451
Review 3.0-4.5:1: 5
Low < 3.0:1: 3
```

The three low entries are line coverage markers, and the five review entries are
decorative Markdown markers. They are intentional decorative exceptions.

Build and verifier:

```text
./gradlew clean build                  OK
./gradlew verifyPlugin 2023.3          OK
./gradlew verifyPlugin 2024.3          OK
./gradlew verifyPlugin 2025.3          OK
./gradlew verifyPlugin 2026.3          OK
```

## Findings and limitations

1. **2026.3 editor and Settings are verified.** The migrated 2.x `runIde` task
   launches 2026.3 and Settings confirms both the theme and editor scheme.
   AI/help, new notification surfaces, and recent-project gradients still need
   a focused 2026.3 visual pass.
2. **The QA sandbox needed a valid JDK table.** The initial sandbox showed a
   misconfigured JDK banner; `scripts/capture-screenshots.sh` now generates the
   full `jdk.table.xml` roots, and the banner is gone.
3. **The IDE displays a macOS keymap warning** (`Shortcuts conflicts`) in some
   screenshots. It is unrelated to the theme.
4. **Not visually exercised in this pass:** debugger variables, file colors,
   and notification popups beyond the IDE warning. Their keys are present and
   contrast-checked automatically; add them to the 2.0.0 manual QA pass.
5. **Both 2023.3 and 2026.3 screenshots are available.** Windows/Linux captures
   and the remaining 2026.3-only surfaces still need a visual pass.

## Decision

OLED will ship in **2.0.0**, not 1.10.0. Remaining 2.0.0 work:

- Complete the 2026.3 visual pass for AI/help, new notifications, and
  recent-project gradients.
- Complete debugger, file-color, and notification QA.
- Capture Windows/Linux screenshots.
- Update CHANGELOG and Marketplace assets when the 2.0.0 release is prepared.
  README, README.es, and architecture are already updated for seven themes.
