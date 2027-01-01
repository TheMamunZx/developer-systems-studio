#!/usr/bin/env python3
"""Validate the single-master-skill package structure (hardened).

Python 3 standard library only. Zero pip dependencies.

Checks performed:
  * CRLF-safe frontmatter validation on BOTH SKILL.md files
    (.claude and .agents): must contain ``name: developer-systems-studio`` and
    a non-empty ``description``.
  * Single-discoverable-skill check on BOTH ``.claude/skills/`` and
    ``.agents/skills/`` (only ``developer-systems-studio``).
  * 100% normalized SHA-256 mirror parity between the two skill trees
    (``\r\n`` normalized to ``\n`` before hashing).
  * ``skill-manifest.json`` validation (version, master_skill,
    discoverable_skills, index_file, internal_modules/templates presence in
    both trees, supported_agents).
  * Playbook hygiene: exactly one H1 per references file (ignoring fenced code
    blocks); every module referenced after ``Coordinate with:`` exists.
  * Code-block-aware local Markdown link check across root docs and both trees.
  * Installer checks (existence + unix installer LF-only).
  * Secret-pattern scan across tracked text files.
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MASTER = "developer-systems-studio"

SUPPORTED_AGENTS = [
    "antigravity", "claude-code", "codex", "cursor", "vscode-copilot",
    "opencode", "gemini-cli", "windsurf",
]

EXPECTED_MODULES = [
    "programming-language-engineer.md",
    "compiler-engineer.md",
    "operating-system-engineer.md",
    "browser-engineer.md",
    "database-internals-engineer.md",
    "network-protocol-engineer.md",
    "blockchain-engineer.md",
    "human-centered-product-design.md",
    "design-quality-critic.md",
    "product-experience-engineer.md",
]

TEMPLATES = [
    "templates/delivery-report.md",
    "templates/decision-log.md",
    "templates/project-brief.yaml",
]

ROOT_DOCS = ["README.md", "README_BN.md", "AGENTS.md", "CONSOLIDATION_MAP.md"]

TEXT_SUFFIXES = {".md", ".json", ".yaml", ".yml", ".py", ".sh", ".ps1", ".toml"}

SECRET_PATTERNS = [
    r"(?i)sk-[A-Za-z0-9]{20,}",
    r"(?i)gh[pousr]_[A-Za-z0-9]{20,}",
    r"(?i)AKIA[0-9A-Z]{16}",
]


def read_text(path: Path) -> str:
    """Read a file as UTF-8 text, returning ``""`` on decode error."""
    try:
        return path.read_text(encoding="utf-8")
    except Exception:
        return ""


def normalized_bytes(path: Path) -> bytes:
    """Return file bytes with ``\\r\\n`` normalized to ``\\n``."""
    return path.read_bytes().replace(b"\r\n", b"\n")


def sha256_normalized(path: Path) -> str:
    h = hashlib.sha256()
    h.update(normalized_bytes(path))
    return h.hexdigest()


def strip_fenced_blocks(text: str) -> str:
    """Remove fenced code blocks (``` ... ```) so links inside them are ignored."""
    out = []
    inside = False
    for line in text.splitlines():
        if line.strip().startswith("```"):
            inside = not inside
            continue
        if not inside:
            out.append(line)
    return "\n".join(out)


def errors_collector():
    errors = []

    def add(msg):
        errors.append(msg)

    return errors, add


def check_skill_md(skill_dir: Path, errors, add) -> str:
    """Validate frontmatter of a single SKILL.md. Returns raw text."""
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        errors.append(f"Missing master SKILL.md: {skill_md}")
        return ""
    text = read_text(skill_md)
    first = text.lstrip("\ufeff")
    normalized = first.replace("\r\n", "\n")
    if not normalized.startswith("---\n"):
        add(f"{skill_md}: frontmatter must open with '---'")
    # Extract frontmatter block content between the opening and closing '---'.
    front = ""
    end = normalized.find("\n---\n", 4)
    if end != -1:
        front = normalized[4:end]
    else:
        front = normalized[:500]
    if f"name: {MASTER}" not in front:
        add(f"{skill_md}: frontmatter missing 'name: {MASTER}'")
    m = re.search(r"(?m)^description:\s*\"?(.*?)\"?\s*$", front)
    if not m or not m.group(1).strip():
        add(f"{skill_md}: frontmatter must have a non-empty 'description'")
    return text


def check_single_discoverable_skill(skills_root: Path, errors, add):
    if not skills_root.is_dir():
        errors.append(f"Missing skills root: {skills_root}")
        return
    direct = [p.name for p in skills_root.iterdir() if p.is_dir()]
    if direct != [MASTER]:
        errors.append(
            f"Expected exactly one discoverable skill {MASTER} in {skills_root}, found {direct}"
        )


def check_mirror_parity(claude_tree: Path, agents_tree: Path, errors, add):
    if not claude_tree.is_dir() or not agents_tree.is_dir():
        errors.append("Cannot check mirror parity: one or both skill trees missing")
        return
    # Build relative file sets (excluding .git keepers handled naturally).
    def rel_files(tree: Path):
        return {p.relative_to(tree) for p in tree.rglob("*") if p.is_file()}

    claude_files = rel_files(claude_tree)
    agents_files = rel_files(agents_tree)
    if claude_files != agents_files:
        only_c = sorted(claude_files - agents_files)
        only_a = sorted(agents_files - claude_files)
        if only_c:
            add(f"Files only in .claude tree: {[str(x) for x in only_c]}")
        if only_a:
            add(f"Files only in .agents tree: {[str(x) for x in only_a]}")
    for rel in sorted(claude_files & agents_files):
        a = sha256_normalized(claude_tree / rel)
        b = sha256_normalized(agents_tree / rel)
        if a != b:
            add(f"Mirror parity mismatch (normalized SHA-256): {rel}")


def check_manifest(errors, add):
    manifest = ROOT / "skill-manifest.json"
    if not manifest.is_file():
        errors.append("Missing skill-manifest.json")
        return
    text = read_text(manifest)
    try:
        data = json.loads(text)
    except json.JSONDecodeError as exc:
        errors.append(f"skill-manifest.json is not valid JSON: {exc}")
        return

    if "version" not in data or not str(data["version"]).strip():
        errors.append("skill-manifest.json: 'version' missing or empty")
    if data.get("master_skill") != MASTER:
        errors.append(f"skill-manifest.json: master_skill must be '{MASTER}'")
    if data.get("discoverable_skills") != 1:
        errors.append("skill-manifest.json: discoverable_skills must be 1")
    if data.get("index_file") != "references/INDEX.md":
        errors.append("skill-manifest.json: index_file must be 'references/INDEX.md'")

    modules = data.get("internal_modules", [])
    module_count = data.get("module_count")
    if len(modules) != 10:
        errors.append(f"skill-manifest.json: internal_modules must have 10 entries, found {len(modules)}")
    if module_count != 10:
        errors.append(f"skill-manifest.json: module_count must be 10, found {module_count}")
    if len(modules) != module_count:
        errors.append("skill-manifest.json: len(internal_modules) != module_count")

    expected_set = set(EXPECTED_MODULES)
    if set(modules) != expected_set:
        missing = sorted(expected_set - set(modules))
        extra = sorted(set(modules) - expected_set)
        if missing:
            errors.append(f"skill-manifest.json: missing internal_modules: {missing}")
        if extra:
            errors.append(f"skill-manifest.json: unexpected internal_modules: {extra}")

    templates = data.get("templates", [])
    if set(templates) != set(TEMPLATES):
        missing = sorted(set(TEMPLATES) - set(templates))
        extra = sorted(set(templates) - set(TEMPLATES))
        if missing:
            errors.append(f"skill-manifest.json: missing templates: {missing}")
        if extra:
            errors.append(f"skill-manifest.json: unexpected templates: {extra}")

    supported = data.get("supported_agents", [])
    if set(supported) != set(SUPPORTED_AGENTS):
        missing = sorted(set(SUPPORTED_AGENTS) - set(supported))
        extra = sorted(set(supported) - set(SUPPORTED_AGENTS))
        if missing:
            errors.append(f"skill-manifest.json: missing supported_agents: {missing}")
        if extra:
            errors.append(f"skill-manifest.json: unexpected supported_agents: {extra}")

    # All internal_modules must exist under references/ in both trees.
    # All templates must exist at tree/templates/ in both trees.
    for tree in [ROOT / ".claude" / "skills" / MASTER, ROOT / ".agents" / "skills" / MASTER]:
        if not tree.is_dir():
            continue
        for mod in modules:
            if not (tree / "references" / mod).is_file():
                errors.append(
                    f"skill-manifest.json: references/{mod} missing in {tree.relative_to(ROOT)}"
                )
        for tpl in TEMPLATES:
            if not (tree / tpl).is_file():
                errors.append(f"skill-manifest.json: {tpl} missing in {tree.relative_to(ROOT)}")


def check_playbook_hygiene(errors, add):
    for tree in [ROOT / ".claude" / "skills" / MASTER, ROOT / ".agents" / "skills" / MASTER]:
        refs = tree / "references"
        if not refs.is_dir():
            continue
        existing_modules = {p.stem for p in refs.glob("*.md")}
        for md in sorted(refs.glob("*.md")):
            text = strip_fenced_blocks(read_text(md))
            h1s = [line for line in text.splitlines() if re.match(r"^# ", line)]
            if len(h1s) != 1:
                errors.append(
                    f"{md.relative_to(ROOT)}: expected exactly one H1, found {len(h1s)}: {h1s}"
                )
            # Coordinate with: modules must exist in references/.
            for m in re.finditer(r"(?im)^\s*Coordinate with:\s*(.*)$", text):
                clause = re.split(r"[.;]", m.group(1), maxsplit=1)[0].strip()
                if not clause or clause.lower().startswith("none"):
                    continue
                referenced = [
                    x.strip().strip("`") for x in re.split(r",", clause) if x.strip()
                ]
                for mod in referenced:
                    if mod not in existing_modules:
                        errors.append(
                            f"{md.relative_to(ROOT)}: 'Coordinate with:' references unknown module '{mod}'"
                        )


def check_markdown_links(errors, add):
    """Code-block-aware local Markdown link check across root docs and both trees."""
    check_paths = []
    for doc in ROOT_DOCS:
        p = ROOT / doc
        if p.is_file():
            check_paths.append(p)
    for tree in [ROOT / ".claude" / "skills" / MASTER, ROOT / ".agents" / "skills" / MASTER]:
        if tree.is_dir():
            check_paths.extend(sorted(tree.rglob("*.md")))

    link_re = re.compile(r"\[([^\]]*)\]\(([^)]+)\)")
    for path in check_paths:
        text = strip_fenced_blocks(read_text(path))
        base = path.parent
        for _label, target in link_re.findall(text):
            # Skip absolute URLs and anchor-only links.
            if target.startswith("http://") or target.startswith("https://") or target.startswith("#"):
                continue
            # Strip fragment/query for existence check.
            target_path = target.split("#", 1)[0].split("?", 1)[0]
            if not target_path:
                continue
            resolved = (base / target_path)
            if not resolved.exists():
                errors.append(f"{path.relative_to(ROOT)}: broken local link -> {target}")


def check_installers(errors, add):
    unix_installer = ROOT / "install-global-unix.sh"
    win_installer = ROOT / "install-global-windows.ps1"
    if not unix_installer.is_file():
        errors.append("Missing install-global-unix.sh")
    else:
        data = unix_installer.read_bytes()
        if b"\r" in data:
            errors.append("install-global-unix.sh must use LF line endings (no \\r)")
    if not win_installer.is_file():
        errors.append("Missing install-global-windows.ps1")


def check_secrets(errors, add):
    for p in ROOT.rglob("*"):
        if (
            not p.is_file()
            or ".git" in p.parts
            or p.suffix.lower() not in TEXT_SUFFIXES
        ):
            continue
        data = read_text(p)
        for pat in SECRET_PATTERNS:
            if re.search(pat, data):
                errors.append(f"Possible credential pattern in {p.relative_to(ROOT)}")
                break


def main() -> int:
    errors, add = errors_collector()

    claude_tree = ROOT / ".claude" / "skills" / MASTER
    agents_tree = ROOT / ".agents" / "skills" / MASTER

    check_skill_md(claude_tree, errors, add)
    check_skill_md(agents_tree, errors, add)

    check_single_discoverable_skill(ROOT / ".claude" / "skills", errors, add)
    check_single_discoverable_skill(ROOT / ".agents" / "skills", errors, add)

    check_mirror_parity(claude_tree, agents_tree, errors, add)

    check_manifest(errors, add)
    check_playbook_hygiene(errors, add)
    check_markdown_links(errors, add)
    check_installers(errors, add)
    check_secrets(errors, add)

    if errors:
        print("VALIDATION FAILED")
        for e in errors:
            print("-", e)
        sys.exit(1)
    print("VALIDATION PASSED")
    print("Master skill:", MASTER)
    print("Internal references:", len(EXPECTED_MODULES))
    print("Discoverable skill entries: 1 (per tree x2)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
