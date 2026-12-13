# Provider Capability Registry

**Documentation evidence checked:** 2026-12-13. Re-check the linked provider documentation before any production use; this date is not a guarantee that a capability remains available.

This registry defines how SPARK records provider capabilities. It is not a permanent feature comparison chart. Support varies by API, model, snapshot, region, account tier, and date.

## Capability record

| Field | Meaning |
|---|---|
| Provider | Provider name |
| API surface | Exact API/product surface |
| Model ID | Exact model or immutable snapshot |
| Capability | Feature being assessed |
| Status | supported / unsupported / unknown / conditional |
| Conditions | Required fields, limits, or exclusions |
| Evidence | Official documentation URL or reproducible test |
| Verified date | Date checked |
| Adapter version | Adapter implementation version |
| Test reference | Conformance test or benchmark ID |

## Capability categories
Track text and multimodal input/output, context limits, structured output, function/tool calling, parallel tool calls, prompt caching, streaming, reasoning controls, refusal metadata, batch processing, hosted tools, and data retention/residency controls separately.

Valid JSON is not the same as schema-constrained output. A tool-call schema is not necessarily the same as a response schema.

## Initial evidence snapshot
These references document features on their respective API surfaces; they do not assert universal support across every model.

| Provider | Evidence examples | Official references |
|---|---|---|
| OpenAI | Structured Outputs, tools/function calling, prompt caching | https://developers.openai.com/api/docs/guides/structured-outputs · https://developers.openai.com/api/docs/guides/tools · https://developers.openai.com/api/docs/guides/prompt-caching |
| Anthropic | API surface, prompt engineering, model-specific guidance, tool use | https://platform.claude.com/docs/en/api/overview · https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview · https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview |
| Google Gemini | Interactions API, function calling, structured output | https://ai.google.dev/gemini-api/docs/interactions-overview · https://ai.google.dev/gemini-api/docs/function-calling · https://ai.google.dev/gemini-api/docs/structured-output |

## Freshness policy
- Verify claims before production deployment or adapter release.
- Re-check after provider model/API changes.
- Prefer immutable model snapshots for reproducible evaluations.
- Mark stale evidence unknown rather than carrying forward old claims.
- Record date and exact documentation section or test artifact.
- Keep pricing, rate limits, availability, and regional support in a separately refreshed operational registry.

## Evidence hierarchy
1. Current official API documentation for the exact API surface.
2. Official model-specific documentation and release notes.
3. Runtime feature negotiation and returned metadata.
4. Reproducible controlled tests.
5. Secondary articles and community reports for discovery only.

A test proves behavior only for the tested configuration and time.
