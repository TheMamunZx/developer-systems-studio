## Description

Brief description of the change.

## Related issue

Fixes #

## Checklist

- [ ] Mirror parity: `.claude` and `.agents` skill trees are at 100% SHA-256 parity
- [ ] Validator passes: `python scripts/validate_pack.py`
- [ ] Smoke tests pass: `python -m unittest discover -s tests -v`
- [ ] Installer dry-run checked (`--dry-run` / `-DryRun`)
- [ ] Docs synchronized (`README.md`, `README_BN.md`, `AGENTS.md`, `CHANGELOG.md`)
- [ ] No secrets or credentials committed
- [ ] Python stdlib-only (zero pip dependencies)

## Agent support affected

- [ ] antigravity
- [ ] claude-code
- [ ] codex
- [ ] cursor
- [ ] vscode-copilot
- [ ] opencode
- [ ] gemini-cli
- [ ] windsurf
