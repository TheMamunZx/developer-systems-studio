#!/usr/bin/env python3
"""Scaffold a new Developer Systems Studio project folder.

Creates docs/, src/, tests/, artifacts/, a starter README.md, and copies the
skill templates (project-brief.yaml, decision-log.md, delivery-report.md)
from the packaged .agents skill tree into docs/.

Python 3 standard library only. Zero pip dependencies.
"""
from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

TEMPLATE_NAMES = ["project-brief.yaml", "decision-log.md", "delivery-report.md"]
DIRS = ["docs", "src", "tests", "artifacts"]

SKILL_TEMPLATES_DIR = (
    Path(__file__).resolve().parents[1]
    / ".agents"
    / "skills"
    / "developer-systems-studio"
    / "templates"
)


def validate_name(name: str) -> str:
    """Return a validated, safe relative project folder name.

    Rejects absolute paths, parent references (``..``), empty names, and any
    path separator (``/`` or ``\\``).
    """
    if not name or not name.strip():
        raise ValueError("project name must not be empty")
    if "/" in name or "\\" in name:
        raise ValueError(f"project name must not contain path separators: {name!r}")
    parts = Path(name).parts
    if Path(name).is_absolute():
        raise ValueError(f"project name must not be absolute: {name!r}")
    if ".." in parts:
        raise ValueError(f"project name must not contain parent references: {name!r}")
    # Reject names that resolve to '.' or are just whitespace/dots.
    if Path(name).resolve() == Path(".").resolve():
        raise ValueError(f"project name must not resolve to the current directory: {name!r}")
    return name


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Create a new Developer Systems Studio project scaffold."
    )
    parser.add_argument("name", help="Project folder name (relative, no separators)")
    parser.add_argument(
        "--output",
        default=".",
        help="Parent directory in which to create the project (default: cwd)",
    )
    parser.add_argument(
        "--no-templates",
        action="store_true",
        help="Skip copying the skill templates into docs/",
    )
    args = parser.parse_args()

    try:
        safe_name = validate_name(args.name)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    root = (Path(args.output).resolve() / safe_name).resolve()

    if root.exists():
        print(f"error: project folder already exists: {root}", file=sys.stderr)
        return 1

    try:
        root.mkdir(parents=True, exist_ok=False)
        for d in DIRS:
            (root / d).mkdir()
    except OSError as exc:
        print(f"error: failed to create project scaffold: {exc}", file=sys.stderr)
        return 1

    readme = root / "README.md"
    readme.write_text(
        f"# {safe_name}\n\nProject scaffolded with developer-systems-studio.\n",
        encoding="utf-8",
    )

    if not args.no_templates:
        if not SKILL_TEMPLATES_DIR.is_dir():
            print(
                f"error: skill templates directory not found: {SKILL_TEMPLATES_DIR}",
                file=sys.stderr,
            )
            return 1
        docs_dir = root / "docs"
        for tmpl in TEMPLATE_NAMES:
            src = SKILL_TEMPLATES_DIR / tmpl
            if not src.is_file():
                print(
                    f"error: template not found: {src}", file=sys.stderr
                )
                return 1
            shutil.copy2(src, docs_dir / tmpl)

    print(str(root))
    return 0


if __name__ == "__main__":
    sys.exit(main())
