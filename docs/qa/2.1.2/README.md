# Nord Recharged 2.1.2 — button QA

**Baseline:** 2.1.1. This pass fixes the Settings-dialog buttons and adds
button-specific contrast checks.

## Findings

- Regular button borders measured **1.00–1.28:1** against the button fill.
  Nordic Light used the same color for fill and border, so the border was
  invisible; the light themes were nearly flat.
- Default-button focus rings measured **1.03–1.48:1** in five themes, making
  the focused/default button hard to identify.

## Fix

- Added a `buttonBorder` semantic color to all seven themes, tuned to about
  **1.5:1** against the regular button fill:
  - Nord Dark `#5D6779`, Nord Light `#B1B6BF`, OLED `#353535`
  - Nordic Dark `#5D6779`, Nordic Light `#A4AAB8`
  - OneNord Dark `#6A717F`, OneNord Light `#A9B2BF`
- Pointed `Button.borderColor`, `startBorderColor`, and `endBorderColor` at
  `buttonBorder`.
- Raised regular-button focus rings to **4.31–9.21:1** and default-button
  focus rings to **3.10–10.50:1** (using `fgPrimary` or `bgPrimary` against the
  button fill).
- The default button keeps the theme accent and readable foreground; the
  Cancel/Apply buttons now have a visible outline.

## Contrast results

| Theme | Button border | Regular focus | Default focus |
|---|---:|---:|---:|
| Nord Dark | 1.51 | 4.31 | 6.24 |
| Nord Light | 1.51 | 7.45 | 3.50 |
| OLED | 1.50 | 9.21 | 10.50 |
| Nordic Dark | 1.51 | 4.31 | 7.29 |
| Nordic Light | 1.50 | 8.06 | 4.35 |
| OneNord Dark | 1.50 | 4.76 | 3.10 |
| OneNord Light | 1.51 | 7.09 | 4.50 |

The UI contrast suite now covers **700 pairs**, including button border,
regular-button focus, and default-button focus.

## Evidence

Settings screenshots on IntelliJ IDEA Ultimate 2026.3:

- `settings-2026-nord-dark.png`
- `settings-2026-nord-light.png`
- `settings-2026-nordic-light.png`
- `settings-2026-onenord-light.png`

All seven themes were also inspected in the clean 2023.3 pass before the
2026.3 representative captures. The remaining 2026.3 dark-theme captures
(OLED, Nordic Dark, OneNord Dark) are similar in structure and remain optional
for a later pass.

## Remaining gaps

- Windows/Linux captures.
- 2026.3 Settings captures for OLED, Nordic Dark, and OneNord Dark.
- AI chat, notification hover/selection, breakpoint variables, and dedicated
  file-color scopes remain pending from the earlier QA plan.

## Reproduce

```bash
python3 scripts/validate_themes.py
./gradlew clean build
for v in 2023.3 2024.3 2025.3 2026.3; do
  ./gradlew verifyPlugin -PplatformVersion="$v"
done
```
