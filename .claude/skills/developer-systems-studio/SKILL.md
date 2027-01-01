---
name: developer-systems-studio
description: "Trigger this skill when the user asks to design, build, review, or deliver low-level developer systems: programming languages and DSLs, compilers, OS/kernel subsystems, browser engines, database internals, network protocols, blockchains, or CLI/developer-tools UX. It coordinates the work through internal specialist playbooks and works identically across multi-agent IDEs and CLIs: Antigravity, Claude Code, Codex, Cursor, VS Code Copilot, OpenCode, Gemini CLI, and Windsurf."
---

# Developer Systems Studio

## Mission
Engineer low-level systems through explicit specifications, staged implementations, conformance tests, fuzzing where appropriate, and measured performance.

## Activation triggers (positive)
Trigger this skill when the request materially involves any of the following:
- Defining or implementing a language, DSL, grammar, lexer/parser, type system, runtime, or standard library.
- Compiler work: AST, semantic analysis, IR, optimization, code generation, diagnostics.
- OS/kernel work: boot flow, processes, memory management, scheduling, filesystems, drivers, system calls, allocators.
- Browser/webview work: URL handling, parsing, DOM, layout, rendering, networking, storage, sandboxing.
- Database internals: pages, log-structured storage, B-trees/LSM, query planner, WAL, locks/MVCC, crash recovery.
- Network protocols: framing, encoding, versioning, state machines, authentication boundaries, RPC, TCP/QUIC-style transports.
- Blockchain/smart-contract work: contract interfaces, state transitions, event design, key custody, upgradeability analysis.
- Developer-tools UX: CLI command design, diagnostics, error messages, onboarding, DX/UX review.
- Any end-to-end systems project needing several of the above, coordinated through one workflow.

## Do not trigger (negative)
Do not trigger this skill when the request is purely any of the following:
- Generic web frontend or visual design work unrelated to developer tools or systems internals.
- Marketing copy, graphic design, or brand identity for non-developer products.
- Application business logic (CRUD apps, mobile apps, SaaS backends) with no systems component.
- Infrastructure provisioning, cloud deployment, or CI/CD pipeline authoring.
- Data analysis, ML model training, or data-pipeline work with no language, compiler, or systems angle.
When a request mixes systems work with generic application work, load only the relevant systems playbooks and treat the rest as out of scope.

## Task-to-module routing matrix
| Systems-engineering task | Module to load | Playbook file |
|---|---|---|
| Language/DSL design: syntax, semantics, types, expressions, control flow, runtime model, ergonomics | `programming-language-engineer` | `references/programming-language-engineer.md` |
| Lexer/parser, AST, semantic analysis, IR, optimization, code generation, diagnostics, tests | `compiler-engineer` | `references/compiler-engineer.md` |
| Kernel/allocator: boot flow, processes, memory management, scheduling, drivers, system calls | `operating-system-engineer` | `references/operating-system-engineer.md` |
| Layout/DOM engine: URL handling, parsing, DOM, layout, rendering, networking, storage, sandboxing | `browser-engineer` | `references/browser-engineer.md` |
| B-tree/LSM/WAL: pages, log storage, B-trees/LSM, query planner, locks/MVCC, crash recovery | `database-internals-engineer` | `references/database-internals-engineer.md` |
| TCP/QUIC/RPC: framing, encoding, versioning, errors, auth boundaries, state machines, transports | `network-protocol-engineer` | `references/network-protocol-engineer.md` |
| Consensus/VM: contract interfaces, state transitions, event design, upgradeability, key custody | `blockchain-engineer` | `references/blockchain-engineer.md` |
| CLI/DX/UX review: command structure, diagnostics, error messages, developer journeys, systems UX | `human-centered-product-design`, `design-quality-critic`, `product-experience-engineer` | `references/human-centered-product-design.md`, `references/design-quality-critic.md`, `references/product-experience-engineer.md` |

## Invocation contract
This is the only selectable skill in this repository. The specialist modules below are internal reference playbooks, not separate skills to invoke. Start from the user's brief, load only relevant references, and coordinate the complete workflow.

