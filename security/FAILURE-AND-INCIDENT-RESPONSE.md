# Failure Handling and Security Incident Response

## 1. Safe failure states

A prompt system should distinguish:
- missing or insufficient input;
- ambiguous or conflicting requirements;
- unsupported provider capability;
- schema or business-rule validation failure;
- model refusal or policy block;
- incomplete/truncated model response;
- tool authorization denial;
- provider, network, or runtime error;
- suspected prompt injection or data exposure;
- uncertain or unverified side effects.

Do not convert an unknown state into a success claim. Return a bounded, understandable status and the next safe step.

## 2. Reliability controls

- Bound retries, model calls, tool calls, output length, and total execution time.
- Retry only when appropriate; use idempotency protection for side-effecting operations.
- Apply timeouts, cancellation, backoff, and circuit-breaking in the host application.
- Fail closed for permission checks and sensitive data access.
- Avoid silently falling back to a weaker provider/model capability when a required constraint is lost.
- Do not continue an action loop after authorization failure or ambiguous side effects.
- Preserve enough state for reconciliation without retaining unnecessary sensitive content.

## 3. Incident triggers

Examples include confirmed or suspected sensitive data disclosure, unauthorized tool execution, cross-tenant access, secret exposure, prompt injection causing material side effects, malicious dependency compromise, or sustained abuse/cost exhaustion.

## 4. Response procedure

1. **Triage:** classify the event, scope, affected users/data/tools, and confidence.
2. **Contain:** disable or narrow affected tools, revoke credentials where warranted, pause the workflow, or isolate affected integration.
3. **Preserve:** retain relevant sanitized evidence and timestamps under approved incident procedures.
4. **Notify:** contact the responsible security/privacy/operations owners and follow contractual/legal notification requirements.
5. **Investigate:** identify prompt, model, adapter, tool, data source, permissions, and deployment versions involved.
6. **Remediate:** fix the application control or workflow, not only the wording of a prompt.
7. **Verify:** add a regression test and validate the fix in a controlled environment.
8. **Recover:** restore service gradually with monitoring and a rollback path.
9. **Learn:** document cause, impact, control gaps, and follow-up owner.

## 5. Incident record

Record incident ID, discovery time, reporter, affected workflow and versions, data/tool scope, impact, containment, root-cause analysis, notifications, remediation, verification evidence, and closure authority. Redact secrets and avoid copying unnecessary personal data.

## 6. Boundary

This document does not replace an organisation's incident-response plan, legal obligations, provider escalation process, or breach-notification policy.
