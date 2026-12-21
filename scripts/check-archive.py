#!/usr/bin/env python3
"""Validate design-notes archive completeness, relative links, and ZIP payloads."""

from __future__ import annotations

import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = [
    "README.md",
    "CHANGELOG.md",
    "网站文案.md",
    "image-prompts.md",
    "original-site.zip",
    "muyu-site.zip",
    "docs/PRD.md",
    "docs/logo.svg",
    "assets/logo.svg",
    "assets/muyu-desktop.png",
    "assets/muyu-mobile.png",
    "assets/muyu-full-page.png",
    "assets/original-desktop.png",
    "assets/muyu-illustrations/hero.webp",
    "assets/muyu-illustrations/tide.webp",
    "assets/muyu-illustrations/sunset.webp",
    "assets/muyu-illustrations/stars.webp",
    "previews/desktop.png",
    "previews/mobile.png",
    "previews/full-page.png",
    "halden-peaks/hero-desktop.png",
    "halden-peaks/hero-mobile.png",
    "halden-peaks/residence.png",
    "halden-peaks/night.png",
    "halden-peaks/night-mobile.png",
]

ORIGINAL_ZIP_MEMBERS = {
    "personal-website/index.html",
    "personal-website/script.js",
    "personal-website/style.css",
}

MUYU_ZIP_MEMBERS = {
    "personal-website/index.html",
    "personal-website/script.js",
    "personal-website/style.css",
    "personal-website/assets/hero.webp",
    "personal-website/assets/tide.webp",
    "personal-website/assets/sunset.webp",
    "personal-website/assets/stars.webp",
    "personal-website/assets/muyu.svg",
    "personal-website/assets/muyu-serif.woff2",
    "personal-website/assets/OFL.txt",
}

# 网站文案.md keeps historical edit paths that resolve after unzip / sibling checkout.
KNOWN_ARCHIVE_POINTERS = {
    ("网站文案.md", "../personal-website/index.html"),
    ("网站文案.md", "../personal-website/style.css"),
    ("网站文案.md", "../personal-website/assets/"),
    ("网站文案.md", "../personal-website/script.js"),
}

LINK_RE = re.compile(r"!\[[^\]]*\]\(([^)]+)\)|\[[^\]]*\]\(([^)]+)\)|src=[\"']([^\"']+)[\"']")
FENCE_RE = re.compile(r"```.*?```", re.S)


def fail(errors: list[str], message: str) -> None:
    errors.append(message)


def check_required(errors: list[str]) -> None:
    for rel in REQUIRED_FILES:
        path = ROOT / rel
        if not path.is_file():
            fail(errors, f"missing file: {rel}")
        elif path.stat().st_size == 0:
            fail(errors, f"empty file: {rel}")


def check_png_signature(errors: list[str]) -> None:
    pngs = [
        "assets/muyu-desktop.png",
        "assets/muyu-mobile.png",
        "assets/muyu-full-page.png",
        "assets/original-desktop.png",
        "previews/desktop.png",
        "previews/mobile.png",
        "previews/full-page.png",
        "halden-peaks/hero-desktop.png",
        "halden-peaks/hero-mobile.png",
        "halden-peaks/residence.png",
        "halden-peaks/night.png",
        "halden-peaks/night-mobile.png",
    ]
    for rel in pngs:
        data = (ROOT / rel).read_bytes()[:8]
        if data != b"\x89PNG\r\n\x1a\n":
            fail(errors, f"not a PNG: {rel}")


def check_zip(errors: list[str], zip_name: str, expected: set[str]) -> None:
    path = ROOT / zip_name
    try:
        with zipfile.ZipFile(path) as archive:
            bad = archive.testzip()
            if bad is not None:
                fail(errors, f"{zip_name} CRC failed: {bad}")
            names = {name for name in archive.namelist() if not name.endswith("/")}
            missing = sorted(expected - names)
            extra = sorted(names - expected)
            if missing:
                fail(errors, f"{zip_name} missing members: {', '.join(missing)}")
            if extra:
                fail(errors, f"{zip_name} unexpected members: {', '.join(extra)}")
    except zipfile.BadZipFile as exc:
        fail(errors, f"{zip_name} is not a valid zip: {exc}")


def iter_markdown_targets(text: str) -> list[str]:
    targets: list[str] = []
    for match in LINK_RE.finditer(text):
        href = next(group for group in match.groups() if group)
        targets.append(href.strip())
    return targets


def check_markdown_links(errors: list[str], notes: list[str]) -> None:
    for md in sorted(ROOT.rglob("*.md")):
        if ".git" in md.parts:
            continue
        rel_md = md.relative_to(ROOT).as_posix()
        text = FENCE_RE.sub("", md.read_text(encoding="utf-8"))
        for href in iter_markdown_targets(text):
            if href.startswith(("http://", "https://", "mailto:")):
                continue
            if href.startswith("#"):
                continue
            clean = href.split("#", 1)[0]
            if not clean:
                continue
            if (rel_md, clean) in KNOWN_ARCHIVE_POINTERS:
                notes.append(f"kept archive pointer: {rel_md} -> {clean}")
                continue
            target = (md.parent / clean).resolve()
            try:
                target.relative_to(ROOT)
            except ValueError:
                fail(errors, f"{rel_md} link escapes repo: {href}")
                continue
            if not target.exists():
                fail(errors, f"dead relative link: {rel_md} -> {href}")


def main() -> int:
    errors: list[str] = []
    notes: list[str] = []
    check_required(errors)
    check_png_signature(errors)
    check_zip(errors, "original-site.zip", ORIGINAL_ZIP_MEMBERS)
    check_zip(errors, "muyu-site.zip", MUYU_ZIP_MEMBERS)
    check_markdown_links(errors, notes)

    print("design-notes archive check")
    for note in notes:
        print(f"NOTE  {note}")
    if errors:
        for item in errors:
            print(f"FAIL  {item}")
        print(f"{len(errors)} problem(s)")
        return 1
    print(f"OK    {len(REQUIRED_FILES)} required files, ZIP payloads, PNG signatures, relative links")
    return 0


if __name__ == "__main__":
    sys.exit(main())
