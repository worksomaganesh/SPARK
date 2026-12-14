# SPARK v2.0 — Implementation Plan

This plan tracks the staged v2.0 implementation. The requested working target is the repository's `main` branch; do not create additional working branches. Preserve v1 material and do not publish a release until validation and release approval are complete.

## Delivery batches

| Batch | Scope | Exit criteria |
|---|---|---|
| 0 | Repository baseline | Repository and default branch verified; v1 preserved |
| 1 | V2 foundation | Scope, core specification, architecture, terminology, and conformance approach documented |
| 2 | Eight pillars | Responsibilities, boundaries, workflows, and checklists documented |
| 3 | Methodologies and reusable prompt templates | Selection guidance, attributed methods, task templates, and safety boundaries documented |
| 4 | Provider adaptation | Adapter contract, capability discovery, versioning, and evidence requirements documented |
| 5 | Optimization and evaluation | Reproducible workflow, metrics, overfitting and regression controls documented |
| 6 | Reliability, security, lifecycle, governance | Trust boundaries, external enforcement, versioning, and contribution process documented |
| 7 | Examples, benchmark protocol, integrations | Examples labeled; benchmark protocol reproducible; integrations accurately scoped |
| 8 | README, changelog, migration and documentation integration | Navigation, links, version statements, and migration guidance agree |
| 9 | Validation and release candidate | Links, paths, consistency, content, and repository diff reviewed |
| 10 | Merge and GitHub release | Approved changes merged; tag and release independently verified |

## Working rules

- Complete and verify each batch before treating it as done.
- Preserve v1 content as historical material; do not delete it as part of migration.
- Do not create additional working branches.
- Do not announce a release until the Git tag and GitHub release are verified.
- SPARK is a prompt-engineering framework/specification, not an agent runtime or hosted service.
- Provider behavior and third-party tool capabilities must be sourced and version-aware.
- Performance, reliability, or safety improvements must not be claimed without relevant reproducible evidence.
- Prompts cannot enforce application permissions, guarantee correctness, or replace runtime validation.

## Status

- [x] Batch 0 — repository baseline inspected.
- [x] Batch 1 — V2 foundation files present on `main`; final consistency review completed and the Core Specification approved as normative v2.0 on 2026-12-13.
- [x] Batch 2 — eight pillar documents present on `main`.
- [x] Batch 3 — methodology selection guide and task templates present on `main`.
- [x] Batch 4 — provider adapter contract, capability registry, and provider-specific guidance present on `main`.
- [x] Batch 5 — optimization workflows, DSPy/GEPA guidance, evaluation methodology, metrics, dataset discipline, regression testing, Promptfoo integration, and report template present on `main`.
- [x] Batch 6 — threat modelling, prompt-injection guidance, output/tool security, privacy, incident response, governance, contribution standards, and v2 contribution-guide migration present on `main`.
- [x] Batch 7 — V2 end-to-end examples, synthetic JSONL fixtures, benchmark protocol and dataset card, DSPy/GEPA and Promptfoo integration guides, sample Promptfoo config/tests, and optional GitHub Actions pattern present on `main`.
- [x] Batch 8 — V2 README, documentation index, quick start, V1-to-V2 migration, installation, FAQ, roadmap, changelog, and archived V1 docs committed and link-checked.
- [x] Batch 9 — static documentation/artifact audit completed; automated CI validator subsequently passed for Markdown links/anchors, JSON, JSONL, and YAML. Live provider/benchmark execution status and publication gates are documented in [release-candidate audit](docs/RELEASE-CANDIDATE-AUDIT.md).
- [ ] Batch 10 — normative Core Specification approval is recorded (2026-12-13), provider/tool documentation was refreshed, release notes and dated changelog entry are prepared, and the guarded manual publisher workflow is committed. Static CI is passing. Remaining publication operations: configure the required `main` ruleset, manually dispatch `.github/workflows/publish-v2-release.yml` from `main` with `confirm_publish=true`, let the publisher re-run static validation and require the successful `Static integrity checks` GitHub check run on that exact commit, and independently verify the annotated tag and GitHub Release. Live model compatibility and benchmark results remain explicitly unclaimed because they were not run. See [release publishing guide](docs/RELEASE-PUBLISHING.md), [release checklist](docs/RELEASE-CHECKLIST.md), and [repository validator](scripts/validate_repository.py).
