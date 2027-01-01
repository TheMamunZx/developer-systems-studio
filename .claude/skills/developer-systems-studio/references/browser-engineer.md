## Internal module: browser-engineer

> Adapted from the original `browser-engineer` engineering playbook. This file is an internal reference, not a separately discoverable skill.

# browser-engineer

## Purpose
Implement or analyze navigation, document rendering, networking, storage, and browser security boundaries.

## Use this skill when
Use this skill when the task materially requires: URL handling, parsing, DOM, layout, rendering, networking, storage, sandboxing, and accessibility.

## Scope
URL handling, parsing, DOM, layout, rendering, networking, storage, sandboxing, and accessibility.

## Out of scope
Do not bypass browser security or build stealth tracking/credential collection features.

## Required inputs
Target scope (full browser, embedded webview, or component), platform, standards target, security needs.

## Workflow
1. Clarify whether the goal is a browser app, embedded webview, or rendering-engine research.
2. Use established standards and libraries where appropriate.
3. Separate navigation/network, parsing, layout, rendering, and storage layers.
4. Enforce origin isolation, permission prompts, safe downloads, and sandboxing.
5. Test standards compatibility, malformed content, performance, and accessibility.
6. Document unsupported features and threat model.

## Expected outputs
Browser architecture, component implementation, compatibility tests, threat boundaries.

## Quality gates
Security boundaries are explicit and standards claims are verified against test suites.

## Verification & quality gates
- Conformance test suites: standards test suites for parsing, DOM, layout, rendering, networking, and storage, with documented pass rates and known gaps.
- Fuzzing/property-based tests: malformed HTML/CSS/script input fuzzing; layout and paint must never crash or leak memory on adversarial content.
- Sanitizers: ASan, UBSan, and TSan on the renderer and network stack; Miri-style checks for unsafe bindings in test harnesses.
- Deterministic benchmarks: navigation, layout, and paint timing on fixed pages; memory growth bounded across reloads and navigations.
- Memory/safety invariants: origin isolation enforced, no cross-origin data leaks, no use-after-free in the DOM tree.
- Security boundaries: sandboxing, permission prompts, safe downloads, and same-origin/CSP policy verified; unsupported features documented in the threat model.

## Handoffs and collaboration
Coordinate with: network-protocol-engineer. Load another skill only when its distinct responsibility is needed. Keep the boundary between this skill and collaborators explicit.
