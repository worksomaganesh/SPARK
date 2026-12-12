# Pillar 7 — Lifecycle & Version Management

## Purpose
Keep prompt systems maintainable by tracking changes, dependencies, compatibility, evaluation evidence, approvals, and rollback options.

## Scope
This pillar covers prompt artifact versioning, release records, change classification, provenance, compatibility, deprecation, and operational feedback. SPARK specification versioning and an individual prompt's version are separate concerns.

## Versioning
Use Semantic Versioning for SPARK specification releases:
- **MAJOR:** incompatible normative changes or removal of established requirements.
- **MINOR:** backward-compatible additions.
- **PATCH:** backward-compatible clarifications or corrections.

Prompt artifacts may use SemVer or another documented scheme. Released versions should be immutable and traceable.

## Prompt release manifest
A maintained prompt release should record prompt ID and version, change summary, canonical intent and component versions, adapter version, provider/model identifier, relevant parameters, evaluation dataset and evaluator versions, results and known failures, release decision, owner/reviewer, release date, and rollback target. Never store secrets or unnecessary personal data.

## Change classes
- **Editorial:** no intended semantic effect; still inspect behaviorally important wording.
- **Behavioral:** changes instructions, context, examples, constraints, or output; requires task evaluation.
- **Compatibility:** changes provider, model, API, schema, or settings; requires adapter and task tests.
- **Risk / policy:** changes data handling, permissions, safety, or actions; requires security review.
- **Breaking:** changes required inputs, outputs, or consumer assumptions; requires migration guidance.

Classification determines review depth; it does not waive required tests.

## Release workflow
1. Propose the change and state its rationale.
2. Identify affected artifacts and dependencies.
3. Review the exact diff.
4. Run static checks and relevant tests.
5. Evaluate behavioral changes against a baseline.
6. Complete compatibility and security reviews as applicable.
7. Record evidence, limitations, and approval.
8. Publish an immutable version and release notes.
9. Monitor outcomes and retain a rollback path.

## Compatibility and deprecation
Document supported consumers, adapters, and model/API ranges. Deprecation notices should state affected versions, rationale, replacement, migration steps, and planned removal where known. Avoid silent breaking changes.

## Feedback and rollback
Collect operational failures and corrections with privacy controls. Convert validated failure patterns into regression cases; do not blindly add raw production data to optimization sets. A rollback should restore prompt, adapter, configuration, and relevant application contract—not just one text file.

## Acceptance criteria
A prompt system is lifecycle-managed when artifacts and dependencies are identifiable, behavioral changes have proportionate evidence, owners and approvals are recorded, compatibility is documented, and rollback is practical.

## Boundary
Versioning records change; it cannot guarantee reproducibility when providers, models, datasets, or infrastructure change independently.


## Governance integration

Use the repository's [change-control process](../../governance/CHANGE-CONTROL.md) for normative, compatibility, security, and breaking changes. Contributor responsibilities are defined in [contribution standards](../../governance/CONTRIBUTION-STANDARDS.md).
