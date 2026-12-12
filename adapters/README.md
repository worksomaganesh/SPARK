# SPARK v2.0 — Provider Adapters

Provider adapters translate SPARK's canonical prompt specification into provider/API-specific request structures. They preserve task intent, constraints, trust boundaries, and output semantics while making supported capabilities explicit.

## Included guides
- [Adapter contract](ADAPTER-CONTRACT.md)
- [Capability registry](CAPABILITY-REGISTRY.md)
- [OpenAI](openai.md)
- [Anthropic](anthropic.md)
- [Google Gemini](google-gemini.md)
- [Open-weight and self-hosted models](open-models.md)

## Core rule
SPARK is provider-agnostic at the design layer and provider-aware at implementation. Do not encode brand stereotypes as permanent truths. A capability belongs to a specific provider API, model identifier or snapshot, API version, account tier/region where relevant, and observation date.

## Workflow
1. Author the canonical prompt independently of any provider.
2. Select a target model and API integration.
3. Resolve capabilities from current official documentation and runtime metadata.
4. Transform only constructs requiring provider-specific representation.
5. Record unsupported or lossy transformations.
6. Run the same task suite against canonical and adapted versions.
7. Store adapter version, model identifier, API version, evidence, and evaluation result.

Adapters do not guarantee equivalent behavior across models, bypass safety policies, or replace runtime validation and authorization.

## Official references
- OpenAI: https://developers.openai.com/api/docs/
- Anthropic: https://docs.anthropic.com/en/api/overview
- Gemini: https://ai.google.dev/gemini-api/docs
