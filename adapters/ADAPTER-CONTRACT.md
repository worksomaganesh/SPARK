# SPARK Provider Adapter Contract

**Status:** V2 design specification.

## 1. Responsibilities
An adapter MUST:
- accept a provider-independent canonical prompt representation;
- identify provider, API surface, model ID/snapshot, and adapter version;
- map supported canonical elements to provider request fields;
- preserve instruction priority, task intent, constraints, examples, and untrusted-data boundaries;
- report unsupported, approximated, or lossy features instead of silently dropping them;
- expose effective capabilities and limits with provenance;
- normalize responses without erasing provider-specific status;
- distinguish refusals, incomplete outputs, tool requests, and API errors.

An adapter MUST NOT claim behavioral equivalence merely because two models accept similar request fields.

## 2. Canonical request envelope
A SPARK implementation SHOULD represent:
- task objective and success criteria;
- ordered instruction segments with trust classification;
- context and source provenance;
- task input, marked untrusted where applicable;
- optional examples;
- output contract, schema, constraints, and abstention behavior;
- optional tool declarations and host-side policy references;
- generation preferences;
- evaluation profile and test identifiers.

This is a conceptual contract, not a provider SDK schema. Implementations may use JSON, YAML, typed objects, or another representation.

## 3. Capability resolution
Resolve capabilities from current official API documentation, model-specific documentation, runtime metadata where available, and controlled conformance tests.

Each capability MUST be recorded as:
- supported: documented for this exact integration/model combination;
- unsupported: documented as unavailable;
- unknown: insufficient current evidence;
- conditional: supported only under named constraints.

Do not generalize a capability from one model to an entire provider.

## 4. Transformation rules
For each transformation, record the canonical source, provider target, semantic intent, behavior differences, information lost or approximated, fallback, and verification tests.

Never silently replace a stronger output constraint with a weaker one. If a required feature is unavailable, fail clearly or require explicit acceptance of a documented fallback.

## 5. Response normalization
The normalized result SHOULD distinguish completed output, refusal/policy block, tool-call request, incomplete/truncated result, provider/API error, timeout/cancellation, and usage/latency metadata when available.

Preserve raw response metadata securely where needed and permitted. Redact secrets and sensitive data.

## 6. Conformance tests
Test instruction/context mapping, variable escaping, output schema behavior, tool round trips, refusal and truncation handling, unsupported-feature behavior, untrusted-input boundaries, version changes, and representative task quality.

Record model ID, API version, adapter version, test-set version, date, and results. Re-run tests after model alias changes, snapshots, API migrations, or adapter modifications.

## 7. Security boundary
The host application MUST authenticate users, authorize each action, validate arguments, apply rate limits, obtain required approvals, and audit side effects. Model-generated tool requests are proposals, not authorization.

## 8. Versioning
Version adapters independently from SPARK core and provider APIs. Breaking mapping changes require a major adapter version or documented migration. Do not assume provider model aliases are immutable.
