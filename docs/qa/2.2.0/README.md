# Nord Recharged 2.2.0 — QA evidence

**Baseline:** 2.1.0 (`main` at `14e0117`). The theme screenshots in `docs/`
were refreshed from this pass on 2023.3.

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
IntelliJ versions. The contrast suite covers 672 UI pairs at 2.1.0.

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

## Contrast review

The 2.1.0 pass fixed the Nord Light borders and text roles, the OneNord Dark
ComboBox and debugger text, selection roles, scrollbars, line coverage, and
Markdown code fences. The refreshed Nord Light and OneNord Dark screenshots were
reviewed manually; no visible regression was found.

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

OUT_DIR=/tmp/nord-qa-2.2.0 ./scripts/capture-screenshots.sh all
```

The capture script currently produces editor screenshots; Home, notifications,
and debugger states need a dedicated capture flow or manual evidence.
