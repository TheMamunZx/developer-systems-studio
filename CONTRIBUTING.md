# Contributing to Developer Systems Studio

Thank you for wanting to contribute! Developer Systems Studio is a v1.0.0
production-standard agent skill system that coordinates end-to-end
developer-systems engineering workflows across multi-agent IDEs and CLIs.

## How to contribute

1. **Fork the repository** and create a feature branch from `main`.
2. **Inspect before editing.** Read the target project, existing
   conventions, and working behavior before making changes.
3. **Make small, focused changes.** One logical change per pull request.
4. **Run validation** locally before opening a PR:
   ```bash
   python scripts/validate_pack.py
   python -m unittest discover -s tests -v
   ```
5. **Keep Python stdlib-only.** All repository scripts must use the Python 3
   standard library with zero pip dependencies.
6. **Open a pull request** against `main` with a clear description.

## Skill tree conventions (read before editing playbooks)

The repository maintains two canonical skill trees at 100% SHA-256 parity:

- `.claude/skills/developer-systems-studio/`
- `.agents/skills/developer-systems-studio/`

### Editing rules

- `.claude/skills/developer-systems-studio/SKILL.md` is the canonical master
  skill definition. Edit it here first.
- `.agents/skills/developer-systems-studio/SKILL.md` is the mirror for
  `.agents`-based agents. It must be kept byte-for-byte identical
  (normalized SHA-256) to the `.claude` copy.
- The 10 internal playbooks live in `references/` under both trees.
  - 7 core engineering playbooks:
    `programming-language-engineer`, `compiler-engineer`,
    `operating-system-engineer`, `browser-engineer`,
    `database-internals-engineer`, `network-protocol-engineer`,
    `blockchain-engineer`
  - 3 human-centered playbooks:
    `human-centered-product-design`, `design-quality-critic`,
    `product-experience-engineer`
- Never add phantom references to modules that do not exist in `references/`.
- Every playbook must have exactly one H1 (`# `) header.
- After editing either tree, re-mirror and verify parity:
  ```bash
  # Re-copy .claude tree onto .agents tree, then:
  python scripts/validate_pack.py
  ```

### Adding or modifying a module

1. Create or edit the reference file under
   `.claude/skills/developer-systems-studio/references/`.
2. Mirror it to `.agents/skills/developer-systems-studio/references/`.
3. Update `SKILL.md` internal reference map and task-to-module routing matrix.
4. Update `skill-manifest.json` if the module list changes.
5. Run `python scripts/validate_pack.py` and
   `python -m unittest discover -s tests -v`.
6. Confirm 100% SHA-256 parity between the two skill trees.

## Installation and local testing

- Unix/macOS/WSL:
  ```bash
  ./install-global-unix.sh --target all --dry-run
  ./install-global-unix.sh --target all
  ```
- Windows PowerShell:
  ```powershell
  .\install-global-windows.ps1 -Target all -DryRun
  .\install-global-windows.ps1 -Target all
  ```

Single-agent examples: `--target antigravity`, `--target cursor`,
`--target vscode`, `--dry-run`, `--uninstall`.

## Supported agents

Antigravity, Claude Code, OpenAI Codex, Cursor, VS Code GitHub Copilot,
OpenCode, Gemini CLI, Windsurf.

## License

By contributing, you agree that your contributions will be licensed under the
MIT License (see `LICENSE`).

## Code of conduct

Please read and follow our [Code of Conduct](CODE_OF_CONDUCT.md).

## Security

See [SECURITY.md](SECURITY.md) for how to report vulnerabilities.
