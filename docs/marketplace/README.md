# Marketplace assets

- `banner.png` / `banner.svg` — 1200×400 banner for the repository and plugin page.
- `icon-128.png` — 128×128 PNG rendered from `resources/META-INF/pluginIcon.svg`.
- Theme screenshots: `docs/*.png`
- Feature gallery: `docs/gallery/*.png`

## 2.1.0 asset refresh

- `docs/nord-recharged-{dark,light,oled}.png`,
  `docs/nordic-recharged-{dark,light}.png`, and
  `docs/onenord-{dark,light}-recharged.png` were refreshed from the 2.1.0
  2023.3 QA pass.
- The OLED screenshot is now available as `docs/nord-recharged-oled.png`.
- The feature gallery under `docs/gallery/` is unchanged.
- Windows/Linux screenshots and additional 2026.3 surfaces remain pending; see
  [`docs/qa/2.2.0/README.md`](../qa/2.2.0/README.md).

## Publishing notes

1. The plugin icon used by IntelliJ is `resources/META-INF/pluginIcon.svg`.
2. Upload `banner.png` and the screenshots to the JetBrains Marketplace listing manually.
3. The first Marketplace publication must be manual; later releases can use
   `./gradlew publishPlugin` or the release workflow in `.github/workflows/release.yml`.
4. SQL screenshots require IntelliJ IDEA Ultimate; the demo file is included in
   `docs/demo/queries.sql`.
