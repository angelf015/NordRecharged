# Accessibility and contrast

Nord Recharged uses automated contrast checks in CI.

## Thresholds

- Primary and semantic text roles (keywords, strings, numbers, types,
  functions, text): **4.5:1** minimum.
- Comments: **3.5:1** minimum.
- Inlay and parameter hints: **4.0:1** minimum.
- Selection foreground/background: **4.5:1** minimum.
- All other non-decorative text: **3.0:1** minimum.

## Decorative exceptions

The following are intentionally allowed below the text thresholds:

- Indent/coverage markers, line numbers, whitespace, carets, tearlines.
- Punctuation and operators.
- Disabled, excluded, unresolved, expired, and inactive elements.
- Console black in light themes.

## Report

`python3 scripts/validate_themes.py` writes:

```
build/reports/theme-contrast.md
```

The report lists every foreground/background pair below 4.5:1, so intentional
decorative cases can be reviewed separately.

## Color blindness

The themes keep distinct search, selection, occurrence, and diff backgrounds,
but the diff palette still uses red/green semantics. A dedicated
colorblind-friendly variant is not shipped in 1.8.1; test with a simulator
before changing diff colors.

## High contrast

No separate high-contrast variant is shipped in 1.8.1. The normal themes now
avoid non-decorative text below 3:1 and keep the primary roles at or above
4.5:1.
