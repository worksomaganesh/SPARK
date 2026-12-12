# OpenAI Adapter Notes

**Scope:** OpenAI API integrations. This guide does not imply that every model supports every feature.

## Mapping considerations
- Map canonical instructions and conversation content to the selected API's documented request structure.
- Select the API surface deliberately, such as Responses API or Chat Completions, and record it with the model ID.
- For structured responses, use Structured Outputs with a supported JSON Schema when the selected model/API supports the required schema subset. Handle refusals, incomplete output, API errors, and business-rule validation separately.
- Use function calling when the model needs to request application functionality. The host application executes and authorizes the action.
- Treat provider-hosted tools and custom functions as distinct integration types.
- Prompt caching depends on eligible matching prefixes and supported model/API settings; do not assume every repeated prompt is cached.
- Preserve the full response item structure; do not assume the first output item is always user-facing text.

## Adapter checklist
- [ ] Record model ID/snapshot and API surface.
- [ ] Check supported-model documentation for every required feature.
- [ ] Map instruction hierarchy deliberately.
- [ ] Verify schema compatibility and refusal handling.
- [ ] Verify tool-call lifecycle, authorization, and result mapping.
- [ ] Test streaming, truncation, cancellation, and errors.
- [ ] Record cache behavior only from returned metadata and current docs.

## Official references
- Structured Outputs: https://developers.openai.com/api/docs/guides/structured-outputs
- Tools: https://developers.openai.com/api/docs/guides/tools
- Prompt caching: https://developers.openai.com/api/docs/guides/prompt-caching
- Prompt engineering: https://developers.openai.com/api/docs/guides/prompt-engineering
