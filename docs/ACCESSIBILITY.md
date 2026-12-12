# Accessibility and contrast

Nord Recharged uses automated contrast checks in CI for both editor attributes
and UI text.

## Editor thresholds

- Primary and semantic text roles (keywords, strings, numbers, types,
  functions, text): **4.5:1** minimum.
- Comments: **3.5:1** minimum.
- Inlay and parameter hints: **4.0:1** minimum.
- Selection foreground/background: **4.5:1** minimum.
- All other non-decorative text: **3.0:1** minimum.

## UI thresholds

- Primary UI text (labels, buttons, menus, notifications, status bar, text
  fields, tabs, tooltips, parameter info, badges): **4.5:1** minimum.
- Secondary UI text (advertisers, info labels, step numbers, secondary actions,
  VCS references, debugger metadata): **3.0:1** minimum.
- Selected foreground/background pairs and links: **4.5:1** minimum.
- Focus indicators: **3.0:1** where statically resolvable.
- Structural island borders: **1.5:1** active against the island background,
  with `Island.inactiveAlpha` at **0.56** so they remain visible when the
  window loses focus without becoming dominant.
- Regular button borders: **1.5:1** against the button fill via `buttonBorder`.
- Button focus rings: **3.0:1** against the button fill, including the default
  button.
- Disabled and decorative states are excluded from the hard threshold and are
  documented as intentional exceptions.

The UI checks resolve semantic aliases through the theme `colors` section and
skip transparent or partially transparent colors, where contrast depends on the
underlying surface.

## Decorative exceptions

The following are intentionally allowed below the text thresholds:

- Indent/coverage markers, line numbers, whitespace, carets, tearlines.
- Punctuation and operators.
- Disabled, excluded, unresolved, expired, and inactive elements.
- Notification shadows and overlay alpha values.
- Console black in light themes.

## Report

`python3 scripts/validate_themes.py` writes:

```
build/reports/theme-contrast.md
```

The report lists editor pairs below 4.5:1 and UI pairs below their configured
minimum, with per-theme pass/fail counts so intentional decorative cases can be
reviewed separately.

## Color blindness

The themes keep distinct search, selection, occurrence, and diff backgrounds,
but the diff palette still uses red/green semantics. A dedicated
colorblind-friendly variant is not shipped in 1.9.0; test with a simulator
before changing diff colors.

## High contrast

No separate high-contrast variant is shipped in 1.9.0. The normal themes keep
non-decorative editor text at or above 3:1, primary editor roles at or above
4.5:1, and the same thresholds for primary UI text.
