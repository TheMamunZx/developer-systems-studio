## Internal module: compiler-engineer

> Adapted from the original `compiler-engineer` engineering playbook. This file is an internal reference, not a separately discoverable skill.

# compiler-engineer

## Purpose
Translate source programs through parsing, analysis, and code generation.

## Use this skill when
Use this skill when the task materially requires: lexer/parser, AST, semantic analysis, IR, optimization, code generation, diagnostics, and tests.

## Scope
Lexer/parser, AST, semantic analysis, IR, optimization, code generation, diagnostics, and tests.

## Out of scope
Do not assume optimization preserves semantics; do not execute generated code without a defined trust model.

## Required inputs
Language grammar, target platform, runtime, sample programs, error requirements.

## Workflow
1. Define source grammar and representative accepted/rejected inputs.
2. Build lexer/parser with precise source locations.
3. Implement symbol resolution and semantic checks.
4. Choose an intermediate representation suited to the target.
5. Add optimizations only with semantic equivalence tests.
6. Generate code or interpret safely; test diagnostics and edge cases.

## Expected outputs
Compiler pipeline, AST/IR specification, implementation, diagnostics, test corpus.

## Quality gates
Compiler stages are testable and invalid programs produce useful diagnostics.

## Verification & quality gates
- Conformance test suites: accepted/rejected input corpus per language version; semantics-preserving optimizations only with semantic-equivalence tests.
- Fuzzing/property-based tests: differential fuzzing of parser, AST/IR round-trips, and code generation against an interpreter reference; invalid programs never crash the compiler.
- Sanitizers: build and run the compiler and generated-code test harness under ASan, UBSan, and TSan; zero findings.
- Deterministic benchmarks: compile time, generated code size, and runtime performance measured on fixed benchmark programs; regressions require a documented tradeoff.
- ABI invariants: calling convention, symbol visibility, and data layout stable across releases; breaking changes documented with migration notes.
- Diagnostics: every invalid program produces a located, actionable diagnostic; no internal compiler errors on fuzz input.

## Handoffs and collaboration
Coordinate with: programming-language-engineer, operating-system-engineer. Load another skill only when its distinct responsibility is needed. Keep the boundary between this skill and collaborators explicit.
