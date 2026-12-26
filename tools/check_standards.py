#!/usr/bin/env python3
# Copyright (c) 2026 Daniel Ari Friedman
# ruff: noqa: C901, D103, PERF401, PLR0912
"""Check release-version consistency, required standard docs, and manuscript contract."""

from __future__ import annotations

import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = (
    "README.md",
    "LICENSE",
    "CITATION.cff",
    "CHANGELOG.md",
    "AGENTS.md",
    "CONTRIBUTING.md",
    "pyproject.toml",
    "docs/README.md",
    "docs/documentation-index.md",
    "docs/repository-standard.md",
    "docs/verification.md",
    "docs/api/README.md",
    "docs/api/index.md",
    "docs/manuscript/README.md",
    "docs/manuscript/config.yaml",
    "docs/manuscript/references.bib",
)
PLACEHOLDER = re.compile(r"\{\{[^{}]+\}\}|<<[A-Z][A-Z0-9_]+>>")


def _manuscript_fields(text: str) -> tuple[str, list[str], bool]:
    version = ""
    in_paper = False
    in_files = False
    files: list[str] = []
    has_authors = False
    for raw in text.splitlines():
        line = raw.split("#", 1)[0].rstrip() if raw.lstrip().startswith("#") else raw.rstrip()
        if not line.strip():
            continue
        if not line.startswith(" "):
            in_paper = line.startswith("paper:")
            in_files = line.startswith("files:")
            if line.startswith("authors:"):
                has_authors = bool(line.split(":", 1)[1].strip()) or True
            continue
        if in_paper:
            match = re.match(r"\s+version:\s*[\"']?([^\"'\s#]+)", line)
            if match:
                version = match.group(1)
        if in_files and re.match(r"\s+-\s+", line):
            files.append(re.sub(r"^\s+-\s+", "", line).strip())
    return version, files, has_authors


def main() -> int:
    errors: list[str] = []
    for rel in REQUIRED:
        path = ROOT / rel
        if not path.is_file() or not path.read_text(errors="replace").strip():
            errors.append(f"missing or empty: {rel}")
    if len(list((ROOT / "docs" / "guides").glob("*.md"))) < 2:
        errors.append("docs/guides needs at least two guides")
    version = tomllib.loads((ROOT / "pyproject.toml").read_text())["project"]["version"]
    if not re.fullmatch(r"\d+\.\d+\.\d+(?:[-+].*)?", version):
        errors.append(f"invalid version: {version}")
    for init in sorted((ROOT / "src").glob("*/__init__.py")):
        match = re.search(r'^__version__\s*=\s*["\']([^"\']+)', init.read_text(), re.MULTILINE)
        if match and match.group(1) != version:
            errors.append(f"{init.relative_to(ROOT)} __version__ {match.group(1)} != {version}")
    citation = (ROOT / "CITATION.cff").read_text()
    match = re.search(r'^version:\s*["\']?([^"\'\s#]+)', citation, re.MULTILINE)
    if not match or match.group(1).strip() != version:
        errors.append("CITATION.cff version does not match pyproject")
    for key in ("title", "authors", "license", "repository-code"):
        if not re.search(rf"^{key}:\s*\S", citation, re.MULTILINE):
            errors.append(f"CITATION.cff missing {key}")
    changelog = (ROOT / "CHANGELOG.md").read_text()
    headings = [
        h
        for h in re.findall(r"^##\s+\[?([^\]\s]+)", changelog, re.MULTILINE)
        if h.lower() != "unreleased"
    ]
    if not headings or headings[0] != version:
        errors.append(f"newest CHANGELOG release {headings[:1]} does not match {version}")
    if "## [Unreleased]" not in changelog and "## Unreleased" not in changelog:
        errors.append("CHANGELOG missing [Unreleased] section")
    config_text = (ROOT / "docs" / "manuscript" / "config.yaml").read_text()
    paper_version, files, has_authors = _manuscript_fields(config_text)
    if paper_version != version:
        errors.append(f"manuscript paper.version {paper_version!r} != {version}")
    if not has_authors:
        errors.append("manuscript authors missing")
    if not files:
        errors.append("manuscript files must be a non-empty list")
    else:
        base = (ROOT / "docs" / "manuscript").resolve()
        for name in files:
            path = (base / name).resolve()
            if (
                not path.is_relative_to(base)
                or not path.is_file()
                or not path.read_text(errors="replace").strip()
            ):
                errors.append(f"manuscript section missing/empty: {name}")
            elif PLACEHOLDER.search(path.read_text(errors="replace")):
                errors.append(f"unresolved placeholder in {name}")
    if errors:
        print("Standards check failed:", file=sys.stderr)
        for error in errors:
            print(f" - {error}", file=sys.stderr)
        return 1
    print(f"Standards check OK: version {version}, {len(files)} manuscript sections")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
