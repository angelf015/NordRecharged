# Nord Recharged 1.9.0 — Technical Scope

- **Status:** Implemented
- **Release theme:** Full UI Coverage 2.0
- **Target version:** 1.9.0 (minor)
- **Baseline:** 1.8.1, published on JetBrains Marketplace
- **Last updated:** 2026-12-07

## Implementation result

- All six schemes expose **649 attributes**, with identical order and
  `baseAttributes`.
- All six themes expose **638 flattened UI keys** and **27 icon keys**.
- **214 new UI color keys** were added across the planned Tier 1 and Tier 2
  surfaces.
- **18 editor attributes** were added to every scheme.
- The validator checks **372 UI foreground/background pairs** in addition to
  editor contrast.
- The release workflow now supports dry runs, concurrency, GitHub Releases, and
  the contrast-report fix.

## 1. Summary

1.9.0 closes the consistency gaps left after 1.8.1 and expands the themes
beyond editor syntax into the modern IntelliJ UI: welcome screen, notifications,
tooltips, badges, AI/help surfaces, VCS, editor chrome, tabs, and status bar.

The release also adds the missing 2026.3 editor attributes, extends automated
contrast checks to UI colors, and hardens the tag-driven release workflow.

No theme IDs, theme names, or existing color keys are renamed or removed. The
release is backward compatible.

## 2. Goals

1. Enforce real parity across all six themes for editor attribute names, order,
   `baseAttributes`, UI keys, and icon keys.
2. Add a prioritized package of modern UI color keys (Tier 1 and Tier 2 below).
3. Add the 18 editor attributes present in the 2026.3 base schemes but missing
   from all six Nord Recharged schemes.
4. Extend accessibility validation from editor text to UI text and states.
5. Fix and harden the release workflow, including the pending contrast-report
   fix, dry-run publishing, GitHub Releases, and dependency updates.
6. Update Marketplace assets and documentation to match the new coverage.

## 3. Non-goals and deferred work

The following are explicitly **out of scope for 1.9.0**:

- New themes: OLED, High Contrast, colorblind-friendly variants.
- Runtime plugin settings (italic comments toggle, contrast boost, accent picker).
- Migration to IntelliJ Platform Gradle Plugin 2.x.
- IntelliJ 2027.1 compatibility work; wait for the platform release.
- Localization beyond the existing `README.es.md`.
- Telemetry, analytics, or crash reporting.
- Automated visual-regression screenshots.
- Removing the duplicate root `META-INF/plugin.xml`; tracked as technical debt.
- Tier 3 UI coverage (controls and niche/Ultimate panels).

These items remain in the post-1.9.0 backlog at the end of this document.

## 4. Baseline and findings

Baseline checked against the six schemes, the six UI themes, and the IntelliJ
2026.3 platform resources (`expUI`, `Islands`, `Darcula`).

| Area | 1.8.1 state | Finding |
|---|---|---|
| Editor attributes | 631 per scheme | Same names in all six; order differs (Nordic first difference at index 319, OneNord at index 0) |
| `baseAttributes` | Enforced dark/light per family | OneNord lacks 63 `baseAttributes` present in Nord/Nordic |
| UI top-level keys | 59, identical across six | Already enforced globally |
| UI nested keys | 424, identical across six | Already enforced globally |
| Icon keys | Nord/Nordic 27; OneNord 8 | OneNord lacks 19 `ColorPalette` keys; only family parity is enforced |
| Typography | Enforced dark/light per family | Family-specific: Nordic differs in 44 attributes and OneNord in 53 versus Nord |
| Release metadata | 1.8.1 in Gradle, plugin.xml, README, CHANGELOG | Already checked by the validator |
| CI matrix | 2023.3, 2024.3, 2025.3, 2026.3 | All passing |
| Release workflow | Pending fix `8b9f5e3` | Contrast report is deleted by `clean build` before upload |

### Decisions taken

- **Typography remains family-specific.** Nordic console styles and OneNord
  italic/bold choices are intentional. The validator keeps dark/light typography
  parity within each family; documentation will stop claiming global typography
  parity.
- **Tier 2 may slip to 1.9.1** if needed. Tier 1 is the release gate.
- **No new themes in 1.9.0.** A seventh theme would require a validator model
  change and a full QA pass.
- **No Gradle plugin 2.x migration in 1.9.0.** It is a separate technical task.

## 5. Work packages

### WP1 — Cross-family parity contract (P0)

