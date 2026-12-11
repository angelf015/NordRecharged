# Nord Recharged 2.1.1 — QA evidence

**Baseline:** 2.1.0; this pass covers the **2.1.1** island-border fix. The seven
theme screenshots in `docs/` were refreshed from a clean IntelliJ IDEA
Community 2023.3 sandbox.

## Automated validation

```text
python3 scripts/validate_themes.py
./gradlew clean build
./gradlew verifyPlugin -PplatformVersion=2023.3
./gradlew verifyPlugin -PplatformVersion=2024.3
./gradlew verifyPlugin -PplatformVersion=2025.3
./gradlew verifyPlugin -PplatformVersion=2026.3
```

Current status: all checks pass; the verifier reports **Compatible** on all four
IntelliJ versions. The contrast suite covers **679 UI pairs**, including the
island border and inactive-alpha checks.

## Island-border validation

- Every theme defines an `islandBorder` color at about **1.55:1** against
  `bgPrimary`:
  - Nord Dark `#475163`, Nord Light `#BDC2CB`, OLED `#2F2F2F`
  - Nordic Dark `#3E4757`, Nordic Light `#BBC2D1`
  - OneNord Dark `#485162`, OneNord Light `#B8C2D1`
- `Island.borderColor` points at `islandBorder` in all seven themes.
- `Island.inactiveAlpha` is **0.56**, so borders remain visible when the window
  loses focus.
- OneNord previously used `panelColor`, which matched the island background and
  made the border invisible.
- Nordic Dark is softer than before; Nord/Nordic Light are slightly stronger.
- All seven themes were reviewed from the clean 2023.3 captures.

## Screenshot matrix

| Area | Theme | Platform | Status |
|---|---|---|---|
| Editor | All seven | 2023.3 | Captured; files refreshed in `docs/*.png` |
| Editor | OLED | 2026.3 | Existing evidence in `docs/oled/qa/` |
| Settings | OLED | 2026.3 | Existing evidence in `docs/oled/qa/` |
| AI onboarding | OLED | 2026.3 | Existing evidence in `docs/oled/qa/` |
| Notifications | OLED | 2026.3 | Existing evidence in `docs/oled/qa/` |
| Home | OLED | 2026.3 | Existing evidence in `docs/oled/qa/` |
| Debug console | OLED | 2026.3 | Existing evidence in `docs/oled/qa/` |
| Terminal ANSI | OLED | 2026.3 | Existing evidence in `docs/oled/qa/` |
| Git log / editor Git | OLED | 2026.3 | Existing evidence in `docs/oled/qa/` |

## Remaining gaps

- **Windows/Linux:** not captured on this macOS pass.
- **AI chat:** requires Junie sign-in; onboarding is captured, chat is not.
- **Notification hover/selection:** hover and selection states are not captured.
- **Breakpoint variables and frames:** the Debug console is captured, but not
  breakpoint variables or frames.
- **Dedicated file-color scopes:** not configured in the sandbox.
- **ProjectGradients:** draft prototype in PR #10. The structure and validation
  are complete, but the visual benefit in 2026.3 is not confirmed; keep the PR
  in draft and do not merge without manual QA.

## Reproduce

```bash
python3 scripts/validate_themes.py
./gradlew clean build
for v in 2023.3 2024.3 2025.3 2026.3; do
  ./gradlew verifyPlugin -PplatformVersion="$v"
done

OUT_DIR=/tmp/nord-qa-2.1.1 ./scripts/capture-screenshots.sh all
```

The capture script currently produces editor screenshots; Home, notifications,
and debugger states need a dedicated capture flow or manual evidence.
