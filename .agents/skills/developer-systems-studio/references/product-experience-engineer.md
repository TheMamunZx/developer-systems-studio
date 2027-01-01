# Module: Product Experience Engineer

## Purpose
Make complete developer journeys understandable, efficient, trustworthy, and resilient — not merely visually attractive. Applies to CLI tools, developer dashboards, diagnostic consoles, and configuration surfaces for systems products.

## Use this module when
The product is a developer-facing tool and you need end-to-end behavior: onboarding (install → first command), daily flows, failure and recovery paths, destructive actions, and machine-readable output.

## Workflow
1. Map entry points (installer, `npm install`/`cargo install`/binary download, first command invocation), user goals, decision points, permissions, and completion states.
2. Identify friction, ambiguity, unnecessary steps, and inaccessible interactions across install, configure, run, and diagnose flows.
3. Define behavior for loading, empty, error, retry, success, offline, and interrupted states; preserve user input across recoverable failures; handle Ctrl+C and partial-state cleanup.
4. Make feedback immediate and meaningful: progress indicators for long operations, summary after batch operations, located context in errors.
5. Explain data use, destructive actions, costs, and permissions at the point of decision; require explicit confirmation for destructive commands (`--force` escape hatch, never silent).
6. Validate onboarding, navigation, search, forms, undo/confirmation, and responsive terminal interaction (narrow/wide, piped, non-TTY).
7. Use analytics or user testing only when available and authorized; do not invent user research findings.

## Outputs
Journey maps, interaction specifications, UX issue register, usability acceptance criteria, and validation plan.