**Why:** For editor attributes and icon keys, the current validator proves
dark/light parity inside a family, but not parity across all six themes. UI key
parity is already global. OneNord already differs in order, inheritance, and icon
mappings.

**Tasks:**

1. Define the canonical editor attribute order using
   `resources/colors/nord-recharged-dark.xml`.
2. Reorder the other five schemes to the canonical order without changing values.
3. Add the 63 missing `baseAttributes` to OneNord dark/light using the
   Nord/Nordic mapping; preserve OneNord's explicit colors and font choices.
4. Add the 19 missing `ColorPalette` icon keys to OneNord dark/light. Map them to
   OneNord palette aliases instead of copying Nord hex values.
5. Extend `scripts/validate_themes.py` with global checks:
   - identical attribute name/order sequence across all six schemes;
   - identical `baseAttributes` mapping across all six schemes;
   - identical `icons` key set across all six themes;
   - keep the existing global UI key checks and family-level typography checks.
6. Update `docs/THEME_ARCHITECTURE.md` to state that typography is
   family-specific while names, order, inheritance, UI keys, and icon keys are
   global.

**Files:**

- `resources/colors/*.xml`
- `resources/theme/onenord-*.theme.json`
- `scripts/validate_themes.py`
- `docs/THEME_ARCHITECTURE.md`

**Acceptance:**

- All six schemes have identical attribute names, order, and `baseAttributes`.
- All six themes have identical UI keys (638 flattened after WP2) and 27 icon keys.
- `python3 scripts/validate_themes.py` passes with the new global checks.
- OneNord visual QA shows no unintended typography changes.

### WP2 — UI coverage 2.0 (P1)

**Why:** Missing UI keys fall back to the parent Islands theme. This is most
visible on recent-project cards, welcome-screen controls, notifications,
tooltips, badges, AI/help panels, and VCS surfaces.

The target list comes from the 2026.3 `expUI`, `Islands`, and `Darcula` themes,
filtered to color-valued keys in visible components. Structural keys (UI class
names, insets, icons, booleans) are not copied.

#### Tier 1 — required for 1.9.0 (136 keys)

| Area | Candidate keys | Examples |
|---|---:|---|
| Recent projects / welcome cards | 27 | `RecentProject.Color1..9`, avatar gradients |
| Notifications | 25 | `Notification.MoreButton.*`, `Notification.Shadow.*`, `Notification.WelcomeScreen.separatorColor` |
| Got It tooltips | 24 | `GotItTooltip.background`, `*.foreground`, `codeBackground`, `imageBorderColor` |
| Tooltips | 17 | `Tooltip.Actions.*`, `Tooltip.Learning.*`, `Tooltip.background/foreground` |
| Badges | 16 | `Badge.*` background/foreground states |
| AI / help surfaces | 14 | `HelpBrowser.AiEditor.background`, `HelpBrowser.UserMessage.*`, snippet colors |
| VCS | 13 | `VersionControl.Log.Commit.Reference.foreground`, `VersionControl.HgLog.*` |

#### Tier 2 — target, may slip to 1.9.1 (76 candidate entries: 75 colors + 1 tab style)

| Area | Candidate keys | Examples |
|---|---:|---|
| Editor chrome | 12 | `Editor.SearchField.background`, `Editor.ToolTip.*`, `Editor.Notification.*` |
| Parameter info | 8 | `ParameterInfo.background/foreground` |
| Main toolbar | 7 | `MainToolbar.Icon.*`, `MainToolbar.Dropdown.*` |
| Status bar | 6 | `StatusBar.Breadcrumbs.*`, `StatusBar.Widget.*` |
| Validation tooltips | 6 | `ValidationTooltip.error/warning*` |
| Main window tabs | 6 | `MainWindow.Tab.foreground/hover/selectedInactive` |
| Search Everywhere | 5 | `SearchEverywhere.Advertiser.*`, `List.separatorColor` |
| Welcome screen controls | 5 | `WelcomeScreen.Projects.actions.*`, `Frame.DisclosureButton.*` |
| Debugger | 4 | `Debugger.EvaluateExpression.background` |
| Popups | 4 | `Popup.Header.inactiveBackground`, `Popup.Toolbar.borderColor` |
| Speed search | 4 | `SpeedSearch.background/border/foreground/error` |
| Tabbed pane | 3 (+1 style) | `TabbedPane.disabledForeground`, `focusColor`, `disabledUnderlineColor`; optional `tabFillStyle` |
| Editor tabs | 3 | compact insets and underline height |
| Completion popup | 2 | `CompletionPopup.Advertiser.*` |