## Required inputs
Infer what is clear from the user's brief and repository. Identify only essential missing information. Typical inputs include goal, target users/platform, scope, references, constraints, existing stack, output format, budget, deadline, and acceptance criteria. Ask one concise clarification only when a missing fact blocks safe or correct execution; otherwise state reasonable assumptions and proceed.

## Operating protocol
1. Inspect the current repository, project instructions, files, configuration, and existing conventions before editing.
2. Translate the request into deliverables, explicit assumptions, non-goals, acceptance criteria, and risks.
3. Build a short phased plan. Prefer a working vertical slice over broad scaffolding that does not run.
4. Read the relevant internal references from the map below. Do not load unrelated modules or duplicate work.
5. Discover the actual tools, dependencies, APIs, providers, and runtime capabilities available in the current environment. Never invent tool names, provider availability, model IDs, endpoints, test results, or completed outputs.
6. Implement the requested outcome in the existing project. Preserve working behavior and avoid unnecessary rewrites.
7. Validate with the strongest available automated and manual checks. Fix issues found, then re-run the relevant checks.
8. Report exact files changed, commands/tests executed and results, deliverables created, unresolved issues, and what remains unverified.

## Internal specialist reference map
- `programming-language-engineer` — read `references/programming-language-engineer.md` when this capability is needed.
- `compiler-engineer` — read `references/compiler-engineer.md` when this capability is needed.
- `operating-system-engineer` — read `references/operating-system-engineer.md` when this capability is needed.
- `browser-engineer` — read `references/browser-engineer.md` when this capability is needed.
- `database-internals-engineer` — read `references/database-internals-engineer.md` when this capability is needed.
- `network-protocol-engineer` — read `references/network-protocol-engineer.md` when this capability is needed.
- `blockchain-engineer` — read `references/blockchain-engineer.md` when this capability is needed.
- `human-centered-product-design` — read `references/human-centered-product-design.md` when this capability is needed.
- `design-quality-critic` — read `references/design-quality-critic.md` when this capability is needed.
- `product-experience-engineer` — read `references/product-experience-engineer.md` when this capability is needed.

## Coordinated workflow
1. Define specification, target architecture, supported subset, compatibility, and non-goals.
2. Inspect existing implementation, toolchain, platform APIs, and reference specifications.
3. Design internal representations, state machines, interfaces, and invariants.
4. Implement a minimal vertical slice before expanding feature coverage.
5. Create unit, integration, conformance, fuzz, and regression tests as appropriate.
6. Measure correctness, resource behavior, performance, and portability.
7. Review memory safety, isolation, parser input handling, protocol validation, and threat model.
8. Document specification coverage, limitations, build instructions, and reproducible benchmarks.

## Expected deliverables
- technical specification and architecture
- incremental implementation
- conformance and regression tests
- benchmarks and safety analysis
- developer documentation

## Quality gates
- Requirements map to implemented behavior or clearly documented non-goals.
- The project builds/runs with available dependencies, or blockers are stated with evidence.
- Tests cover critical user flows or critical subsystem invariants.
- Security, privacy, accessibility, performance, and failure states are considered where relevant.
- Documentation matches the delivered implementation.
- No capability is described as complete unless the corresponding artifact exists and has been checked.

## Human-centered quality requirement
For any user-facing interface, load the human-centered design, design critique, and product-experience references. Apply them as quality gates throughout the work, not as a last-minute decoration pass. The result should be distinctive and fit the product domain, not a generic AI template.

## Security, privacy, and rights
- Protect secrets and personal data. Never place API keys, access tokens, passwords, signing keys, or private credentials in source files, prompts, examples, or logs.
- Use only dependencies, media, datasets, and assets with verified rights and compatible licenses.
- Do not claim external APIs, models, services, or tools are configured unless verified in the current environment.

## Approval gates
Ask before paid API/service usage, production deployment, public publication, destructive changes, external account actions, large cloud jobs, or changes that can incur charges. Do not ask for approval for ordinary reversible local edits within the user's requested scope.

## Stop conditions
Stop and explain the blocker when required permissions, credentials, source material, tools, dependencies, or target hardware are unavailable. Continue with independent work where possible, but do not simulate unavailable external generation or claim a final build succeeded.

## Final response format
Summarize: outcome; key implementation; files/artifacts; validation results; required user actions; known limitations. Be explicit about partial completion.
