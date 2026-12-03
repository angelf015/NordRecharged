# Marketplace assets

- `banner.png` / `banner.svg` — 1200×400 banner for the repository and plugin page.
- `icon-128.png` — 128×128 PNG rendered from `resources/META-INF/pluginIcon.svg`.
- Theme screenshots: `docs/*.png`
- Feature gallery: `docs/gallery/*.png`

## Publishing notes

1. The plugin icon used by IntelliJ is `resources/META-INF/pluginIcon.svg`.
2. Upload `banner.png` and the screenshots to the JetBrains Marketplace listing manually.
3. The first Marketplace publication must be manual; later releases can use
   `./gradlew publishPlugin` or the release workflow in `.github/workflows/release.yml`.
4. SQL screenshots require IntelliJ IDEA Ultimate; the demo file is included in
   `docs/demo/queries.sql`.