#### Tier 3 — deferred (173 keys)

- Controls: `Component`, `Link`, `Label`, `Menu`, `MainMenu`, `MenuBar`,
  `CheckBox`, `RadioButton`, `ComboBox`, `TextField`, `TextArea`,
  `PasswordField`, `FormattedTextField`, `Spinner`, `Slider`, `ProgressBar`,
  `List`, `TableHeader`, `Tree`, `ScrollBar`, `OptionPane`, `Shortcut`,
  `TitlePane`, `DragAndDrop`, `SegmentedButton`.
- Niche/Ultimate: `Profiler`, `CompilationCharts`, `PackageSearch`, `Review`,
  `OpenTelemetry`, `UIDesigner`, `Recap`, `LineProfiler`, `FlameGraph`.
- New UI welcome gradients: `ProjectGradients` (172 keys plus roughly 49 named
  gradient colors per theme). This is a separate visual subsystem and needs
  dedicated gradient QA; it is deferred rather than partially copied.

**Implementation rules:**

- Add every key to all six themes in the same order.
- Prefer semantic aliases (`bgPrimary`, `fgPrimary`, `accentPrimary`,
  `borderPrimary`, etc.) over raw hex values.
- Respect each family's dark/light palette; do not copy Darcula values.
- Skip keys that require transparent or image backgrounds unless the theme can
  resolve them statically.
- Update the expected UI counts in `README.md`, `README.es.md`, and
  `docs/THEME_ARCHITECTURE.md` after the final list is frozen.

**Acceptance:**

- Tier 1 complete; Tier 2 complete or explicitly deferred to 1.9.1.
- Every key exists in all six themes; no unresolved color references.
- UI nested-key count increases by at least the Tier 1 total.
- Manual screenshots for welcome screen surfaces covered by Tier 1/Tier 2,
  notifications, tooltips, tabs, status bar, VCS log, AI/help, and docs popup.
  `ProjectGradients` is explicitly excluded.

### WP3 — Editor attribute coverage (P1)

**Why:** The 2026.3 base schemes define 18 attributes that none of the six
schemes currently expose.

**Attributes to add:**

- Documentation: `DOC_CODE_BLOCK`, `DOC_CODE_INLINE`, `DOC_TIPS_SHORTCUT`.
- Inlay hints: `INLAY_TEXT_WITHOUT_BACKGROUND`,
  `INLAY_BUTTON_DEFAULT`, `INLAY_BUTTON_FOCUSED`, `INLAY_BUTTON_HOVERED`.
- Markup and templates: `MATCHED_TAG_NAME`, `JS.JSX_CLIENT_COMPONENT`,
  `QUTE_BACKGROUND`.
- Go: `GO_LOCAL_CONSTANT`, `GO_PACKAGE_EXPORTED_CONSTANT`,
  `GO_PACKAGE_LOCAL_CONSTANT`.
- Groovy/Gherkin: `GROOVY_KEYWORD`, `GHERKIN_PYSTRING`.
- Semantic aliases: `INSTANCE_FIELD_ATTRIBUTES`, `STATIC_FIELD_ATTRIBUTES`,
  `CUSTOM_NUMBER_ATTRIBUTES`.

**Tasks:**

1. Mirror the platform scheme structure for each key, including
   `baseAttributes` where the platform uses them.
2. Choose family-specific foreground/background/font/effect values using the
   existing semantic palette.
3. Add the keys to all six schemes in canonical order.
4. Extend the validator's required-attribute list and document the new count
   (631 → 649 per scheme).
5. Update README, README.es, `docs/THEME_ARCHITECTURE.md`, and CHANGELOG.

**Acceptance:**

- All six schemes expose 649 attributes.
- Validator passes with the new required keys.
- Visual QA covers docs popup, inlay buttons, matched tags, JSX client
  components, Qute templates, Go constants, Groovy keywords, Gherkin strings, and
  semantic field/number attributes.

### WP4 — Accessibility 3.0 (P1)

**Why:** The current contrast report covers editor attributes only. Missing UI
keys and UI states can still produce low-contrast text.

**Tasks:**

1. Add UI contrast checks for explicit foreground/background pairs:
   - base `*` colors; `Label`, `Button`, `Menu`, `MenuItem`, `Popup`,
     `ToolTip`, `Notification`, `StatusBar`, `TextField`, `TextArea`, `List`,
     `Tree`, `Table`, `EditorTabs`, `SearchEverywhere`, `CompletionPopup`,
     `GotItTooltip`, `ValidationTooltip`;
   - selected, hover, and disabled states where both colors resolve.
