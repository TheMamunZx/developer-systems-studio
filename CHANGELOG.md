# Changelog

## [1.0.0] - 2027-01-01

### Multi-agent support & global installers
- Added production-grade global installers for all 8 supported AI agents:
  Google Antigravity, Claude Code, OpenAI Codex, Cursor, VS Code GitHub
  Copilot, OpenCode, Gemini CLI, Windsurf.
- `install-global-unix.sh` (bash, executable) and
  `install-global-windows.ps1` (PowerShell 5.1 / 7+) with `--target`,
  `--dry-run`, `--uninstall`, `--help`, and a safety guard against unsafe
  deletion paths.

### Master Skill (`SKILL.md`) upgrades
- Sharp, concrete `description` stating when to trigger and multi-agent
  IDE/CLI support.
- Added explicit **Activation Triggers** (positive) and **Do Not Trigger**
  (negative) sections.
- Added **Task-to-Module Routing Matrix** mapping concrete systems-engineering
  tasks (lexer/parser/IR, kernel/allocator, layout/DOM engine, B-tree/LSM/WAL,
  TCP/QUIC/RPC, consensus/VM, CLI/DX/UX review) to the 10 internal playbooks.

### Playbook hardening (10 playbooks)
- Removed duplicate `#` H1 headers from all 7 core engineering playbooks
  (exactly one H1 per file).
- Removed all phantom handoff references to non-existent modules across the
  6 affected playbooks; `Coordinate with:` now references only modules that
  exist in `references/`.
- Replaced repetitive boilerplate "Operating rules" with concrete
  systems-engineering quality gates (conformance test suites, fuzzing/
  property-based tests, sanitizers ASan/UBSan/TSan/Miri, deterministic
  benchmarks, ABI/memory/crash-recovery invariants).
- Deepened the 3 human-centered playbooks for developer tools, CLIs,
  diagnostics, error messages, and systems UX.

### Tooling & validation
- Hardened `scripts/validate_pack.py`: CRLF-safe frontmatter on both skill
  trees, single-discoverable-skill check on both trees, normalized SHA-256
  mirror parity, manifest validation, playbook hygiene, code-block-aware
  Markdown link check, installer checks, secret-pattern scan.
- Upgraded `scripts/new_project.py`: strict project name validation, creates
  `docs/`, `src/`, `tests/`, `artifacts/`, starter `README.md`, copies the 3
  templates into `docs/` (`--no-templates` to skip).
- Added stdlib `tests/test_smoke.py` (unittest) covering the validator,
  project scaffolder, manifest structure, and installer scripts.

### CI & community health
- Added `.github/workflows/ci.yml`: push/PR to `main` and `workflow_dispatch`,
  matrix `ubuntu-latest` + `windows-latest`, Python 3.12.
- Added MIT `LICENSE` (Copyright (c) 2026-2027 Mamun Mondal).
- Added 100% GitHub Community Health files: `CONTRIBUTING.md`,
  `CODE_OF_CONDUCT.md`, `SECURITY.md`, issue templates, PR template.

### Documentation
- Refreshed `README.md` and `README_BN.md` for v1.0.0 multi-agent support
  with badges, multi-agent install section, agent/path table, and validation
  commands.
- Updated `AGENTS.md` to document both canonical skill trees at 100%
  SHA-256 parity and list all 8 supported agents.

## 0.1.0
- Initial single-master-skill package.
- Added internal specialist reference playbooks.
- Added project brief, delivery report, decision log, and validator.
