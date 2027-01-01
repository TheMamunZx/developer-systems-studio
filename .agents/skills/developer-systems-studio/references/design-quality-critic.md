# Module: Design Quality Critic

## Purpose
Critically inspect an implemented developer interface (CLI, interactive tool, diagnostic output, configuration surface) and turn visible defects into prioritized, actionable fixes.

## Use this module when
An implemented developer tool or systems product needs a design audit: command naming, flag consistency, error message quality, terminal rendering, or accessibility of diagnostics.

## Review dimensions
- Command structure: verb/noun consistency, flag and argument naming, positional argument order, `--help` completeness, sensible defaults.
- Error messages: plain-language cause, located context (file/line/column), suggested remediation, correct exit codes, no raw stack traces shown to users.
- Diagnostics: human-readable output for terminals, structured JSON/machine output available, ANSI colors only when the output is a TTY, secrets redacted.
- Terminal rendering: line wrapping at narrow widths, tables, progress bars, spinners, prompts, and confirmations behave correctly when piped or resized.
- Accessibility: screen-reader-friendly output, color never the sole information carrier, ANSI/high-contrast overrides respected, reduced motion honored.
- Interaction states: loading, empty, error, retry, success, interrupted (Ctrl+C), partial-state preservation, and permission denied.
- Content quality: realistic wording, accurate labels, no invented proof points or fake social proof, honest status reporting.

## Workflow
1. Inspect the actual implementation and run it where possible; invoke real commands with valid, invalid, and missing input.
2. Capture representative output at target terminal widths, including piped/non-TTY and redirected cases.
3. Record each issue with evidence (command, flags, output), severity, user impact, and affected component or flag.
4. Separate objective defects (wrong exit code, crash, leaked secret) from subjective preferences (wording choices).
5. Fix high-severity and high-impact issues first: crashes on invalid input, misleading error messages, lost input, exposed secrets.
6. Re-run the same commands and terminal configurations; report remaining issues and verification notes.

## Outputs
Prioritized design audit, annotated issue list with evidence, remediation plan, and before/after verification notes.