2. Apply thresholds:
   - primary UI text: **4.5:1**;
   - secondary UI text: **3.0:1** minimum;
   - selected foreground/background: **4.5:1**;
   - focus/border indicators: **3.0:1** where statically resolvable;
   - disabled/decorative elements: documented exceptions.
3. Extend `build/reports/theme-contrast.md` with a UI section, per-theme summary,
   and explicit exception list.
4. Update `docs/ACCESSIBILITY.md` with the new UI rules, limitations (alpha,
   transparency, image backgrounds), and remediation guidance.

**Acceptance:**

- No non-decorative UI text below 3:1; primary UI roles at or above 4.5:1.
- Report includes editor and UI checks with pass/review/fail counts.
- Documented exceptions are explicit and reproducible.

### WP5 — Release and CI hardening (P1/P2)

**Why:** 1.8.1 published correctly, but the run ended red because the contrast
report was deleted by `clean build`. The workflow also needs safer manual runs
and a repository release.

**Tasks:**

1. Keep the pending `8b9f5e3` fix that regenerates the contrast report before
   upload.
2. Update GitHub Actions to the current major versions and remove Node 20
   deprecation warnings.
3. Add a `workflow_dispatch` input `publish` (default `false`). Manual runs build,
   verify, sign, and upload artifacts but do not publish unless requested.
4. Add a `concurrency` group to cancel superseded release runs.
5. Create a GitHub Release with the signed ZIP and the matching CHANGELOG
   section.
6. Add Dependabot for GitHub Actions and Gradle dependencies.
7. Keep the tag/version consistency check and extend it if needed.
8. Do not change Marketplace secrets. `CERTIFICATE_CHAIN`, `PRIVATE_KEY`,
   `PRIVATE_KEY_PASSWORD`, and `PUBLISH_TOKEN` are already configured.

**Files:**

- `.github/workflows/build.yml`
- `.github/workflows/release.yml`
- `.github/dependabot.yml` (new)
- `scripts/release.py` (only if release-note extraction needs it)

**Acceptance:**

- CI is green on 2023.3, 2024.3, 2025.3, and 2026.3.
- A manual dry run with `publish=false` produces artifacts and no Marketplace
  upload.
- A `v1.9.0` tag publishes the signed plugin and creates a GitHub Release.
- No secret is printed or committed.

### WP6 — Marketplace and documentation (P2)

**Tasks:**

1. Add `resources/META-INF/pluginIcon_dark.svg`.
2. Update `README.md` and `README.es.md`:
   - What's new in 1.9.0;
   - new attribute/UI counts;
   - compatibility and installation notes.
3. Add 2026.3 screenshots for welcome screen, notifications, AI/help, docs
   popup, inlay hints, and VCS log.
4. Update `CHANGELOG.md`, `resources/META-INF/plugin.xml` change notes, and
   `docs/THEME_QA.md`.
5. Update `docs/THEME_ARCHITECTURE.md` and `docs/ACCESSIBILITY.md` with the new
   contracts and counts.
6. Refresh the Marketplace description if the coverage bullets change.

**Acceptance:**

- Documentation counts match the validator output.
- All referenced screenshots exist.
- CHANGELOG, plugin.xml change notes, README, and Gradle version are aligned
  before the release commit.

## 6. Validation and QA

### Automated

```bash
python3 scripts/validate_themes.py
./gradlew clean build --no-daemon
./gradlew verifyPlugin -PplatformVersion=2023.3 --no-daemon
./gradlew verifyPlugin -PplatformVersion=2024.3 --no-daemon
./gradlew verifyPlugin -PplatformVersion=2025.3 --no-daemon
./gradlew verifyPlugin -PplatformVersion=2026.3 --no-daemon
```

### Manual QA matrix

- [ ] Welcome screen and recent-project cards, all six themes.
- [ ] Notification popups and notification tool window.
- [ ] Got It tooltips, validation tooltips, and regular tooltips.
- [ ] Editor tabs, main window tabs, and status bar.
- [ ] Search Everywhere and completion popup.
- [ ] VCS log and commit details.
- [ ] Debugger variables and evaluate expression.
- [ ] AI/help panel and docs popup.
- [ ] Inlay hints and inlay buttons.
- [ ] Light/dark switching and selected/hover/disabled states.

## 7. Release checklist

