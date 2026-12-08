#!/bin/zsh
# Capture theme screenshots on macOS.
# Requires: macOS, Xcode command line tools, a logged-in GUI session, and JDK 17.
#
# Usage:
#   ./scripts/capture-screenshots.sh          # all themes
#   ./scripts/capture-screenshots.sh oled     # OLED only
#
# Optional environment:
#   OUT_DIR=/tmp/oled-qa
#   PLATFORM_VERSION=2026.3
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

if [[ "$(uname -s)" != "Darwin" ]]; then
  echo "This script uses macOS screencapture/osascript and only runs on macOS." >&2
  exit 1
fi

for command in screencapture osascript sips; do
  command -v "$command" >/dev/null || { echo "Missing command: $command" >&2; exit 1; }
done

JAVA_HOME="${JAVA_HOME:-$(/usr/libexec/java_home -v 17 2>/dev/null || true)}"
if [[ -z "${JAVA_HOME:-}" || ! -x "$JAVA_HOME/bin/java" ]]; then
  echo "Set JAVA_HOME to a JDK 17 installation." >&2
  exit 1
fi
export JAVA_HOME

PROJECT="$ROOT/build/screenshot-project"
OUT_DIR="${OUT_DIR:-$ROOT/docs}"
PLATFORM_VERSION="${PLATFORM_VERSION:-2023.3}"
PRODUCT_TYPE="${PRODUCT_TYPE:-$(if [[ "$PLATFORM_VERSION" == 2023.* || "$PLATFORM_VERSION" == 2024.* ]]; then echo IC; else echo IU; fi)}"
SANDBOX="$ROOT/.intellijPlatform/sandbox/NordRecharged/${PRODUCT_TYPE}-${PLATFORM_VERSION}"
OPTIONS="$SANDBOX/config_runIde/options"
TARGET="${1:-all}"
WINDOW_WIDTH=1400
WINDOW_HEIGHT=1000
TARGET_WIDTH=1170
TARGET_HEIGHT=669

echo "Preparing project and sandbox (${PRODUCT_TYPE} $PLATFORM_VERSION)..."
./gradlew build -PplatformVersion="$PLATFORM_VERSION" --console=plain >/dev/null
rm -rf "$PROJECT"
mkdir -p "$PROJECT/src/demo" "$PROJECT/.idea" "$OUT_DIR"
cp docs/demo/src/demo/Demo.java docs/demo/src/demo/Demo.kt "$PROJECT/src/demo/"
cp docs/demo/README.md docs/demo/queries.sql docs/demo/data.json docs/demo/config.yaml "$PROJECT/"

cat > "$PROJECT/.idea/modules.xml" <<'XML'
<?xml version="1.0" encoding="UTF-8"?>
<project version="4">
  <component name="ProjectModuleManager">
    <modules>
      <module fileurl="file://$PROJECT_DIR$/NordDemo.iml" filepath="$PROJECT_DIR$/NordDemo.iml" />
    </modules>
  </component>
</project>
XML
cat > "$PROJECT/NordDemo.iml" <<'XML'
<?xml version="1.0" encoding="UTF-8"?>
<module type="JAVA_MODULE" version="4">
  <component name="NewModuleRootManager" inherit-compiler-output="false">
    <output url="file://$MODULE_DIR$/out" />
    <exclude-output />
    <content url="file://$MODULE_DIR$">
      <sourceFolder url="file://$MODULE_DIR$/src" isTestSource="false" />
    </content>
    <orderEntry type="inheritedJdk" />
    <orderEntry type="sourceFolder" forTests="false" />
  </component>
</module>
XML
cat > "$PROJECT/.idea/misc.xml" <<'XML'
<?xml version="1.0" encoding="UTF-8"?>
<project version="4">
  <component name="ProjectRootManager" version="2" languageLevel="JDK_17" project-jdk-name="corretto-17" project-jdk-type="JavaSDK" />
</project>
XML
cat > "$PROJECT/.idea/workspace.xml" <<'XML'
<?xml version="1.0" encoding="UTF-8"?>
<project version="4">
  <component name="FileEditorManager">
    <leaf>
      <file leaf-file-name="Demo.java" pinned="false" current-in-tab="true">
        <entry file="file://$PROJECT_DIR$/src/demo/Demo.java" />
      </file>
    </leaf>
  </component>
</project>
XML

mkdir -p "$OPTIONS"
cat > "$OPTIONS/editor.xml" <<'XML'
<application>
  <component name="EditorSettings">
    <option name="USE_FONT_SIZE" value="true" />
    <option name="FONT_SIZE" value="18" />
    <option name="LINE_SPACING" value="1.2" />
  </component>
</application>
XML
MODULE_ROOTS=""
while IFS= read -r module; do
  MODULE_ROOTS+="            <root url=\"jrt://${JAVA_HOME}!/${module}\" type=\"simple\" />"$'\n'
