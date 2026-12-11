# Theme QA checklist

Use this checklist before publishing a release or merging a visual change.

## Automated checks

```bash
python3 scripts/validate_themes.py
./gradlew clean build verifyPlugin
```

The validator checks XML/JSON structure, global attribute order and
`baseAttributes`, icon parity, color references, language coverage, editor and
UI contrast, UI key parity, and release metadata. It also writes
`build/reports/theme-contrast.md`.

## Theme matrix

Test each theme in both UI and editor form:

- [ ] Nord Recharged Dark
- [ ] Nord Recharged Light
- [ ] Nord Recharged OLED
- [ ] Nordic Recharged Dark
- [ ] Nordic Recharged Light
- [ ] OneNord Dark Recharged
- [ ] OneNord Light Recharged

The OLED variant is dark-only and has additional QA evidence in
[`docs/oled/QA.md`](oled/QA.md). The current cross-theme evidence and remaining
gaps are tracked in [`docs/qa/2.1.1/README.md`](qa/2.1.1/README.md).

## Languages

- [ ] Java
- [ ] Kotlin
- [ ] Python
- [ ] JavaScript / TypeScript
- [ ] Go
- [ ] Rust
- [ ] PHP
- [ ] Ruby
- [ ] C / C++
- [ ] CSS / HTML / XML
- [ ] Markdown
- [ ] SQL (IntelliJ IDEA Ultimate)
- [ ] JSON
- [ ] YAML
- [ ] Properties / Shell

## Editor states

- [ ] Caret and selection
- [ ] Inactive selection
- [ ] Search result and text search result
- [ ] Matched brace
- [ ] Identifier under caret / occurrences
- [ ] Inlay hints and parameter hints
- [ ] Folded text
- [ ] Indent guides and selected indent guide
- [ ] Line numbers and whitespace
- [ ] Diff: inserted, deleted, modified, conflict
- [ ] VCS annotations
- [ ] TODO, warnings, errors
- [ ] Debugger: variables, frames, breakpoints
- [ ] Console and terminal ANSI colors
- [ ] Markdown code blocks and links

## UI states

- [ ] Main window and Islands
- [ ] Tool windows, stripes, and headers
- [ ] Tabs and editor tabs
- [ ] Menus, popups, and completion
- [ ] Search Everywhere
- [ ] Notifications, Got It tooltips, and regular tooltips
- [ ] Badges and recent-project cards
- [ ] AI/help panel and documentation popup
- [ ] Parameter info and validation tooltips
- [ ] Buttons, checkboxes, radio buttons
- [ ] Text fields, combo boxes, tables, trees, lists
- [ ] Status bar and run widget
- [ ] Welcome screen and project view
- [ ] Debugger variables and evaluate expression
- [ ] Disabled, hovered, focused, and selected states

## Accessibility

- [ ] Primary text meets at least 4.5:1
- [ ] Comments and secondary text are readable
- [ ] Inlay and parameter hints are readable
- [ ] Diff colors are distinguishable with a colorblind simulator
- [ ] Focus indicators are visible
- [ ] High-contrast mode is usable

## Documentation and assets

- [ ] README screenshots updated
- [ ] `What's new` and CHANGELOG updated
- [ ] Plugin description and change notes updated
- [ ] Version and artifact paths match
- [ ] Demo project and capture script updated if needed
