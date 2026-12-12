# Nord Recharged OLED — QA report

- **Date:** 2026-12-08
- **Branches:** `spike/nord-oled` (2023.3), `qa/oled-2026.3` (2026.3)
- **Theme:** Nord Recharged OLED
- **Target:** 2.0.0 QA pass; 2.0.1 and 2.1.x follow-ups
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
| 2026.3 AI/help | [`ai-2026.3.png`](qa/ai-2026.3.png) | Junie onboarding panel on OLED surfaces |
| 2026.3 Notifications | [`notifications-2026.3.png`](qa/notifications-2026.3.png) | Build success/error timeline and notification colors |
| 2026.3 Home | [`welcome-2026.3.png`](qa/welcome-2026.3.png) | Home screen, project card, and recent-project list |
| 2026.3 Debugger | [`debug-2026.3.png`](qa/debug-2026.3.png) | Debug tool window and console output |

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
- The Junie onboarding panel renders on OLED surfaces; AI chat itself requires
  installing Junie and signing in.
- The Notifications tool window shows build success/error entries with readable
  foreground and background colors.
- The Home screen uses the OLED background and project-card surfaces. The
  recent-project gradient palette (`ProjectGradients`) is intentionally deferred,
  so the card uses the parent theme fallback.
- The Debug tool window and console render correctly; the Java demo prints its
  output after the output path fix in the QA project.
- File colors were observed through the output-folder highlight; dedicated file
  color scopes were not configured in this pass.
- The first automated capture can happen before the New UI settles; the final
  2026.3 evidence uses the settings, editor, and tool-window captures above.
- A local Ultimate license key was seeded into the isolated QA sandbox; no
  license or credential is committed to the repository.

## Automated validation

```text
7 themes
649 editor attributes per scheme
631 flattened UI paths
27 icon keys
700 UI contrast pairs
Release version: 2.1.2
All theme checks passed.
```

OLED editor contrast:

```text
Text attributes: 459
Pass >= 4.5:1: 451
Review 3.0-4.5:1: 8
Low < 3.0:1: 0
```

The three coverage markers now sit at 3.00–3.02:1, and the five remaining review
entries are decorative Markdown markers. No OLED text attribute falls below 3:1.

Build and verifier:

```text
./gradlew clean build                  OK
./gradlew verifyPlugin 2023.3          OK
./gradlew verifyPlugin 2024.3          OK
./gradlew verifyPlugin 2025.3          OK
./gradlew verifyPlugin 2026.3          OK
```

## 2.0.1 follow-up

- Removed six duplicate nested/dotted UI paths (seven flattened entries) and
  added validation that rejects duplicates.
- Raised the OLED scrollbar thumb to `#4A4A4A` (2.37:1) and hover to `#606060`
  (3.34:1).
- Unified the OLED Git log hover with `bgHover` instead of the leftover
  `#3B4252`.
- Raised the three OLED coverage markers to at least 3:1.
- Fixed file-color contrast in Nord/OLED, Nordic dark, and OneNord dark; all six
  file colors are now checked at 4.5:1 in every theme.
- The UI contrast suite now covers 476 pairs.

## 2.1.2 follow-up

- Added a dedicated `buttonBorder` (~1.5:1) to all seven themes and pointed
  `Button.borderColor`, `startBorderColor`, and `endBorderColor` at it.
- Raised regular-button focus rings to 4.31–9.21:1 and default-button focus
  rings to 3.10–10.50:1.
- The validator now checks button borders and both focus roles; the UI
  contrast suite covers 700 pairs.
- 2026.3 Settings screenshots for Nord Dark, Nord Light, Nordic Light, and
  OneNord Light are in `docs/qa/2.1.2/`.

## 2.1.1 follow-up

- Added a dedicated `islandBorder` (~1.55:1) to all seven themes and pointed
  `Island.borderColor` at it. OneNord previously used `panelColor`, which made
  the border invisible.
- Raised `Island.inactiveAlpha` from 0 to 0.56 so island borders stay visible
  when the window is inactive.
- The validator now checks the island border and inactive alpha; the UI
  contrast suite covers 679 pairs.
- Screenshots were refreshed from a clean 2023.3 instance for all seven themes.

## 2.1.0 follow-up

- Cross-theme contrast pass: restored Nord Light borders, raised link and
  selection contrast, and fixed OneNord Dark ComboBox and debugger text.
- Scrollbars, line coverage markers, and Markdown code fences now meet their
  targets in all seven themes.
- Inactive editor selection is visible in Nord, Nordic, and OLED.
- The validator now checks 672 UI pairs, plus selection, border, scrollbar,
  coverage, and code-fence roles.

## Findings and limitations

1. **2026.3 surfaces are largely verified.** The migrated 2.x `runIde` task
   launches 2026.3; Settings confirms both the theme and editor scheme, and the
   editor, AI onboarding, Notifications, Home, and Debug console have been
   captured. Remaining: AI chat after Junie sign-in, recent-project gradients,
   breakpoint variables, and dedicated file-color scopes.
2. **The QA sandbox needed a valid JDK table.** The initial sandbox showed a
   misconfigured JDK banner; `scripts/capture-screenshots.sh` now generates the
   full `jdk.table.xml` roots, and the banner is gone.
3. **The demo module needed a compiler output path.** The QA project’s `.iml`
   now defines `out`; the generated sandbox does the same, so Java debugging
   works out of the box.
4. **The IDE displays a macOS keymap warning** (`Shortcuts conflicts`) in some
   screenshots. It is unrelated to the theme.
5. **Not visually exercised in this pass:** breakpoint variables, dedicated
   file-color scopes, AI chat after sign-in, and notification hover/selection
   states. Their keys are present and contrast-checked automatically.
6. **The Kotlin sample was excluded from the Java debugger run.** The isolated
   QA sandbox has no Kotlin standard library, so the Java debugger uses
   `Demo.java` only. Kotlin syntax colors are still covered by the editor scheme
   and the 2023.3 captures.
7. **Both 2023.3 and 2026.3 screenshots are available.** Windows/Linux captures
   remain for the 2.0.0 QA pass.

## Decision

OLED shipped in **2.0.0**, not 1.10.0; **2.0.1** adds the OLED polish and
**2.1.0** extends the contrast pass to all themes.
Non-blocking QA still open:

- Decide whether to implement `ProjectGradients` for recent-project gradients.
- Complete breakpoint/variable and dedicated file-color scope QA.
- Capture AI chat after Junie sign-in and notification hover/selection states.
- Capture Windows/Linux screenshots.
- Review Marketplace screenshots and assets for the patch release.
