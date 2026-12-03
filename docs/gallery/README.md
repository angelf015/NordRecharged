# Feature gallery

These screenshots use **Nord Recharged Dark** and the demo project in
[`docs/demo`](../demo). They show syntax and UI surfaces that are not visible in
the main Java screenshots.

| Image | Shows |
|---|---|
| [`nord-dark-markdown.png`](nord-dark-markdown.png) | Markdown headers, inline code, fenced code, quotes, and tables |
| [`nord-dark-json.png`](nord-dark-json.png) | JSON property keys, strings, numbers, and booleans |
| [`nord-dark-yaml.png`](nord-dark-yaml.png) | YAML keys, values, anchors, and comments |
| [`nord-dark-terminal.png`](nord-dark-terminal.png) | Terminal prompt, background, and ANSI colors |
| [`nord-dark-search.png`](nord-dark-search.png) | Search Everywhere and result highlighting |
| [`nord-dark-diff.png`](nord-dark-diff.png) | Side-by-side diff with inserted/deleted/changed colors |

## Notes

- SQL syntax highlighting requires **IntelliJ IDEA Ultimate**. The demo includes
  `queries.sql` for manual verification in Ultimate.
- Kotlin is included in the demo as `Demo.kt`; capture it from an IDE with the
  Kotlin plugin enabled.
- Python, TypeScript, Go, and Rust screenshots require PyCharm, WebStorm,
  GoLand, and RustRover respectively.
- Debugger screenshots are captured manually because the macOS sandbox capture
  is unreliable for debug sessions.
- Theme screenshots for all six themes are captured by
  [`scripts/capture-screenshots.sh`](../../scripts/capture-screenshots.sh).
- Feature screenshots were captured from the same demo project with the
  `com.nordrecharged.dark` theme and `Nord Recharged Dark` editor scheme.
