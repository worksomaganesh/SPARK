# SPARK v2.0 — Security and Trust

SPARK defines prompt-engineering practices that support safer AI interactions. It does not provide application security controls, certify deployments, or make prompt injection impossible.

## Security guidance

- [Threat model](THREAT-MODEL.md) — assets, actors, attack surfaces, risk assessment, and assurance boundaries.
- [Prompt injection](PROMPT-INJECTION.md) — direct/indirect injection and layered mitigations.
- [Output and tool security](OUTPUT-AND-TOOL-SECURITY.md) — output validation, least privilege, action authorization, and approval.
- [Privacy and data handling](PRIVACY-DATA-HANDLING.md) — data minimization, classification, retention, and evaluation-data handling.
- [Failure and incident response](FAILURE-AND-INCIDENT-RESPONSE.md) — safe failure, containment, investigation, and recovery.

## Security ownership

SPARK prompt authors own prompt structure, clear trust labeling, task constraints, and documented limitations. Application operators own identity, authorization, data access, output sinks, tool execution, secrets, logging, monitoring, and incident response. Model providers own their documented service controls. These responsibilities must not be confused.

## Foundational references

- OWASP GenAI Security Project, [LLM01:2026 Prompt Injection](https://genai.owasp.org/llm2026/llm012026-prompt-injection/).
- OWASP, [Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/).
- NIST, [AI RMF Generative AI Profile (NIST AI 600-1)](https://doi.org/10.6028/NIST.AI.600-1).
- NIST, [SP 800-218A: Secure Software Development Practices for Generative AI](https://doi.org/10.6028/NIST.SP.800-218A).

These are reference frameworks, not SPARK certification requirements. Check their current editions and applicability for each project.
