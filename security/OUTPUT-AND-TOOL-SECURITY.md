# Output Handling and Tool Security

## 1. Treat model output as untrusted

Model output is data, not executable authority. Validate it at every boundary before a downstream consumer acts on it.

Examples:
- HTML or Markdown rendered in a browser must be safely encoded/sanitized for its sink.
- SQL must use parameterized queries and trusted query construction; never concatenate model text into commands.
- Shell or code execution must not accept arbitrary model-generated strings as privileged commands.
- URLs must be validated against destination and network-access policy to avoid unsafe fetches and SSRF.
- JSON must be parsed and checked against schema, semantic constraints, and business rules.
- Identifiers and references must be resolved under the current user's authorization.

Schema validity does not establish that a value is truthful, authorized, safe, or semantically correct.

## 2. Tool request lifecycle

1. The model proposes a tool and arguments.
2. The application checks that the tool exists and is enabled for this workflow.
3. The application authenticates the initiating user and authorizes the exact action and target resource.
4. The application validates arguments, scope, ownership, ranges, and policy.
5. The application obtains approval when the action is consequential.
6. The application executes with least privilege and bounded resources.
7. The application records the result and returns only necessary information to the model.
8. The application verifies material side effects and reports confirmed status.

A model's request, explanation, or claim of user approval is not proof of authorization.

## 3. Least privilege and action design

- Expose narrow, task-specific tools rather than broad administrative capabilities.
- Separate read-only tools from write/delete/send tools.
- Apply per-user, per-tenant, per-resource, and per-action checks.
- Use short-lived credentials and minimum scopes.
- Require idempotency or duplicate-action protection for retries.
- Apply rate, time, call-count, and financial limits.
- Use allowlists for destinations and operation types where practical.
- Keep secrets out of tool descriptions, prompts, traces, and model-visible outputs.

## 4. Human approval

Require an explicit approval step for actions that are external, irreversible, destructive, financial, legally significant, or likely to affect another person. Present the exact action, target, and material data before approval. Approval should be tied to the authenticated user and expire when the action changes materially.

Human approval is not a substitute for authorization or argument validation.

## 5. Logging and verification

Record tool identity, authenticated principal, authorization decision, requested operation, sanitized arguments, approval reference, execution status, and side-effect verification. Avoid logging full sensitive payloads unless necessary and authorized.

## 6. Tests

Test unknown tools, malformed arguments, scope escalation, cross-tenant identifiers, repeated requests, replay, timeout, partial completion, stale approvals, unsafe URLs, malicious output, and denied actions. Confirm that the application refuses actions even when the model strongly insists they are permitted.
