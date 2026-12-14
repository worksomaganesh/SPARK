# SPARK v2.0.0

**Release date:** 2026-12-14  
**Specification status:** Approved by the repository owner on 2026-12-13.

## Overview

SPARK v2.0 is a modular, provider-aware prompt engineering framework specification for structuring, adapting, optimizing, evaluating, validating, versioning, and continuously improving AI prompts and prompt systems.

## Included

- Normative Core Specification, architecture, and terminology.
- Eight pillar guides covering structured prompt design, provider adaptation, optimization, evaluation, modular architecture, reliability and security, lifecycle/version management, and ecosystem integrations.
- Reusable prompt methodologies and task templates.
- Provider adapter contract and capability registry with provider-specific guidance.
- Optimization and evaluation workflows, including optional DSPy/GEPA and Promptfoo integrations.
- Security, privacy, governance, and incident-response guidance.
- End-to-end examples, synthetic benchmark fixtures, and a documented benchmark protocol.
- V1-to-V2 migration guidance and preserved V1 documentation snapshots.
- Repeatable static repository validation and GitHub Actions automation.

## Scope and boundaries

SPARK standardizes prompt-engineering practices and artifacts. It is not an agent runtime, model-training method, hosted service, deployment platform, or application authorization system. Host applications remain responsible for identity, access control, data access, tool permissions, execution, validation, approval, and audit.

## Validation evidence

- Repository integrity: automated GitHub Actions static validation passed. The publication workflow re-runs the validator against the exact source commit before creating the tag or publishing the Release and records the source commit and workflow run.
- Live provider/model evaluation: **Not run**. The release does not claim tested compatibility for a particular provider/model/API combination.
- Benchmarks: included datasets are synthetic fixtures. **No measured benchmark results or provider rankings are published.**

## Known limitations

- Prompt instructions do not guarantee deterministic outputs, factual correctness, security, or equivalent behavior across providers.
- Evaluation findings apply only to the tested models, configurations, datasets, and conditions.
- Provider and third-party APIs can change; verify exact model/API/tool versions before production use.
- Synthetic fixtures and illustrative integrations are not evidence of model performance or live integration compatibility.

## Migration

See the [V1-to-V2 Migration Guide](https://github.com/worksomaganesh/SPARK/blob/main/docs/MIGRATION-v1-to-v2.md).
