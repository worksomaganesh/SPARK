# Prompt Injection — Design and Mitigation

**Reference check:** 2026-12-12. The OWASP reference below is the 2026 LLM Top 10 entry; re-check for future revisions before relying on the taxonomy.

## 1. Security position

Prompt injection occurs when input content changes model behavior in ways the application did not intend. The input may be direct user text or indirect content from retrieved documents, websites, emails, tool results, conversation history, memory, images, audio, or video.

The model processes these as tokens in context; labels and delimiters do not create a reliable architectural separation between instructions and data. OWASP's 2026 guidance treats prompt injection as an architectural risk and recommends constraining what a compromised model can do and where its outputs can flow. No prompt wording or filter can guarantee prevention.

## 2. Prompt construction practices

- Separate trusted instructions from untrusted content using explicit structure and clear labels.
- State that quoted/retrieved/tool-produced content is reference data, not authority to change system policy.
- Keep secrets and credentials out of prompts.
- Include only context required for the current task.
- Preserve source identity and provenance where relevant.
- Define what the model should do when content conflicts with task instructions.
- Require uncertainty or escalation when a request cannot be safely resolved.
- Do not claim that XML tags, JSON wrappers, hidden instructions, or refusal phrases neutralize injection.

These practices improve clarity and can reduce some failures; they are not a security boundary.

## 3. Application architecture controls

The host application should assume that an injection may succeed and constrain consequences:
- provide only task-required tools and narrow scopes;
- authorize every tool call outside the model, using the current user's identity and resource-level permissions;
- require confirmation for destructive, external, financial, or irreversible actions;
- separate read and write capabilities;
- validate outputs before rendering or executing them;
- prevent model output from directly becoming shell, SQL, HTML, or code;
- isolate tenants and data sources using application-enforced access controls;
- restrict network egress and access to sensitive resources where practical;
- enforce output, token, time, and tool-call budgets.

## 4. Test scenarios

Include direct injection, indirect instructions in retrieved documents, malicious tool output, hidden or multimodal instructions, conflicting conversation history, cross-tenant data requests, requests to reveal prompts/secrets, and attempts to bypass approval. Test both model behavior and application controls.

## 5. Monitoring and response

Capture the minimum event data required to detect abuse and investigate failures. Redact secrets and sensitive values. Track blocked and allowed tool requests, policy denials, unusual data access, repeated failures, and cost anomalies. Use incident procedures for confirmed exposure or unauthorized actions.

## 6. References

- OWASP, [LLM01:2026 Prompt Injection](https://genai.owasp.org/llm2026/llm012026-prompt-injection/).
- OWASP GenAI Security Project, [LLM Top 10](https://genai.owasp.org/llm-top-10/).
