#!/usr/bin/env python3
"""Safely bump theme-plugin version references and optionally commit/tag.

The CHANGELOG section and plugin change-notes content must be written before
running this script. The script updates all version/path references, validates
the themes, and can create the release commit and annotated tag.
"""
from __future__ import annotations

import argparse
import datetime as dt
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "resources" / "META-INF" / "plugin.xml"
ROOT_PLUGIN = ROOT / "META-INF" / "plugin.xml"
README = ROOT / "README.md"
CONTRIBUTING = ROOT / "CONTRIBUTING.md"
PUBLISHING = ROOT / "PUBLISHING.md"
CHANGELOG = ROOT / "CHANGELOG.md"
BUILD = ROOT / "build.gradle.kts"

RELEASE_FILES = [
    "build.gradle.kts",
    "resources/META-INF/plugin.xml",
    "META-INF/plugin.xml",
    "README.md",
    "CONTRIBUTING.md",
    "PUBLISHING.md",
    "CHANGELOG.md",
]


def read(path: pathlib.Path) -> str:
    return path.read_text()


def write(path: pathlib.Path, content: str) -> None:
    path.write_text(content)


def replace_once(path: pathlib.Path, pattern: str, replacement: str, label: str) -> None:
    content = read(path)
    updated, count = re.subn(pattern, replacement, content, count=1)
    if count != 1:
        raise SystemExit(f"Could not update {label} in {path.relative_to(ROOT)}")
    write(path, updated)


def current_version() -> str:
    match = re.search(r'version\s*=\s*"([^"]+)"', read(BUILD))
    if not match:
        raise SystemExit("Could not read version from build.gradle.kts")
    return match.group(1)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("version", help="New semantic version, for example 1.9.0")
    parser.add_argument("--dry-run", action="store_true", help="Only print planned changes")
    parser.add_argument("--commit", action="store_true", help="Create the release commit")
    parser.add_argument("--tag", action="store_true", help="Create the annotated version tag")
    args = parser.parse_args()

    if not re.fullmatch(r"\d+\.\d+\.\d+", args.version):
        raise SystemExit("Version must use X.Y.Z format")
    if args.tag and not args.commit:
        raise SystemExit("--tag requires --commit so the tag points at the release commit.")
    if args.commit:
        status = subprocess.check_output(["git", "status", "--porcelain"], cwd=ROOT, text=True)
        changed = []
        for line in status.splitlines():
            if not line.strip():
                continue
            path = line[3:].strip()
            if " -> " in path:
                path = path.split(" -> ", 1)[1]
            changed.append(path.strip('"'))
        extraneous = [path for path in changed if path not in RELEASE_FILES]
        if extraneous:
            raise SystemExit(
                "Uncommitted changes outside release files. Commit or stash them first:\n"
                + "\n".join(f"  - {path}" for path in extraneous)
            )
    old = current_version()
    if old == args.version:
        print(f"Version is already {old}; nothing to bump.")
        return 0
    changelog = read(CHANGELOG)
    if f"## [{args.version}]" not in changelog:
        raise SystemExit(
            f"CHANGELOG.md must contain a '## [{args.version}]' section before releasing."
        )

    today = dt.date.today().isoformat()
    print(f"Bumping {old} -> {args.version} ({today})")
    if args.dry_run:
        print("Dry run: no files changed.")
        return 0

    replace_once(BUILD, r'version\s*=\s*"[^"]+"', f'version = "{args.version}"', "Gradle version")
    replace_once(PLUGIN, r"<version>[^<]+</version>", f"<version>{args.version}</version>", "plugin version")
    replace_once(PLUGIN, r"<h3>Version [^<]+</h3>", f"<h3>Version {args.version} ({today})</h3>", "change-notes heading")
    replace_once(README, r"version-\d+\.\d+\.\d+-", f"version-{args.version}-", "README version badge")
    replace_once(README, r"NordRecharged-\d+\.\d+\.\d+\.zip", f"NordRecharged-{args.version}.zip", "README artifact path")
    replace_once(CONTRIBUTING, r"- Nord Recharged \d+\.\d+\.\d+", f"- Nord Recharged {args.version}", "CONTRIBUTING version")
    replace_once(CONTRIBUTING, r"NordRecharged-\d+\.\d+\.\d+\.zip", f"NordRecharged-{args.version}.zip", "CONTRIBUTING artifact path")
    replace_once(PUBLISHING, r"NordRecharged-\d+\.\d+\.\d+\.zip", f"NordRecharged-{args.version}.zip", "PUBLISHING artifact path")
    write(ROOT_PLUGIN, read(PLUGIN))

    if f"[{args.version}]: " not in read(CHANGELOG):
        replace_once(
            CHANGELOG,
            r"(\[1\.0\.0\]: https://github\.com/angelf015/NordRecharged/releases/tag/v1\.0\.0)",
            f"[{args.version}]: https://github.com/angelf015/NordRecharged/releases/tag/v{args.version}\n\\1",
            "CHANGELOG link",
        )

    subprocess.run([sys.executable, str(ROOT / "scripts" / "validate_themes.py")], cwd=ROOT, check=True)
    print("Version references updated and themes validated.")
    print("Update plugin change-notes content and CHANGELOG prose if needed.")
    if args.commit:
        subprocess.run(["git", "add", *RELEASE_FILES], cwd=ROOT, check=True)
        subprocess.run(["git", "commit", "-m", f"Preparar version {args.version}"], cwd=ROOT, check=True)
        print("Release commit created.")
    if args.tag:
        subprocess.run(
            ["git", "tag", "-a", f"v{args.version}", "-m", f"Nord Recharged {args.version}"],
            cwd=ROOT,
            check=True,
        )
        print(f"Created tag v{args.version}.")
    print("Next: run ./gradlew clean build verifyPlugin, sign, and publish.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
