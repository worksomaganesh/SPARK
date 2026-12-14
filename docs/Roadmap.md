# SPARK v2.0 — Roadmap

This roadmap reflects the staged v2.0 documentation and repository work. It is a project-status document, not a promise of future delivery dates.

## Project direction

SPARK's focus is **advanced prompt engineering**: moving from writing individual prompts toward engineering reliable, maintainable prompt systems.

SPARK remains a prompt engineering framework and specification. General model training, agent runtimes, orchestration platforms, and application security products remain outside the core scope.

## V2.0 implementation status

| Batch | Scope | Status |
|---|---|---|
| 0 | Repository baseline and preservation | Complete |
| 1 | Core specification, architecture, terminology | Approved as normative v2.0 specification on 2026-12-13 |
| 2 | Eight pillars | Implemented |
| 3 | Methodologies and task templates | Implemented |
| 4 | Provider adaptation and capability registry | Implemented |
| 5 | Optimization and evaluation workflows | Implemented |
| 6 | Reliability, security, privacy, and governance | Implemented |
| 7 | Worked examples, benchmark protocol, and integrations | Implemented |
| 8 | README, changelog, quick start, migration, and navigation | Complete |
| 9 | Final validation and release candidate | Static audit and automated CI validation passed; owner approval recorded |
| 10 | Git tag and GitHub release | Guarded GitHub Actions publisher and release notes prepared; configure the `main` ruleset, dispatch publisher, then verify tag and Release |

The checklist in [V2-IMPLEMENTATION-PLAN.md](../V2-IMPLEMENTATION-PLAN.md) is the operational source of truth for batch completion.

## V2.0 release gates

Before declaring v2.0.0 released, the project should complete:

- repository-wide internal-link and path validation through the automated CI workflow;
- terminology and normative-language consistency review and owner approval of the Core Specification;
- provider and tool reference freshness checks, with version-dependent compatibility boundaries documented;
- examples, YAML, JSONL, and schema/configuration checks;
- explicit statement that live provider evaluation and measured benchmarks were not run, with no empirical claims published;
- changelog, migration, and version metadata consistency;
- security/privacy and licensing review;
- branch-protection decision, immutable Git tag creation, and GitHub release verification.

## Post-V2 ideas

The following are possible future directions, not committed milestones or release promises:

- additional adapter coverage for more provider APIs and self-hosted runtimes;
- optional machine-readable prompt manifests and validation tooling;
- expanded benchmark datasets and community-contributed evaluations;
- additional domain examples and learning materials;
- optional documentation or prompt-authoring interfaces.

Each proposal should be evaluated against SPARK's scope, maintenance cost, evidence requirements, and contribution process before becoming a roadmap commitment.
