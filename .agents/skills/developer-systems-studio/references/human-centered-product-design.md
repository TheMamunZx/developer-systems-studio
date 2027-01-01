# Module: Human-Centered Product Design

## Purpose
Create a distinct, coherent developer-tool experience grounded in developer needs, domain context, and the actual product brief — not generic template patterns. Users are developers, platform engineers, and SREs whose jobs-to-be-done include reproducing failures, shipping changes, interpreting diagnostics, and configuring systems.

## Use this module when
The product has a user-facing surface: CLI commands and flags, interactive prompts, terminal output, error messages, diagnostic reports, setup/onboarding flows, or configuration files for developer systems.

## Workflow
1. Identify primary users (developer, platform engineer, SRE), jobs-to-be-done, context, constraints, and accessibility needs.
2. Review product references and brand inputs; distinguish required patterns from inspiration; define the product's tone (terse and operational, or explanatory and teaching).
3. Define the command and flag grammar: verb-noun structure, consistent flag names, positional arguments, `--help` coverage, and sensible defaults.
4. Design error messages and diagnostics: plain-language cause, located context (file, line, cursor), suggested remediation, exit codes, and structured (JSON) output alongside human-readable text.
5. Establish terminal design tokens: ANSI color palette, monospace typography, spacing, progress bars, spinners, tables, prompts, confirmations, and behavior when output is not a TTY (no colors, no interactive prompts).
6. Build reusable interaction components with semantic states: success, warning, error, loading, empty, retry, interrupted (Ctrl+C), and permission denied.
7. Use realistic domain content (real error traces, real config snippets); avoid placeholder copy, fake metrics, and arbitrary decorative output.
8. Validate narrow terminals, wide terminals, non-TTY/piped output, colorblind-safe palettes, high contrast, reduced motion, and screen-reader compatibility.

## Anti-patterns to avoid
Cryptic error codes without explanation, non-zero exits with no hint, generic AI-template copy, surprise reformatting of user input, non-deterministic output, commands without `--help`, no JSON/machine-readable mode, secrets echoed to logs or stderr, and decorative animation in terminal output.

## Outputs
Developer journeys, command/flag grammar, error-message and diagnostic catalog, terminal design tokens, component rules, accessibility checklist.
