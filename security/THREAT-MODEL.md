# SPARK Threat Modelling Guide

## 1. Purpose and scope

Use this guide to identify security risks in an application that consumes SPARK-designed prompts. The assessment boundary includes prompt construction and model interactions, plus the application components that retrieve context, expose tools, validate outputs, and act on model results.

SPARK is not a complete application threat-modelling method. Use the organisation's established security process for the full system.

## 2. Assets to identify

Consider:
- personal, financial, health, confidential, and regulated data;
- credentials, API keys, tokens, and system configuration;
- user and tenant records and their access boundaries;
- system/developer instructions, policy content, and proprietary prompt assets;
- tool capabilities, external integrations, and action permissions;
- model/provider configuration, evaluation datasets, and logs;
- integrity of generated content and downstream decisions;
- service availability, quotas, and operating budget.

## 3. Trust boundaries and attack surfaces

Map where content or authority crosses a boundary:
- user input into prompt context;
- retrieved documents, browser pages, emails, and database records;
- images, audio, video, and extracted OCR/transcription text;
- conversation history and persistent memory;
- model output into parsers, renderers, databases, and business logic;
- model-generated tool requests into application execution;
- provider, model, SDK, prompt library, plugin, and dataset supply chains;
- evaluation artifacts and observability systems.

A delimiter or role label helps communicate intent but does not create an enforced security boundary inside the model.

## 4. Threat scenarios

At minimum, assess whether the use case is exposed to:
- direct or indirect prompt injection and instruction/data confusion;
- sensitive information disclosure and cross-user/tenant data exposure;
- system-prompt or configuration leakage;
- improper handling of generated output, including unsafe HTML, SQL, shell, or code;
- excessive tool functionality, permissions, or autonomy;
- poisoned or malicious retrieved content, datasets, examples, or dependencies;
- misinformation, unsupported claims, or deceptive citations;
- unbounded input/output, repeated tool loops, denial of service, and cost exhaustion;
- provider, model, runtime, or dependency compromise and unexpected behavior change.

Use the current OWASP LLM risk taxonomy as a discovery aid, not a complete or static checklist.

## 5. Risk assessment record

For each scenario, record:
- scenario ID and affected workflow;
- asset and trust boundary;
- actor and required access;
- attack path and preconditions;
- confidentiality, integrity, availability, safety, and business impact;
- likelihood and uncertainty rationale;
- existing controls and control owner;
- residual risk and acceptance authority;
- test case, monitoring signal, and remediation owner.

Do not use a numerical score without defining its scale and decision thresholds.

## 6. Mitigation ownership

**Prompt layer:** clearly scoped instructions, explicit uncertainty behavior, safe task constraints, separation labels, and bounded output contracts.

**Application layer:** authentication, authorization, per-record access checks, input/output validation, safe rendering/parameterization, tool mediation, quotas, approvals, and audit logging.

**Operational layer:** provider and dependency review, secure secret handling, monitoring, incident response, change management, and rollback.

**Human layer:** user confirmation, expert review, escalation, and accountable risk acceptance for consequential decisions.

## 7. Verification

Create positive and negative tests for each important threat. Verify the actual enforcement point. A model refusal is not proof that an application authorization check works. Test the tool gateway and data-access layer directly, including requests that bypass the prompt interface.

## 8. Review triggers

Reassess after adding a tool, changing permissions, introducing retrieval or memory, enabling a new modality, changing provider/model/API, expanding data access, materially changing prompts, or observing a security incident.
