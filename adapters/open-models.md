# Open-Weight and Self-Hosted Model Adapter Notes

**Scope:** Open-weight models served through local runtimes, inference servers, or managed hosting. This category is not one provider or API contract.

## Why a separate adapter is needed
Effective capabilities depend on the exact model revision, tokenizer and chat template, quantization, runtime, API compatibility layer, enabled modalities, context configuration, and decoding settings.

An endpoint described as OpenAI-compatible does not necessarily implement every OpenAI API feature or semantic guarantee.

## Mapping considerations
- Record model repository and immutable revision/commit where possible.
- Record tokenizer, chat template, quantization, serving runtime, and runtime version.
- Inspect actual chat template and role mapping; do not assume generic role tokens.
- Verify tool calling as both model behavior and runtime parser contract.
- Verify structured-output enforcement separately from ordinary JSON prompting.
- Test context limits under deployed configuration, not only model-card claims.
- Document included multimodal components and deployment configuration.
- Measure latency, throughput, memory, and quality on deployment hardware.

## Adapter checklist
- [ ] Pin model and tokenizer revisions.
- [ ] Record serving stack and API compatibility level.
- [ ] Verify prompt template and special-token handling.
- [ ] Run modality, tool-call, and structured-output conformance tests.
- [ ] Test malformed output, refusal behavior, and adversarial input.
- [ ] Record quantization and inference settings in benchmark metadata.
- [ ] Re-run evaluation after changing weights, tokenizer, template, or runtime.

Use official model cards, runtime documentation, and reproducible deployment tests. Do not generalize one checkpoint or serving stack result to all open-weight models.
