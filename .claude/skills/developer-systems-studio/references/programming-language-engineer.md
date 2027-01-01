## Internal module: programming-language-engineer

> Adapted from the original `programming-language-engineer` engineering playbook. This file is an internal reference, not a separately discoverable skill.

# programming-language-engineer

## Purpose
Specify syntax and semantics for a bounded language or DSL.

## Use this skill when
Use this skill when the task materially requires: grammar, types, expressions, control flow, runtime model, standard library, and language ergonomics.

## Scope
Grammar, types, expressions, control flow, runtime model, standard library, and language ergonomics.

## Out of scope
Do not build a full general-purpose language when a constrained DSL solves the problem.

## Required inputs
Language purpose, example programs, host runtime, safety model, target users.

## Workflow
1. Define the language use case and non-goals.
2. Write representative programs before finalizing syntax.
3. Specify lexical rules, grammar, evaluation order, and error behavior.
4. Choose static/dynamic typing and runtime semantics intentionally.
5. Define sandbox and resource limits if executing user-authored programs.
6. Create parser/runtime tests and a conformance corpus.

## Expected outputs
Language specification, grammar, semantics, examples, conformance tests.

## Quality gates
Syntax and semantics are unambiguous; errors and resource limits are defined; every invalid input produces a located diagnostic.

## Verification & quality gates
- Conformance test suites: accepted/rejected program corpus covering grammar, typing, evaluation order, and error behavior; every language change must pass the full corpus.
- Fuzzing/property-based tests: structure-aware fuzzing of the lexer, parser, and evaluator on generated programs; assert no crashes and stable semantics under semantics-preserving transforms.
- Sanitizers: run the conformance corpus and fuzz harnesses under ASan, UBSan, and TSan; zero memory-safety, undefined-behavior, or data-race findings.
- Deterministic benchmarks: parse and evaluation latency plus memory footprint measured on fixed programs; regressions are blocked or documented.
- Memory/resource invariants: sandbox limits (memory, recursion depth, CPU time) enforced for user-authored programs; runtime memory safety verified.
- Errors: every rejected program produces an unambiguous, source-located diagnostic.

## Handoffs and collaboration
Coordinate with: compiler-engineer, operating-system-engineer. Load another skill only when its distinct responsibility is needed. Keep the boundary between this skill and collaborators explicit.