1. Finish WP1–WP4 and update documentation (WP6).
2. Run the full validation matrix.
3. Update `CHANGELOG.md` and `resources/META-INF/plugin.xml` change notes.
4. Commit all theme, validator, workflow, and documentation changes.
5. Run `python3 scripts/release.py 1.9.0 --dry-run`.
6. Run `python3 scripts/release.py 1.9.0 --commit --tag`.
7. Run `./gradlew clean build verifyPlugin` one final time.
8. Push `main` and `v1.9.0` **only after explicit confirmation**.
9. Watch the Release Plugin workflow: build, verify, sign, publish, GitHub
   Release.
10. Verify the Marketplace listing and update screenshots/description if needed.

## 8. Estimates

| Work package | Estimate |
|---|---:|
| WP1 — parity contract | 1 day |
| WP2 — Tier 1 UI coverage | 1.5–2 days |
| WP2 — Tier 2 UI coverage | 1 day |
| WP3 — editor attributes | 0.5 day |
| WP4 — accessibility 3.0 | 1–1.5 days |
| WP5 — release/CI hardening | 1 day |
| WP6 — Marketplace/docs | 0.5–1 day |
| **Total** | **6–8 working days** |

Estimates assume the UI key list is generated from the 2026.3 reference themes
and reviewed before editing; they do not include Marketplace review time.

## 9. Risks and mitigations

| Risk | Mitigation |
|---|---|
| Copying platform keys blindly causes visual regressions | Use semantic aliases, review each group, capture screenshots |
| Adding `baseAttributes` to OneNord changes typography | Diff each attribute, preserve explicit OneNord styles, visual QA |
| UI contrast checks produce false positives due to alpha/transparency | Only check statically resolvable pairs; document exceptions |
| Scope creep from Tier 3 | Freeze Tier 1/Tier 2 lists; defer Tier 3 |
| Release workflow changes break publishing | Dry run with `publish=false`; test tag flow on a release candidate |
| Tag points to a commit without the workflow fix | Release only after all workflow changes are committed and pushed |

## 10. Definition of done

- [ ] Global parity checks pass for attributes, `baseAttributes`, UI keys, and
      icon keys.
- [ ] 649 editor attributes per scheme.
- [ ] Tier 1 UI coverage complete; Tier 2 complete or explicitly deferred.
- [ ] UI contrast report is clean or exceptions are documented.
- [ ] CI passes on all four IntelliJ versions.
- [ ] README, README.es, CHANGELOG, plugin.xml, and docs are aligned.
- [ ] Release workflow dry run succeeds.
- [ ] 1.9.0 is signed, published, and linked to a GitHub Release.

## 11. Deferred backlog (post-1.9.0)

- **Nord Recharged OLED** dark-only theme.
- **High Contrast** variant.
- **Colorblind-friendly** diff palette.
- Runtime settings for italic comments, contrast, or accent selection.
- Tier 3 UI coverage (controls and niche/Ultimate panels).
- Migration to IntelliJ Platform Gradle Plugin 2.x.
- IntelliJ 2027.1 compatibility and `until-build` update.
- Remove the duplicate root `META-INF/plugin.xml` and keep a single source of
  truth for release metadata.
- Automated screenshot/visual-regression checks.
- Additional localization.

## Appendix A — Proposed CHANGELOG entry (draft)

```markdown
## [1.9.0] - 2026-12-XX

### Added
- Modern UI coverage for recent-project cards, notifications, Got It tooltips,
  tooltips, badges, AI/help surfaces, VCS, editor chrome, tabs, and status bar.
- 18 editor attributes from the 2026.3 base schemes, including documentation
  code blocks, inlay buttons, matched tags, JSX client components, Qute, Go
  constants, Groovy keywords, and semantic fields/numbers.
- UI contrast validation in the generated accessibility report.

### Changed
- Global parity validation now covers editor attribute order,
  `baseAttributes`, and icon keys across all six themes.
- Documentation now distinguishes global structure parity from family-specific
  typography.
- GitHub Actions updated; release workflow supports dry runs, concurrency, and
  GitHub Releases.

### Fixed
- OneNord now declares the same 63 `baseAttributes` and 19 `ColorPalette` icon
  keys as Nord/Nordic.
- Release workflow no longer loses the contrast report after `clean build`.

### Technical
- 649 editor attributes per scheme.
- Tier 1 UI coverage complete; Tier 2 completed or deferred to 1.9.1.
- CI matrix: IntelliJ 2023.3, 2024.3, 2025.3, and 2026.3.
```
