---
name: Bug report
about: Create a report to help us improve Developer Systems Studio
title: "[BUG] "
labels: ["bug"]
assignees: ""
---

## Description

A clear and concise description of what the bug is.

## To Reproduce

Steps to reproduce the behavior:
1. Run `python scripts/validate_pack.py` (or specify command)
2. See error

## Expected behavior

A clear and concise description of what you expected to happen.

## Environment

- OS: [e.g. ubuntu-latest, windows-latest, macOS]
- Python version: [e.g. 3.12]
- Agent: [e.g. Claude Code, OpenCode, Cursor, Gemini CLI]
- Target: [e.g. all, claude, cursor, vscode]

## Additional context

Add any other context, logs, or screenshots about the problem here.

## Checklist

- [ ] I ran `python scripts/validate_pack.py`
- [ ] I ran `python -m unittest discover -s tests -v`
- [ ] I verified `.claude` and `.agents` skill trees are at 100% SHA-256 parity
- [ ] I reviewed the CONTRIBUTING guide
