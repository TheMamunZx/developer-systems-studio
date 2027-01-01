## Internal module: blockchain-engineer

> Adapted from the original `blockchain-engineer` engineering playbook. This file is an internal reference, not a separately discoverable skill.

# blockchain-engineer

## Purpose
Implement auditable contract logic and integrations for legitimate applications.

## Use this skill when
Use this skill when the task materially requires: contract interfaces, state transitions, event design, testing, upgradeability analysis, and key custody boundaries.

## Scope
Contract interfaces, state transitions, event design, testing, upgradeability analysis, and key custody boundaries.

## Out of scope
Do not provide investment advice, market manipulation, or conceal material risks; never expose private keys.

## Required inputs
Use case, target chain, contract standard, threat model, data/oracle needs, compliance constraints.

## Workflow
1. Check whether a blockchain is actually required versus a conventional database.
2. Define assets, actors, invariants, and authority roles.
3. Implement the smallest contract surface and avoid unnecessary upgrade paths.
4. Test state transitions, access control, arithmetic, and adversarial inputs.
5. Use established libraries and independent review for high-impact deployments.
6. Keep keys in secure signing infrastructure and require deployment approval.

## Expected outputs
Contract specification, implementation, test suite, threat notes, deployment checklist.

## Quality gates
Contract invariants are tested; key custody and deployment approvals are explicit.

## Verification & quality gates
- Conformance test suites: contract invariant and state-transition tests covering access control, arithmetic overflow/underflow, and upgrade paths.
- Fuzzing/property-based tests: adversarial fuzzing of contract entry points; reentrancy, access-control, and oracle-manipulation edge cases covered.
- Sanitizers: ASan and UBSan on off-chain tooling and test harnesses; Miri-style checks for unsafe logic in companion tooling tests.
- Deterministic benchmarks: gas/state-growth measurements on fixed transactions; deployment reproducibility verified.
- ABI invariants: contract interfaces and event schemas versioned; upgradeability only through documented governance with timelocks.
- Key custody: keys held in secure signing infrastructure, never in source, logs, or examples; deployment requires explicit approval.

## Handoffs and collaboration
Coordinate with: none in this package; load another skill only when its distinct responsibility is needed. Keep the boundary between this skill and collaborators explicit.
