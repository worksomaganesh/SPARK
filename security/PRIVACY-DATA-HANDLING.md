# Privacy and Data Handling for Prompt Systems

## 1. Purpose

Prompt systems may transmit user input, retrieved documents, examples, model outputs, tool results, and telemetry to providers or third-party services. Document the data flow before deployment and apply the organisation's privacy, contractual, and legal obligations.

This guide is an engineering checklist, not legal advice or a statement about any provider's current data practices.

## 2. Data inventory

For each workflow, document:
- data categories and sensitivity;
- source, purpose, and lawful/authorised basis as determined by the responsible organisation;
- recipients, provider/API, region, and subprocessors where applicable;
- whether content is retained, used for service improvement/training, or reviewed by humans under current terms;
- retention and deletion requirements;
- access roles and transfer boundaries;
- logs, traces, evaluation datasets, and backups.

Verify the current contract, product settings, and provider documentation for the exact service and account type. Do not generalize consumer-product policies to API or enterprise services.

## 3. Data minimization

- Send only the fields and context required for the task.
- Redact or tokenize identifiers where full values are unnecessary.
- Avoid placing credentials, API keys, secrets, or authentication tokens in prompts.
- Avoid copying entire records when a relevant excerpt is sufficient.
- Keep tenant data isolated and authorize retrieval before content enters model context.
- Do not use production data in public examples or open evaluation datasets without appropriate authorization and safeguards.

## 4. Retention and access

Define retention periods for prompts, outputs, tool traces, and evaluation data. Restrict access by role and purpose. Protect storage and transfers. Implement deletion and correction workflows where applicable. Ensure logs do not inadvertently become a secondary repository of sensitive content.

## 5. Provider-specific data-handling example (date-scoped)

As reviewed on **2026-12-13**, Google's Gemini Interactions API documentation states that interactions are stored by default to support server-side state and observability. The documentation describes `store=false` as an opt-out, but says this is incompatible with `previous_interaction_id` conversation continuity and background execution. It also describes tier-dependent retention periods and project retention controls. Treat these details as a dated example, not a universal Google policy: verify the exact API surface, account tier, project configuration, data-retention terms, and regional requirements before sending sensitive information. See the [Interactions API overview](https://ai.google.dev/gemini-api/docs/interactions-overview).

## 6. Evaluation-data governance

Use consented, licensed, synthetic, or otherwise authorised cases. Record provenance and permitted use. Remove unnecessary personal data. Restrict access to sensitive datasets. Avoid leakage between optimization and held-out test sets. Define who may export, publish, or reuse evaluation artifacts.

## 7. Prompt and telemetry design

Do not insert sensitive fields into system prompts merely for convenience. Avoid storing user-specific secrets in reusable prompt templates or persistent memory. Log event metadata where possible rather than full content; if content capture is necessary for debugging, apply explicit access, purpose, retention, and redaction controls.

## 8. Review checklist

- [ ] Data flow and recipient inventory completed.
- [ ] Data minimization and redaction requirements documented.
- [ ] Provider terms and settings checked for the exact product/API/account.
- [ ] Retention, deletion, region, and access requirements reviewed.
- [ ] Evaluation datasets have provenance and permitted-use records.
- [ ] Logs and traces avoid unnecessary sensitive content.
- [ ] Incident and data-subject request processes are defined where applicable.
