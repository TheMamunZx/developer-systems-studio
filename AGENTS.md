# Agent operating guide

Developer Systems Studio is a v1.0.0 production-standard agent skill system
that coordinates end-to-end developer-systems engineering workflows across
multi-agent IDEs and CLIs.

## Canonical skill trees

The repository maintains two canonical skill trees at **100% SHA-256 parity**:

| Tree | Path |
|------|------|
| Primary | `.claude/skills/developer-systems-studio/SKILL.md` |
| Mirror | `.agents/skills/developer-systems-studio/SKILL.md` |

Both trees must be kept byte-for-byte identical (normalized SHA-256). The
single discoverable entry point is `SKILL.md`; specialist modules are internal
reference playbooks under each tree's `references/` directory.

- Inspect the target project before editing. Preserve its conventions and
  working behavior.
- Never invent tool, API, provider, or test capabilities. Verify them in the
  current environment.
- Ask before paid usage, destructive operations, production deployment, or
  external publication.
- Never commit secrets or private credentials.
- Report actual tests and unresolved limitations honestly.
- Never add phantom references to modules that do not exist in `references/`.
- Every playbook must have exactly one H1 (`# `) header.

## Supported agents (8)

Developer Systems Studio works identically across these multi-agent IDEs and
CLIs:

| Agent | Global install path |
|-------|---------------------|
| Google Antigravity | `$HOME/.gemini/antigravity/skills/developer-systems-studio` |
| Claude Code | `$HOME/.claude/skills/developer-systems-studio` |
| OpenAI Codex | `$HOME/.codex/skills/developer-systems-studio` |
| Cursor | `$HOME/.cursor/skills/developer-systems-studio` |
| VS Code GitHub Copilot | `$HOME/.copilot/skills/developer-systems-studio` |
| OpenCode | `$HOME/.config/opencode/skills/developer-systems-studio` |
| Gemini CLI | `$HOME/.gemini/skills/developer-systems-studio` |
| Windsurf | `$HOME/.codeium/windsurf/skills/developer-systems-studio` |

Use the provided installers to deploy globally:

- Unix/macOS/WSL: `./install-global-unix.sh --target all`
- Windows PowerShell: `.\install-global-windows.ps1 -Target all`

Single-agent examples: `--target antigravity`, `--target cursor`,
`--target vscode`, `--dry-run`, `--uninstall`.

## Internal specialist reference map

The Master Skill coordinates these internal playbooks:

- `programming-language-engineer` — language design and semantics
- `compiler-engineer` — compilation pipeline architecture
- `operating-system-engineer` — OS and kernel architecture
- `browser-engineer` — browser engine internals
- `database-internals-engineer` — database systems design
- `network-protocol-engineer` — network protocol design
- `blockchain-engineer` — blockchain and distributed systems
- `human-centered-product-design` — user experience and interface design
- `design-quality-critic` — design review and quality assessment
- `product-experience-engineer` — product usability and interaction

Internal modules are reference playbooks loaded by the Master Skill, not
separate skills to invoke.