done < <("$JAVA_HOME/bin/java" --list-modules | cut -d@ -f1)
cat > "$OPTIONS/jdk.table.xml" <<XML
<application>
  <component name="ProjectJdkTable">
    <jdk version="2">
      <name value="corretto-17" />
      <type value="JavaSDK" />
      <version value="17" />
      <homePath value="$JAVA_HOME" />
      <roots>
        <annotationsPath>
          <root type="composite">
            <root url="jar://\$APPLICATION_HOME_DIR\$/plugins/java/lib/resources/jdkAnnotations.jar!/" type="simple" />
          </root>
        </annotationsPath>
        <classPath>
          <root type="composite">
${MODULE_ROOTS}          </root>
        </classPath>
        <sourcePath>
          <root type="composite">
${MODULE_ROOTS}          </root>
        </sourcePath>
      </roots>
    </jdk>
  </component>
</application>
XML

stop_ide() {
  for pid in $(pgrep -f "com.intellij.idea.Main $PROJECT" 2>/dev/null || true); do
    kill "$pid" 2>/dev/null || true
  done
  for pid in $(pgrep -f "gradle-wrapper.jar runIde --args=$PROJECT" 2>/dev/null || true); do
    kill "$pid" 2>/dev/null || true
  done
  sleep 2
}

wait_for_window() {
  for _ in {1..60}; do
    local titles
    titles="$(osascript -e 'tell application "System Events" to tell process "java" to get name of every window' 2>/dev/null || true)"
    if echo "$titles" | grep -q 'Trust and Open'; then
      osascript \
        -e 'tell application "System Events" to tell process "java" to set frontmost to true' \
        -e 'tell application "System Events" to key code 36' 2>/dev/null || true
    fi
    if echo "$titles" | grep -q 'screenshot-project'; then
      return 0
    fi
    sleep 2
  done
  return 1
}

open_demo() {
  osascript \
    -e 'tell application "System Events" to tell process "java" to set frontmost to true' \
    -e 'tell application "System Events" to keystroke "o" using {command down, shift down}' 2>/dev/null || true
  sleep 1
  osascript -e 'tell application "System Events" to keystroke "Demo.java"' 2>/dev/null || true
  sleep 1
  osascript -e 'tell application "System Events" to key code 36' 2>/dev/null || true
  sleep 12
}

capture_theme() {
  local theme_id="$1"
  local scheme="$2"
  local slug="$3"

  echo "Capturing $scheme..."
  stop_ide
  cat > "$OPTIONS/editor.xml" <<'XML'
<application>
  <component name="EditorSettings">
    <option name="USE_FONT_SIZE" value="true" />
    <option name="FONT_SIZE" value="18" />
    <option name="LINE_SPACING" value="1.2" />
  </component>
</application>
XML
  cat > "$OPTIONS/laf.xml" <<XML
<application>
  <component name="LafManager">
    <laf themeId="$theme_id" />
  </component>
</application>
XML
  cat > "$OPTIONS/colors.scheme.xml" <<XML
<application>
  <component name="EditorColorsManagerImpl">
    <global_color_scheme name="$scheme" />
  </component>
</application>
XML

  (./gradlew runIde -PplatformVersion="$PLATFORM_VERSION" --args="$PROJECT" --console=plain > /tmp/nord-runide.log 2>&1 & echo $! > /tmp/nord-runide.pid)
  wait_for_window || { echo "IDE window did not appear for $scheme" >&2; exit 1; }
  sleep 5
  open_demo
  osascript \
    -e 'tell application "System Events" to tell process "java" to set frontmost to true' \
    -e "tell application \"System Events\" to tell process \"java\" to set position of window 1 to {0, 28}" \
    -e "tell application \"System Events\" to tell process \"java\" to set size of window 1 to {$WINDOW_WIDTH, $WINDOW_HEIGHT}" 2>/dev/null || true
  sleep 2
  screencapture -x -R "0,28,$WINDOW_WIDTH,800" /tmp/theme-shot.png
  sips -z "$TARGET_HEIGHT" "$TARGET_WIDTH" /tmp/theme-shot.png --out "$OUT_DIR/$slug.png" >/dev/null
  echo "  -> $OUT_DIR/$slug.png"
}

if [[ "$TARGET" == "all" || "$TARGET" == "oled" ]]; then
  capture_theme "com.nordrecharged.oled" "Nord Recharged OLED" "nord-recharged-oled"
fi
if [[ "$TARGET" == "all" ]]; then
  capture_theme "com.nordrecharged.dark" "Nord Recharged Dark" "nord-recharged-dark"
  capture_theme "com.nordrecharged.light" "Nord Recharged Light" "nord-recharged-light"
  capture_theme "com.nordrecharged.nordic.dark" "Nordic Recharged Dark" "nordic-recharged-dark"
  capture_theme "com.nordrecharged.nordic.light" "Nordic Recharged Light" "nordic-recharged-light"
  capture_theme "com.nordrecharged.onenord.dark" "OneNord Dark Recharged" "onenord-dark-recharged"
  capture_theme "com.nordrecharged.onenord.light" "OneNord Light Recharged" "onenord-light-recharged"
fi

stop_ide
echo "Screenshots captured in $OUT_DIR."
