# Security Policy

## Supported versions

| Version | Supported |
|---------|-----------|
| 1.0.x   | ✅        |
| < 1.0.0 | ❌        |

## Reporting a vulnerability

We appreciate your efforts to responsibly disclose your findings. Please
report security vulnerabilities through GitHub Security Advisories:

1. Go to the repository on GitHub.
2. Click the **Security** tab, then **Advisories**, then
   **Report a vulnerability**.
3. Describe the issue, including steps to reproduce, impact, and any
   suggested remediation.

Do **not** file a public issue for security vulnerabilities. Private reports
via GitHub Security Advisories are preferred so the issue can be addressed
before public disclosure.

## Scope

In scope:
- The `developer-systems-studio` skill package and its internal playbooks
- The installer scripts (`install-global-unix.sh`,
  `install-global-windows.ps1`)
- The validation and scaffolding scripts
  (`scripts/validate_pack.py`, `scripts/new_project.py`)

Out of scope:
- Issues in third-party AI agents or IDEs (Claude Code, Codex, Cursor,
  OpenCode, Gemini CLI, Windsurf, etc.)
- Issues in your local development environment or toolchain
- Social engineering or physical access attacks

## Response

We will acknowledge receipt of your report and work with you to understand
and resolve the issue. Disclosure timelines depend on the severity and
complexity of the vulnerability.

## License

This project is licensed under the MIT License. See `LICENSE`.
