# Anthropic Adapter Notes

**Scope:** Anthropic Claude API integrations, primarily the Messages API. Verify exact model and API support before applying a technique. **Official documentation links reviewed:** 2026-12-13.

## Mapping considerations
- Map canonical instructions to the API's system field and conversation messages according to the current Messages API contract.
- XML-style tags can separate instructions, context, examples, and input data. They are organizational delimiters, not a security boundary.
- Use clear task instructions, explicit output requirements, and representative examples where evaluation shows benefit.
- For long-context tasks, structure documents and metadata consistently; test placement and retrieval behavior on the target model rather than assuming a universal ordering rule.
- Treat tool use as a model request. The application remains responsible for execution and authorization.
- Thinking controls, prompt caching, structured outputs, and tool capabilities vary by model/API version; resolve them from current model-specific documentation.
- Do not transfer recommendations for one Claude generation to another without testing.

## Adapter checklist
- [ ] Record exact model identifier and Messages API version.
- [ ] Preserve system instructions and message ordering.
- [ ] Safely serialize inserted untrusted data.
- [ ] Test delimited sections with adversarial input.
- [ ] Verify tool-use request/response cycles and host authorization.
- [ ] Verify output-format and thinking configuration for the selected model.
- [ ] Re-evaluate prompts after model migrations.

## Official references
- API overview: https://platform.claude.com/docs/en/api/overview
- Prompt engineering overview: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview
- Prompting best practices: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
- Tool use: https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview
