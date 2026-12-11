# Nord Recharged 2.2.0 roadmap

**Status:** prototype implemented on `feat/2.2.0-project-gradients`; draft PR
pending.

**Baseline:** `main` at the 2.1.0 release. The seven themes share 649 editor
attributes, 631 flattened UI paths, 271 top-level UI keys, 27 icon keys, and
672 contrast-checked UI pairs.

## Goals

- Add the New UI recent-project gradients (`ProjectGradients`) to all seven
  themes so Home cards no longer fall back to the parent theme.
- Close the remaining visual QA gaps: Windows/Linux captures, AI chat after
  sign-in, notification hover/selection states, breakpoint variables, and
  dedicated file-color scopes.
- Refresh the Marketplace assets and screenshots.
- Keep the seven-theme contract and the 2.1.0 accessibility thresholds.

## Non-goals

- High Contrast variant and colorblind-friendly diff palette. These need a
  separate design pass and belong to a later release.
- Runtime settings for italics, contrast, or accent selection.
- Additional localization.
- IntelliJ 2027.1 compatibility until a public build is available.

## Workstream A — ProjectGradients (P0)

### Why

`ProjectGradients` is absent from all seven themes (0 keys). Recent-project
cards on the New UI Home screen currently use the parent theme fallback, so
they do not reflect the Nord, Nordic, or OneNord palettes.

### Scope

Add the complete gradient subsystem to every theme:

- **126 leaf keys** across 9 groups:
  - `GroupN.DiagonalGradient.Color1..4` and `Fraction1..4`
  - `GroupN.RadialGradient.Color1..2`
  - `GroupN.HorizontalGradient.Color1..2`
  - `GroupN.VerticalGradient.Color1..2`
- **172 nested UI paths** including the parent group/gradient objects. This
  moves the contract from 631 to 803 nested paths and from 271 to 272
  top-level keys.
- **49 named colors per theme**:
  - 9 groups × (`a1`, `a1-secondary`, `a1-transparent`, `a2`, `bg`)
  - `grad-hor-left`, `grad-hor-right`, `grad-ver-top`, `grad-ver-bottom`
- Standard fractions: `0.0`, `0.13`, `0.3`, `1.0`.

### Palette direction

Use the existing nine-hue identity instead of copying IntelliJ defaults:

| Group | Hue | Nord source |
|---|---|---|
| 1 | Amber | `nord13` |
| 2 | Rust | `nord12` |
| 3 | Olive | `nord14` |
| 4 | Sky | `nord8` |
| 5 | Cobalt | `nord10` |
| 6 | Plum | `nord15` |
| 7 | Violet | blend of `nord15`/`nord9` |
| 8 | Ocean | `nord9` |
| 9 | Grass | `nord7`/`nord14` |

For dark themes, `a2` is a darker tint and `bg` is close to `bgPrimary`. For
light themes, `a2` is a deeper shade and `bg` is close to `bgSecondary`. The
`a1-transparent` value is an 8-digit color with low alpha for the radial
overlay. The horizontal/vertical stops should remain subtle so card text stays
readable.

### Validation

- Require identical `ProjectGradients` structure and 49 color keys in all seven
  themes.
- Keep the current color-reference, parity, and duplicate-key checks.
- Add a gradient report that samples every gradient endpoint against the card
  foreground (title at 4.5:1, secondary text at 3:1) and records the minimum.
- Update README, README.es, THEME_ARCHITECTURE, and QA docs to 803/272/49.

### Acceptance

- All seven themes have the full `ProjectGradients` structure and 49 named
  colors; no unresolved references.
- Validator passes with 803 nested UI paths, 272 top-level keys, 649 editor
  attributes, and 27 icon keys.
- Home screenshots on 2023.3 and 2026.3 for all seven themes show distinct,
  readable gradients with no card-text regression.
- Build and `verifyPlugin` pass on 2023.3, 2024.3, 2025.3, and 2026.3.
- No changes to non-Home surfaces beyond the intended gradient palette.

## Workstream B — Visual QA (P1)

- Capture Home gradients for all seven themes on 2023.3 and 2026.3.
- Windows/Linux captures for at least Nord Dark, Nord Light, and OLED.
- AI chat after Junie sign-in; notification hover and selection states.
- Breakpoint variables, debugger frames, and dedicated file-color scopes.
- Record evidence in `docs/qa/2.2.0/` and link it from the theme QA docs.
- Extend `scripts/capture-screenshots.sh` with a Home/gradient capture mode if
  the current editor-only flow cannot cover the cards.

## Workstream C — Marketplace assets (P1)

- Refresh the seven theme screenshots and the feature gallery where the UI has
  changed.
- Update the plugin description and "What's new" for 2.2.0.
- Verify the signed and unsigned ZIPs, release notes, and compatibility range.
- Remember that Marketplace approval is manual for this vendor; publish only
  after 2.1.0 is approved and visible.

## Workstream D — Technical cleanup (P2)

- Remove the duplicate root `META-INF/plugin.xml` and keep
  `resources/META-INF/plugin.xml` as the single source of truth. Update
  `scripts/release.py`, the validator, and the release workflow.
- Reconcile `docs/ACCESSIBILITY.md` with the validator: the current check
  enforces visible borders at 1.1:1, while the document mentions 3:1 focus and
  border indicators. Either add explicit focus-indicator pairs at 3:1 or
  document the actual visibility floor.
- Evaluate an automated screenshot comparison; defer it if the maintenance cost
  is higher than the value.

## Milestones

1. **Prototype:** add the full gradient structure to Nord Dark and OLED only,
   capture the Home screen, and tune the 49-color palette.
2. **Freeze and replicate:** lock the palette and fractions, add the structure
   to the remaining five themes, and update the validator and contract counts.
3. **QA pass:** Home, Windows/Linux, AI/notifications, breakpoints, and file
   colors; fix any regressions.
4. **Release prep:** documentation, Marketplace assets, full verification
   matrix, tag, and publish after approval.

## Prototype findings (Nord Dark + OLED, 2026.3)

- The full structure is present in all seven themes: 9 groups, 126 leaves,
  172 nested paths, and 49 gradient colors. The validator passes with **803
  nested UI paths**, **272 top-level keys**, and **987 contrast-checked UI
  pairs**.
- `ProjectGradients` loads without errors. With one project open, the project
  window top bar shows a subtle horizontal gradient.
- The Home recent-project row in 2026.3 remains a flat row, not a large
  gradient card. The colorful toolbar is conditioned on
  `ide.colorful.toolbar.force` or multiple open projects, so visual QA must
  cover that mode before judging the cards.
- `RecentProject.ColorN.MainToolbarGradientStart` now points at each group's
  `grad-gN-bg`; whether that tint is strong enough is a visual-QA decision, not
  a structural one.
- Next: capture with the colorful toolbar forced (or with two projects open),
  tune the tint, then freeze the palette and update the public contract counts.

## Decisions needed before implementation

- Confirm `ProjectGradients` for all seven themes in 2.2.0 (recommended) versus
  a Nord-only prototype.
- Confirm whether the Marketplace screenshot refresh is part of 2.2.0 or a
  separate docs PR.
- Confirm whether the duplicate root `META-INF/plugin.xml` cleanup ships in
  2.2.0 or a later technical release.
