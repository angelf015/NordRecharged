<div align="center">

# 🎨 Nord Recharged

### Beautiful Arctic-inspired color themes for IntelliJ IDEA

**English** | [Español](README.es.md)

![Nord Recharged](docs/marketplace/banner.png)

[![Version](https://img.shields.io/badge/version-1.9.0-88C0D0.svg?style=flat-square)](https://github.com/angelf015/NordRecharged/releases)
[![Marketplace Downloads](https://img.shields.io/jetbrains/plugin/d/33028-88C0D0.svg?style=flat-square)](https://plugins.jetbrains.com/plugin/33028-nord-recharged)
[![Rating](https://img.shields.io/jetbrains/plugin/r/rating/33028-81A1C1.svg?style=flat-square)](https://plugins.jetbrains.com/plugin/33028-nord-recharged)
[![IntelliJ](https://img.shields.io/badge/IntelliJ-2023.3+-81A1C1.svg?style=flat-square)](https://www.jetbrains.com/idea/)
[![License](https://img.shields.io/badge/license-MIT-A3BE8C.svg?style=flat-square)](LICENSE)

_Seven carefully crafted themes combining the elegance of Nord with the familiarity of One Dark and the warmth of Nordic._

[Features](#features) • [Themes](#themes) • [Screenshots](#screenshots) • [Feature Gallery](#feature-gallery) • [Installation](#-installation) • [Usage](#-usage) • [Theme Comparison](#theme-comparison) • [Color Palette](#color-palette) • [Compatibility](#compatibility) • [Contributing](#contributing) • [Troubleshooting](#troubleshooting) • [Project Structure](#project-structure) • [Credits & Resources](#credits--resources)

</div>

---

## Features

Nord Recharged brings you seven complete themes covering both sides of the spectrum:

- **7 complete themes** - Dark and light variants for Nord, Nordic, and OneNord, plus the dark-only Nord Recharged OLED.
- **Nord-first palettes** - Built on the genuine Nord colors, the official OneNord palette, and the Nordic Neovim palette, with tuned contrast shades for each variant.
- **Islands UI compatible** - Fully tuned for JetBrains' modern New UI.
- **Java optimized** - Dedicated Java syntax attributes configured out of the box.
- **Beyond Java** - Kotlin, Python, JavaScript, TypeScript, XML/HTML, Markdown, SQL, JSON, YAML, and more.
- **Extended language coverage** - 649 editor attributes per theme, including documentation code blocks, inlay buttons, Go constants, Groovy, Qute, JSX client components, and semantic fields.
- **Modern UI coverage** - 638 flattened UI keys covering recent projects, notifications, tooltips, badges, AI/help, VCS, editor chrome, tabs, and status bar.
- **Eye-friendly** - Designed for long coding sessions with comfortable contrast.
- **Actively maintained** - Regular updates so themes keep working across IDE releases.

---

## What's new in 1.9.0

- **UI coverage 2.0**: 214 new UI color keys across recent-project cards, notifications, Got It tooltips, tooltips, badges, AI/help surfaces, VCS, editor chrome, tabs, status bar, debugger, parameter info, validation tooltips, and speed search.
- **Full editor coverage**: the six themes available in 1.9.0 expose 649 attributes, including the 18 attributes introduced by the 2026.3 base schemes.
- **True global parity**: all six 1.9.0 schemes share the same attribute order and `baseAttributes`; all six 1.9.0 themes share the same 638 flattened UI keys and 27 icon keys.
- **OneNord fixes**: 63 missing `baseAttributes`, 19 missing `ColorPalette` icon keys, and canonical attribute order.
- **UI accessibility**: contrast validation now covers UI foreground/background pairs, including hover, selected, and tooltip states.
- **Release hardening**: dry-run publishing, concurrency control, GitHub Releases, Dependabot, and the contrast-report fix.
- **Compatibility matrix**: CI builds and verifies against IntelliJ 2023.3, 2024.3, 2025.3, and 2026.3.

---

## Development preview: 2.0.0

- **Nord Recharged OLED**: dark-only, pure black editor, near-black chrome, and the Nord accent palette.
- **Gradle 9 + IntelliJ Platform Gradle Plugin 2.x**: the build, verifier, and `runIde` workflow are migrated to the current platform tooling.
- **QA**: editor, terminal, diff, Git log, Settings, and welcome screen are covered in [`docs/oled/QA.md`](docs/oled/QA.md); the 2026.3 editor, Settings, AI onboarding, Notifications, Home, and Debug console are also verified. AI chat after sign-in, recent-project gradients, breakpoint variables, dedicated file-color scopes, and Windows/Linux remain in the 2.0.0 QA backlog.

---

## Themes

### Nord Recharged Dark

> Pure Nord palette with a stronger semantic hierarchy.

**Perfect for:** fans of the original Nord theme who want more color separation without leaving the Nord palette.

- Keywords in bold blue; operators and delimiters in neutral gray.
- Types in teal, functions in cyan, annotations in orange.
- Fields and parameters in italic; locals in regular text.
- Distinct search, selection, matched-brace, and occurrence backgrounds.
- Brighter comments, line numbers, and inlay hints.
- Added coverage for Markdown, SQL, JSON, and YAML.
- Based on the official Nord JetBrains theme.

### Nord Recharged Light

> Inverted Nord palette for bright environments.

**Perfect for:** well-lit rooms and daytime coding.

- Same semantic hierarchy as the dark variant.
- Neutral operators, orange annotations, amber escapes, and readable hints.
- Fields and parameters in italic; function and class declarations in bold.
- Distinct search, selection, matched-brace, and occurrence backgrounds.
- Added coverage for Markdown, SQL, JSON, and YAML.

### Nordic Recharged Dark

> Nordic (Neovim) palette with darker backgrounds and Aurora accents.

**Perfect for:** users who want the Nordic Neovim look in IntelliJ.

- Darker Polar Night backgrounds (`#242933`, `#191D24`).
- Orange keywords, yellow types, and blue functions.
- Comments, parameters, and delimiters in italic.

### Nordic Recharged Light

> Inverted Nordic (Neovim) palette for bright environments.

**Perfect for:** users who want the Nordic look during the day.

- Soft Polar Night surfaces (`#ECEFF4`, `#E5E9F0`, `#D8DEE9`).
- Orange keywords, dark yellow types, and deep teal functions.
- Comments, parameters, and delimiters in italic.

### OneNord Dark Recharged

> Nord colors with a One Dark distribution.

**Perfect for:** Atom/VS Code One Dark users who enjoy a more colorful syntax.

- Purple keywords, just like One Dark.
- Yellow classes for better distinction.
- Red variables for instant recognition.
- Official OneNord palette by @rmehri01.

### OneNord Light Recharged

> One Light style with Nord palette.

**Perfect for:** One Light fans and lovers of vibrant light themes.

- Bright, saturated colors.
- Excellent contrast on light backgrounds.
- Official OneNord Light palette.

### Nord Recharged OLED

> Pure black OLED variant of the Nord family.

**Perfect for:** OLED displays, dark rooms, and users who want maximum contrast.

- Editor background `#000000`; panels `#0A0A0A` and elevated surfaces `#141414`.
- Borders `#2A2A2A` and selection `#1E2A38` keep the UI readable on pure black.
- Nord syntax accents and the full 649-attribute contract.
- Dark-only; there is no light counterpart.
- Available from the 2.0.0 development line.

---

## Seven themes at a glance

| Theme | Variant | Background | Keywords | Best for |
|---|---|---|---|---|
| **Nord Recharged Dark** | Dark | `#2E3440` | Blue `#81A1C1` | Nord purists |
| **Nord Recharged Light** | Light | `#ECEFF4` | Deep blue `#2F5F93` | Bright environments |
| **Nordic Recharged Dark** | Dark | `#242933` | Orange `#D08770` | Nordic Neovim users |
| **Nordic Recharged Light** | Light | `#ECEFF4` | Orange `#AE5036` | Nordic look in daylight |
| **OneNord Dark Recharged** | Dark | `#2E3440` | Purple `#C09AB8` | One Dark users |
| **OneNord Light Recharged** | Light | `#ECEFF4` | Purple `#8559A6` | One Light users |
| **Nord Recharged OLED** | Dark (OLED) | `#000000` | Blue `#81A1C1` | OLED displays |

---

## Screenshots

### Nord Recharged Dark

![Nord Recharged Dark](docs/nord-recharged-dark.png)

**Color highlights:**

- `public`, `class`, `void` → **Blue** `#81A1C1` (Bold)
- `UserService`, `String`, `List` → **Cyan/Turquoise** `#8FBCBB`
- `findById`, `ArrayList` → **Cyan** `#88C0D0`
- `"Nord Theme"` → **Green** `#A3BE8C`
- `100`, `42` → **Light purple** `#C0A0BA`
- `@Override` → **Orange** `#D79784`
- Operators → **Neutral gray** `#7A8799`
- `// comments` → **Muted gray** `#8592A6` (Italic)

### Nord Recharged Light

![Nord Recharged Light](docs/nord-recharged-light.png)

**Color highlights:**

- `public`, `class`, `void` → **Deep Blue** `#2F5F93` (Bold)
- `findById`, `ArrayList` → **Blue** `#446EA2`
- `"Nord Theme"` → **Green** `#4C7736`
- `100`, `42` → **Purple** `#905890`
- `@Override` → **Orange** `#AE5036`
- Operators → **Neutral gray** `#7A8799`
- `// comments` → **Muted gray** `#5E626C` (Italic)

### Nordic Recharged Dark

![Nordic Recharged Dark](docs/nordic-recharged-dark.png)

**Color highlights:**

- `public`, `class`, `void` → **Orange** `#D08770`
- `UserService`, `String`, `List` → **Yellow** `#EBCB8B`
- `findById`, `ArrayList` → **Cyan** `#88C0D0`
- `"Nord Theme"` → **Green** `#A3BE8C`
- `100`, `42` → **Light purple** `#BE9DB8`
- `@Override` → **Orange** `#D08770`
- `// comments` → **Muted gray** `#8592A6` (Italic)

### Nordic Recharged Light

![Nordic Recharged Light](docs/nordic-recharged-light.png)

**Color highlights:**

- `public`, `class`, `void` → **Orange** `#AE5036`
- `UserService`, `String`, `List` → **Dark yellow** `#8C6523`
- `findById`, `ArrayList` → **Deep teal** `#29748D`
- `"Nord Theme"` → **Green** `#4C7736`
- `100`, `42` → **Purple** `#905890`
- `@Override` → **Orange** `#AE5036`
- `// comments` → **Muted gray** `#5E626C` (Italic)

### OneNord Dark Recharged

![OneNord Dark Recharged](docs/onenord-dark-recharged.png)

**Color highlights:**

- `public`, `class` → **Purple** `#C09AB8` (Bold)
- `UserService`, `String` → **Yellow** `#EBCB8B`
- `process` → **Blue** `#81A1C1`
- `name`, instance fields → **Red** `#D57780`
- `value`, parameters → **Orange** `#D08F70`
- `// comments` → **Muted gray** `#97A3B8`

### OneNord Light Recharged

![OneNord Light Recharged](docs/onenord-light-recharged.png)

**Color highlights:**

- `public`, `class` → **Purple** `#8559A6`
- `UserService`, `String` → **Yellow** `#8C6523`
- `process` → **Blue** `#446EA2`
- `name`, instance fields → **Red** `#BF3A47`
- `value`, parameters → **Orange** `#AE5036`
- `// comments` → **Muted gray** `#4A5A6D`

### Nord Recharged OLED

![Nord Recharged OLED](docs/oled/qa/editor.png)

**Color highlights:**

- Pure black editor with near-black panels and tabs.
- Nord blue keywords, teal types, cyan functions, and green strings.
- Dark-only OLED variant with a `#1E2A38` selection.

---

## Feature gallery

| Markdown | JSON |
|---|---|
| ![Markdown](docs/gallery/nord-dark-markdown.png) | ![JSON](docs/gallery/nord-dark-json.png) |

| YAML | Terminal |
|---|---|
| ![YAML](docs/gallery/nord-dark-yaml.png) | ![Terminal](docs/gallery/nord-dark-terminal.png) |

| Search Everywhere | Diff view |
|---|---|
| ![Search](docs/gallery/nord-dark-search.png) | ![Diff](docs/gallery/nord-dark-diff.png) |

More details and limitations: [`docs/gallery/README.md`](docs/gallery/README.md).

---

## 🚀 Installation

### Method 1: From the JetBrains Marketplace (recommended)

1. Open IntelliJ IDEA.
2. Go to **Settings** (`Ctrl+Alt+S` / `Cmd+,`) → **Plugins**.
3. Switch to the **Marketplace** tab.
4. Search for **Nord Recharged**.
5. Click **Install**, then **Restart IDE**.
6. Go to **Settings** → **Appearance & Behavior** → **Appearance** → **Theme** and pick your theme.

You can also open the plugin page directly: [Nord Recharged on the JetBrains Marketplace](https://plugins.jetbrains.com/plugin/33028-nord-recharged)

### Method 2: Build from Source

```bash
# Clone the repository
git clone https://github.com/angelf015/NordRecharged.git
cd NordRecharged

# Build the plugin
./gradlew buildPlugin

# The plugin will be in:
# build/distributions/NordRecharged-1.9.0.zip
```

Then follow steps 2-6 from Method 1.

---

## ⚙️ Usage

Each theme is made of two parts, and both should be active for the full experience:

1. **UI Theme** - colors the whole IDE shell (toolbars, panels, buttons, tabs).
2. **Editor Color Scheme** - colors the code inside the editor (syntax highlighting).

### Activating the UI Theme

1. Go to **Settings** (`Ctrl+Alt+S` / `Cmd+,`) → **Appearance & Behavior** → **Appearance**.
2. Under **Theme**, select one of: *Nord Recharged Dark*, *Nordic Recharged Dark*, *Nordic Recharged Light*, *Nord Recharged Light*, *OneNord Dark Recharged*, or *OneNord Light Recharged*.
3. The UI usually updates right away; restart if any panel looks off.

> **Tip:** If you use JetBrains' Islands (New UI), these themes are fully optimized for it - enable it in *Settings → Appearance → New UI*.

### Activating the Editor Color Scheme

1. Go to **Settings** → **Editor** → **Color Scheme**.
2. From the **Scheme** dropdown, pick the scheme matching your UI theme (for example, *Nord Recharged Light* together with *Nord Recharged Light*).
3. Click **Apply** → **OK**.

> **Important:** The plugin registers its editor schemes automatically, but if you reload the plugin or switch schemes, re-select the matching one from the dropdown above.
>
> **Note for 1.8.0:** Editor scheme names now match the theme names (for example, *Nord Recharged Dark*). If your scheme resets after upgrading, select it again.

---

## Theme Comparison

| Feature        | Nord Recharged        | Nordic Recharged             | OneNord Recharged      |
| -------------- | --------------------- | ---------------------------- | ---------------------- |
| **Philosophy** | Pure Nord, minimalist | Nordic Neovim, darker/Aurora | One Dark + Nord fusion |
| **Keywords**   | Blue `#81A1C1`        | Orange `#D08770`             | Purple `#B589D3`       |
| **Classes**    | Cyan `#8FBCBB`        | Yellow `#EBCB8B`             | Yellow `#EBCB8B`       |
| **Variables**  | Default text          | Default text                 | Red `#D57780`          |
| **Best For**   | Nord purists          | Nordic Neovim users          | One Dark users         |
| **Feeling**    | Calm, focused         | Warm, modern                 | Vibrant, expressive    |

**Nord Recharged OLED** uses the Nord family syntax on a pure black editor. It is
dark-only and does not have a light counterpart.

---

## Color Palette

### Nord Dark Theme

| Element     | Color           | Hex       | Preview                                               |
| ----------- | --------------- | --------- | ----------------------------------------------------- |
| Keywords    | Blue            | `#81A1C1` | ![](https://placehold.co/20x20/81A1C1/81A1C1/png) |
| Types       | Teal            | `#8FBCBB` | ![](https://placehold.co/20x20/8FBCBB/8FBCBB/png) |
| Functions   | Cyan            | `#88C0D0` | ![](https://placehold.co/20x20/88C0D0/88C0D0/png) |
| Strings     | Green           | `#A3BE8C` | ![](https://placehold.co/20x20/A3BE8C/A3BE8C/png) |
| Numbers     | Light purple    | `#C0A0BA` | ![](https://placehold.co/20x20/C0A0BA/C0A0BA/png) |
| Annotations | Orange          | `#D79784` | ![](https://placehold.co/20x20/D79784/D79784/png) |
| Comments    | Muted gray      | `#8592A6` | ![](https://placehold.co/20x20/8592A6/8592A6/png) |
| Operators   | Neutral gray    | `#7A8799` | ![](https://placehold.co/20x20/7A8799/7A8799/png) |

### Nord Light Theme

| Element     | Color           | Hex       | Preview                                               |
| ----------- | --------------- | --------- | ----------------------------------------------------- |
| Keywords    | Deep blue       | `#2F5F93` | ![](https://placehold.co/20x20/2F5F93/2F5F93/png) |
| Types       | Teal            | `#2F7675` | ![](https://placehold.co/20x20/2F7675/2F7675/png) |
| Functions   | Blue            | `#446EA2` | ![](https://placehold.co/20x20/446EA2/446EA2/png) |
| Strings     | Green           | `#4C7736` | ![](https://placehold.co/20x20/4C7736/4C7736/png) |
| Numbers     | Purple          | `#905890` | ![](https://placehold.co/20x20/905890/905890/png) |
| Annotations | Orange          | `#AE5036` | ![](https://placehold.co/20x20/AE5036/AE5036/png) |
| Comments    | Muted gray      | `#5E626C` | ![](https://placehold.co/20x20/5E626C/5E626C/png) |
| Operators   | Neutral gray    | `#7A8799` | ![](https://placehold.co/20x20/7A8799/7A8799/png) |

### Nord OLED Theme

| Element | Color | Hex |
| --- | --- | --- |
| Editor background | Pure black | `#000000` |
| Panels | Near black | `#0A0A0A` |
| Elevated surface | Dark gray | `#141414` |
| Border | Graphite | `#2A2A2A` |
| Selection | Deep blue | `#1E2A38` |
| Keywords | Blue | `#81A1C1` |
| Types | Teal | `#8FBCBB` |
| Functions | Cyan | `#88C0D0` |
| Strings | Green | `#A3BE8C` |
| Comments | Muted gray | `#7A8799` |

### OneNord Dark Theme

| Element   | Color  | Hex       | Preview                                               |
| --------- | ------ | --------- | ----------------------------------------------------- |
| Keywords  | Purple | `#C09AB8` | ![](https://placehold.co/20x20/C09AB8/C09AB8/png) |
| Strings   | Green  | `#91C187` | ![](https://placehold.co/20x20/91C187/91C187/png) |
| Numbers   | Orange | `#D08F70` | ![](https://placehold.co/20x20/D08F70/D08F70/png) |
| Classes   | Yellow | `#EBCB8B` | ![](https://placehold.co/20x20/EBCB8B/EBCB8B/png) |
| Methods   | Blue   | `#81A1C1` | ![](https://placehold.co/20x20/81A1C1/81A1C1/png) |
| Variables | Red    | `#D57780` | ![](https://placehold.co/20x20/D57780/D57780/png) |
| Comments  | Muted gray | `#97A3B8` | ![](https://placehold.co/20x20/97A3B8/97A3B8/png) |

### OneNord Light Theme

| Element   | Color      | Hex       | Preview                                               |
| --------- | ---------- | --------- | ----------------------------------------------------- |
| Keywords  | Purple     | `#8559A6` | ![](https://placehold.co/20x20/8559A6/8559A6/png) |
| Strings   | Green      | `#4C7736` | ![](https://placehold.co/20x20/4C7736/4C7736/png) |
| Numbers   | Orange     | `#AE5036` | ![](https://placehold.co/20x20/AE5036/AE5036/png) |
| Classes   | Yellow     | `#8C6523` | ![](https://placehold.co/20x20/8C6523/8C6523/png) |
| Methods   | Blue       | `#446EA2` | ![](https://placehold.co/20x20/446EA2/446EA2/png) |
| Variables | Red        | `#BF3A47` | ![](https://placehold.co/20x20/BF3A47/BF3A47/png) |
| Comments  | Muted gray | `#4A5A6D` | ![](https://placehold.co/20x20/4A5A6D/4A5A6D/png) |

---

## Accessibility

Contrast thresholds, decorative exceptions, and the generated contrast report
are documented in [`docs/ACCESSIBILITY.md`](docs/ACCESSIBILITY.md).

## Compatibility

- **IntelliJ IDEA:** 2023.3+ (Community through 2024.3; Ultimate from 2025.3).
- **Build range:** 233 - 263.*.
- **Other JetBrains IDEs:** PyCharm, WebStorm, PhpStorm, and more.
- **Java version:** 17+ (only needed for building from source).

---

## Contributing

Contributions are always welcome:

1. **Fork** the repository.
2. **Create** a feature branch (`git checkout -b feature/amazing-feature`).
3. **Commit** your changes (`git commit -m 'Add amazing feature'`).
4. **Push** to the branch (`git push origin feature/amazing-feature`).
5. **Open** a Pull Request.

### Development Setup

```bash
# Clone your fork
git clone https://github.com/angelf015/NordRecharged.git

# Build and test
./gradlew buildPlugin

# Test in IntelliJ
# The plugin will be in build/distributions/
```

---

## Troubleshooting

### Colors are not applying

1. Verify the plugin is installed: **Settings** → **Plugins** → search "Nord Recharged".
2. Check the theme is selected: **Settings** → **Appearance** → **Theme**.
3. Try: **File** → **Invalidate Caches** → **Restart**.

### UI colors show, but no syntax highlighting

1. Check **Settings** → **Editor** → **Color Scheme**.
2. Make sure it matches your UI theme.
3. Rebuild the plugin: `./gradlew clean buildPlugin`.

### Theme appears but everything is gray

1. Reinstall the plugin.
2. Restart IntelliJ IDEA.

---

## Project Structure

```
NordRecharged/
├── resources/
│   ├── META-INF/
│   │   ├── plugin.xml          # Plugin configuration
│   │   ├── pluginIcon.svg      # Plugin icon
│   │   └── pluginIcon_dark.svg # Dark UI plugin icon
│   ├── theme/                  # UI themes (.theme.json)
│   │   ├── nord-recharged-dark.theme.json
│   │   ├── nord-recharged-light.theme.json
│   │   ├── nord-recharged-oled.theme.json
│   │   ├── nordic-recharged-dark.theme.json
│   │   ├── nordic-recharged-light.theme.json
│   │   ├── onenord-dark-recharged.theme.json
│   │   └── onenord-light-recharged.theme.json
│   └── colors/                 # Editor schemes (.xml)
│       ├── nord-recharged-dark.xml
│       ├── nord-recharged-light.xml
│       ├── nord-recharged-oled.xml
│       ├── nordic-recharged-dark.xml
│       ├── nordic-recharged-light.xml
│       ├── onenord-dark-recharged.xml
│       └── onenord-light-recharged.xml
├── scripts/
│   ├── validate_themes.py     # Theme structure/contrast validation
│   ├── capture-screenshots.sh # macOS screenshot capture
│   └── release.py             # Version/commit/tag helper
├── docs/
│   ├── demo/                  # Demo project for screenshots and QA
│   ├── gallery/               # Markdown, JSON, YAML, terminal, search, diff
│   ├── marketplace/           # Banner and 128px icon
│   ├── oled/                  # OLED preview, QA report, and screenshots
│   ├── THEME_QA.md            # Visual QA checklist
│   ├── THEME_ARCHITECTURE.md  # Theme and palette architecture
│   └── ACCESSIBILITY.md       # Contrast policy and exceptions
├── README.es.md               # Spanish README
├── .github/
│   ├── ISSUE_TEMPLATE/        # Theme bug and feature request forms
│   └── PULL_REQUEST_TEMPLATE.md
├── PUBLISHING.md              # Signing and Marketplace publishing guide
├── build.gradle.kts            # Build configuration
└── [Documentation files]
```

---

## Credits & Resources

- **Nord Palette:** [Arctic Ice Studio](https://www.nordtheme.com) & [Sven Greb](https://github.com/arcticicestudio/nord)
- **OneNord:** [Ryan Mehri](https://github.com/rmehri01/onenord-jetbrains)
- **Nordic:** [AlexvZyl](https://github.com/AlexvZyl/nordic.nvim)
- **One Dark:** [Atom Editor](https://github.com/atom/one-dark-syntax)
- **IntelliJ Platform SDK:** [JetBrains](https://plugins.jetbrains.com/docs/intellij/)

---

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

The Nord color palette is created by [Arctic Ice Studio](https://www.nordtheme.com) and is licensed under the MIT License.

---

## Show Your Support

If Nord Recharged is useful to you, there are a few ways to help:

- **Star** this repository.
- **Report** bugs or request features through the [Issues](https://github.com/angelf015/NordRecharged/issues) page.
- **Fork** the project and contribute improvements.
- **Share** it with other Nord theme lovers.

---

## Project Stats

![Themes](https://img.shields.io/badge/themes-6-81A1C1.svg?style=flat-square)
![Java Support](https://img.shields.io/badge/Java-syntax%20optimized-A3BE8C.svg?style=flat-square)
![IntelliJ](https://img.shields.io/badge/IntelliJ-2023.3%2B-B48EAD.svg?style=flat-square)
![Last Commit](https://img.shields.io/github/last-commit/angelf015/NordRecharged.svg?style=flat-square&color=88C0D0)

---

<div align="center">

**Made with ❄️ and ☕ by the Nord Recharged Team**

_Nord Recharged - Where Arctic elegance meets modern development_

</div>