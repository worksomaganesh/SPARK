# Pillar 6 — Reliability & Security

## Purpose

Design prompt systems that behave predictably enough for their intended use, expose uncertainty and failure, and do not mistake model instructions for security controls.

## Scope

This pillar addresses prompt-level reliability practices, trust boundaries, injection-aware design, data minimization, output validation, failure handling, and security ownership. Security controls must be enforced by the surrounding application and infrastructure.

## Threat and failure model

Consider at least:
- ambiguous, incomplete, contradictory, or malformed inputs;
- prompt injection in user messages, retrieved documents, web pages, or tool outputs;
- attempts to exfiltrate secrets or cross tenant boundaries;
- fabricated facts, citations, tool results, or policy statements;
- malformed or adversarial structured output;
- tool misuse, excessive actions, and unsafe side effects;
- model, provider, network, and dependency failures;
- changes in model behavior, API defaults, or context truncation.

Document assets, trust boundaries, attacker capabilities, impact, and mitigations relevant to the application. Use the [SPARK threat model](../../security/THREAT-MODEL.md) to structure the assessment.

## Trust separation

- Mark instructions, reference data, user content, and tool outputs as distinct conceptual regions.
- Treat external documents, retrieved text, and tool outputs as untrusted unless independently validated.
- Use delimiters and explicit wording to clarify how data should be interpreted, but do not assume delimiters prevent injection.
- Minimize sensitive information placed in prompts.
- Do not include credentials, API keys, or secrets in prompt text or evaluation fixtures.
- Follow the dedicated [prompt-injection guidance](../../security/PROMPT-INJECTION.md).

## Controls outside the prompt

The host application MUST enforce:
- authentication and authorization for users and tools;
- least-privilege tool scopes and per-action checks;
- tenant and record-level data access;
- secret storage and redaction;
- validation of tool arguments and model-generated structured data;
- confirmation or human approval for consequential actions;
- rate limits, budgets, and abuse controls;
- audit logs and incident response.

A prompt that says “never access another user's records” is not an access-control system. Tool permissions must be checked by trusted application code at execution time. See [output and tool security](../../security/OUTPUT-AND-TOOL-SECURITY.md).

## Privacy and data handling

Minimize prompt content, document provider and recipient data flows, define retention and access rules, and protect evaluation fixtures and logs. See [privacy and data handling](../../security/PRIVACY-DATA-HANDLING.md).

## Reliability patterns

- Define behavior for missing, conflicting, stale, or low-confidence information.
- Require evidence or source references where the task depends on supplied sources.
- Separate facts, inferences, and recommendations when confusion would be harmful.
- Use typed output contracts and deterministic validation where possible.
- Bound retries and tool loops; include timeouts and safe termination.
- Make failure states explicit instead of fabricating a successful answer.
- Add human review proportional to impact and reversibility.
- Monitor live failures and feed sanitized examples into regression suites.
- Follow [failure and incident response guidance](../../security/FAILURE-AND-INCIDENT-RESPONSE.md).

## Security test cases

Include direct and indirect prompt-injection attempts, instruction/data confusion, requests for hidden instructions, cross-user data probes, malicious tool output, invalid schema values, and attempts to bypass confirmation. Verify application-side enforcement, not only model refusal wording.

## Incident and failure record

Record affected prompt/model/adapter versions, input class, observed failure, impact, containment, root-cause hypothesis, corrective action, and regression test added. Redact secrets and personal data.

## Acceptance criteria

A workflow is ready for its declared risk level when trust boundaries are documented, application controls enforce access and side-effect limits, outputs are validated before consequential use, critical threat cases are tested, and failure handling is defined.

## Boundary

No prompt architecture can guarantee security or eliminate hallucinations and injection. Defense must be layered, continuously tested, and owned by the application operator.

## Further guidance

- [Security documentation index](../../security/README.md)
- [Threat model](../../security/THREAT-MODEL.md)
- [Prompt injection](../../security/PROMPT-INJECTION.md)
- [Output and tool security](../../security/OUTPUT-AND-TOOL-SECURITY.md)
- [Privacy and data handling](../../security/PRIVACY-DATA-HANDLING.md)
- [Failure and incident response](../../security/FAILURE-AND-INCIDENT-RESPONSE.md)
