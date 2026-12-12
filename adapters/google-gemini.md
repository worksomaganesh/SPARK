# Google Gemini Adapter Notes

**Scope:** Gemini API integrations. Gemini API and Vertex AI may expose different surfaces and constraints; identify the exact integration.

## Mapping considerations
- Map canonical instructions to Gemini system instruction and content/part structures.
- Treat text, image, audio, video, and document inputs as distinct modality paths; verify selected model modalities and limits.
- Function calling returns a structured function-call proposal; the application executes the function and sends the result back. It does not grant execution privileges.
- Use response schema / structured output only where supported by the selected model and request configuration. Validate resulting data and handle blocked or incomplete responses.
- Context caching, thinking configuration, grounding, and other features are model- and API-dependent.
- Keep function declarations and response schemas conceptually separate; they serve different purposes.
- Do not infer capabilities from a Gemini model family name alone.

## Adapter checklist
- [ ] Record exact model ID and API surface (Gemini API or Vertex AI).
- [ ] Verify supported input/output modalities and context limits.
- [ ] Verify function calling and response-schema support independently.
- [ ] Test safety blocks, malformed function calls, incomplete outputs, and API errors.
- [ ] Apply host-side authorization and validate function arguments.
- [ ] Record caching/grounding configuration and returned metadata.

## Official references
- Gemini API: https://ai.google.dev/gemini-api/docs
- Function calling: https://ai.google.dev/gemini-api/docs/function-calling
- Structured output: https://ai.google.dev/gemini-api/docs/structured-output
- Models: https://ai.google.dev/gemini-api/docs/models
