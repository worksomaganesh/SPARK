# SPARK v2.0 — Implementation Plan

This document tracks the staged implementation of SPARK v2.0 on the `release/v2.0.0` branch. The existing `main` branch remains the v1 baseline until the release is reviewed and intentionally merged.

## Delivery batches

| Batch | Scope | Exit criteria |
|---|---|---|
| 0 | Repository baseline and release branch | Existing v1 content preserved; branch verified |
| 1 | V2 foundation: scope, core specification, architecture, terminology | Consistent definitions, scope boundaries, conformance criteria |
| 2 | Eight pillar guides | Clear responsibilities, boundaries, procedures, checklists |
| 3 | Methodologies and reusable prompt templates | Practical, attributed, task-appropriate patterns |
| 4 | Provider adaptation | Adapter contract, compatibility and evidence requirements |
| 5 | Optimization and evaluation | Reproducible workflow, metrics, overfitting and regression controls |
| 6 | Reliability, security, lifecycle, governance | Trust boundaries, external enforcement, versioning and contribution process |
| 7 | Examples, benchmark protocol, integrations | Examples are labeled; no unsupported performance claims |
| 8 | README, changelog, migration and documentation integration | Navigation, links, version statements and migration all agree |
| 9 | Validation and release candidate | Links, paths, consistency, content and repository diff reviewed |
| 10 | Merge and GitHub release | Approved changes merged; tag and release verified |

## Working rules

- Each batch is implemented and checked before the next begins.
- V1 content is preserved as historical material; do not delete it as part of migration.
- No release is announced until the release tag and GitHub release are verified.
- The framework is a prompt-engineering specification and methodology, not an agent runtime or hosted service.
- Provider behavior and third-party tool capabilities must be sourced and version-aware.
- Performance, reliability, or safety improvements must not be claimed without relevant reproducible evidence.

## Current status

- [x] Batch 0 — repository baseline checked; `main` remains unchanged; release branch exists.
- [ ] Batch 1 — V2 foundation.
- [ ] Batch 2 — eight pillars.
- [ ] Batch 3 — methodologies and templates.
- [ ] Batch 4 — provider adaptation.
- [ ] Batch 5 — optimization and evaluation.
- [ ] Batch 6 — reliability, security, lifecycle and governance.
- [ ] Batch 7 — examples, benchmarks and integrations.
- [ ] Batch 8 — README, changelog and migration integration.
- [ ] Batch 9 — release-candidate validation.
- [ ] Batch 10 — merge and release.
