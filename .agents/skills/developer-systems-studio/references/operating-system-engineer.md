## Internal module: operating-system-engineer

> Adapted from the original `operating-system-engineer` engineering playbook. This file is an internal reference, not a separately discoverable skill.

# operating-system-engineer

## Purpose
Design educational or product-specific OS subsystems with clear hardware boundaries.

## Use this skill when
Use this skill when the task materially requires: boot flow, processes, memory management, scheduling, filesystems, drivers, and system calls.

## Scope
Boot flow, processes, memory management, scheduling, filesystems, drivers, and system calls.

## Out of scope
Do not modify a live host OS or flash devices; use emulators/virtual machines and preserve recovery paths.

## Required inputs
Target architecture, emulator/VM, boot method, subsystem goal, toolchain.

## Workflow
1. Choose one bounded subsystem and define its interface.
2. Set up a disposable emulator/VM and reproducible toolchain.
3. Document boot, memory, interrupt, and privilege assumptions.
4. Implement incrementally with serial logs and assertions.
5. Test normal and failure paths in the emulator.
6. Document unsupported hardware and safe recovery steps.

## Expected outputs
Subsystem design, build instructions, emulator test plan, known limitations.

## Quality gates
Work remains isolated in an emulator/VM; build and boot steps are reproducible.

## Verification & quality gates
- Conformance test suites: subsystem interface contract exercised in the emulator/VM; boot output and serial logs reproducible across runs.
- Fuzzing/property-based tests: syscall and driver input fuzzing with malformed buffers; failure paths must not panic or corrupt state.
- Sanitizers: kernel/KASAN and UBSan where the toolchain supports them; Miri-style checks for unsafe logic in host test harnesses.
- Deterministic benchmarks: scheduler latency, context-switch cost, and allocator throughput on fixed workloads; regressions blocked.
- Memory invariants: page-table consistency, no double-free or use-after-free in the physical allocator, defined out-of-memory behavior.
- Crash recovery: injected panics and crashes followed by emulator reset; safe recovery path verified and documented.

## Handoffs and collaboration
Coordinate with: compiler-engineer, network-protocol-engineer, database-internals-engineer. Load another skill only when its distinct responsibility is needed. Keep the boundary between this skill and collaborators explicit.
