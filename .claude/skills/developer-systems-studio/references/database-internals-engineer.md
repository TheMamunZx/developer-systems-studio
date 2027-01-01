## Internal module: database-internals-engineer

> Adapted from the original `database-internals-engineer` engineering playbook. This file is an internal reference, not a separately discoverable skill.

# database-internals-engineer

## Purpose
Understand storage, indexing, query execution, concurrency, and recovery mechanisms.

## Use this skill when
Use this skill when the task materially requires: pages, log-structured storage, B-trees/LSM concepts, query planner, WAL, locks/MVCC, and crash recovery.

## Scope
Pages, log-structured storage, B-trees/LSM concepts, query planner, WAL, locks/MVCC, and crash recovery.

## Out of scope
Do not replace a production database with a toy engine without suitability testing and explicit approval.

## Required inputs
Learning/product goal, data model, durability expectations, benchmark workload, implementation language.

## Workflow
1. Define a narrow engine feature and correctness contract.
2. Choose page/record format and durability assumptions.
3. Implement storage and indexing with corruption detection.
4. Add transaction/concurrency semantics incrementally.
5. Test crash/recovery, randomized operations, and consistency invariants.
6. Benchmark against a declared workload and compare with established systems.

## Expected outputs
Internal architecture, data format notes, query plan, correctness tests, benchmark report.

## Quality gates
Durability claims are proven by recovery tests; performance results are reproducible.

## Verification & quality gates
- Conformance test suites: ACID invariants (atomicity, consistency, isolation, durability) tested at the declared isolation level; corruption detection verified on page reads.
- Fuzzing/property-based tests: randomized read/write/delete/abort workloads with consistency-invariant checking; linearizability verified where claimed.
- Sanitizers: ASan, UBSan, and TSan on the storage engine and recovery harness; Miri-style checks for unsafe page/buffer logic in tests.
- Deterministic benchmarks: throughput and latency on a declared workload; page-cache hit rate and WAL write amplification measured and reported.
- ABI/memory invariants: on-disk page format versioned with backward compatibility; buffer pool bounded with no leaked pages or WAL segments.
- Crash recovery: power-loss and crash injection at WAL/checkpoint boundaries; recovery restores the last consistent committed state with no data loss beyond the committed window.

## Handoffs and collaboration
Coordinate with: compiler-engineer. Load another skill only when its distinct responsibility is needed. Keep the boundary between this skill and collaborators explicit.
