## Internal module: network-protocol-engineer

> Adapted from the original `network-protocol-engineer` engineering playbook. This file is an internal reference, not a separately discoverable skill.

# network-protocol-engineer

## Purpose
Define interoperable message formats and connection behavior.

## Use this skill when
Use this skill when the task materially requires: framing, encoding, versioning, errors, authentication boundaries, timeouts, and protocol tests.

## Scope
Framing, encoding, versioning, errors, authentication boundaries, timeouts, and protocol tests.

## Out of scope
Do not implement covert channels, interception, or unauthorized network manipulation.

## Required inputs
Use case, endpoints, threat model, transport, message sizes, compatibility requirements.

## Workflow
1. Define actors, states, messages, and expected transitions.
2. Specify framing, encoding, version negotiation, and error semantics.
3. Set bounds for message size, timeouts, and resource usage.
4. Design authentication and replay protection appropriate to the use case.
5. Implement parser validation and robust handling of malformed inputs.
6. Run interoperability and fuzz/property tests in a controlled environment.

## Expected outputs
Protocol specification, state machine, reference implementation, interoperability tests.

## Quality gates
Protocol is documented, bounded, versionable, and robust against malformed inputs.

## Verification & quality gates
- Conformance test suites: protocol specification with state machine; interoperability suite between independent implementations; version negotiation tested across versions.
- Fuzzing/property-based tests: malformed frame and encoding fuzzing; model-based testing of state-machine transitions; malformed input never crashes a peer.
- Sanitizers: ASan, UBSan, and TSan on the parser and connection logic; Miri-style checks in test harnesses.
- Deterministic benchmarks: handshake, throughput, and latency on fixed message sizes; memory and file-descriptor bounds enforced under load.
- Robustness invariants: message size bounds enforced, no unbounded buffering, timeouts applied to every connection.
- Auth boundaries: authentication and replay protection matched to the threat model; secrets never logged or transmitted in the clear.

## Handoffs and collaboration
Coordinate with: operating-system-engineer. Load another skill only when its distinct responsibility is needed. Keep the boundary between this skill and collaborators explicit.
