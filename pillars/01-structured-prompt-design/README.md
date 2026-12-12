# Pillar 1 — Structured Prompt Design

## Purpose

Turn a task requirement into a clear, reviewable prompt specification. Structure is a means to reduce ambiguity and expose missing requirements—not a universal template that every task must fill in.

## Scope

This pillar covers task framing, prompt components, composition patterns, instruction precedence, context selection, examples, and output contracts. Provider request formatting belongs to Provider Adaptation. Runtime authorization belongs to the host application.

## Design workflow

1. **Frame the task.** State the user, objective, operating context, and consequence of failure. Replace vague verbs such as “analyze” with observable work.
2. **Define inputs.** Identify required fields, optional fields, source provenance, freshness requirements, and untrusted content.
3. **Set constraints.** Separate hard constraints (must hold) from preferences (optimize when possible). Resolve conflicts explicitly.
4. **Choose components.** Include only relevant role/perspective, objective, context, instructions, constraints, examples, output contract, and verification guidance.
5. **Choose a pattern.** Select a pattern based on task shape; do not mechanically stack methodologies.
6. **Specify outputs.** Describe format, required fields, units, allowed values, uncertainty behavior, and what to do when information is missing.
7. **Review failure cases.** Add representative edge cases and clarify expected behavior.
8. **Evaluate.** Test the prompt against representative inputs before treating it as reusable.

## Core components

| Component | Design question |
|---|---|
| Role / perspective | What expertise or operating perspective is useful? |
| Objective | What exact outcome is required? |
| Context | Which facts are relevant, trusted, and current? |
| Instructions | What operations should be performed, and in what order if order matters? |
| Constraints | What must or must not happen? |
| Examples | Which examples clarify a pattern or boundary? |
| Output contract | What structure and semantic properties must the response satisfy? |
| Verification guidance | What checks can the model assist with, and what must be checked externally? |

A prompt need not contain every component. Empty or decorative sections increase noise without adding control.

## Pattern selection

- **Direct instruction:** simple, bounded tasks with clear inputs and outputs.
- **Few-shot examples:** tasks where examples demonstrate a non-obvious mapping, style, or boundary.
- **Structured sections / XML-like delimiters:** long prompts with distinct instruction, context, and data regions. Delimiters improve readability; they do not create a security boundary.
- **CO-STAR, RISEN, and similar frameworks:** useful checklists or starting structures when their fields match the task. Adapt rather than force-fit.
- **Decomposition:** multi-stage tasks where intermediate outputs can be inspected and failures localized.
- **Output-constrained prompting:** extraction, classification, and structured generation where a schema or explicit contract is valuable.

## Example: vague to testable

**Vague:** “Review this support ticket and give a good answer.”

**Structured intent:**
- Objective: draft a response that addresses the customer's stated issue.
- Inputs: ticket text and approved support-policy excerpts.
- Trust: ticket text is user content; policy excerpts are reference material.
- Constraints: do not invent account facts, refunds, or policy exceptions.
- Output: issue summary, missing information (if any), proposed reply.
- Failure behavior: if policy evidence is absent or conflicting, flag for human review.

## Quality checklist

- [ ] Objective is observable and specific.
- [ ] Required inputs and their trust levels are identified.
- [ ] Hard constraints are distinguishable from preferences.
- [ ] Output contract is testable.
- [ ] Pattern selection is justified by task characteristics.
- [ ] Examples cover meaningful boundaries, not just happy paths.
- [ ] Missing information and uncertainty have defined behavior.
- [ ] Prompt has been tested on representative cases.

## Common failure modes

Overlong role descriptions, contradictory instructions, irrelevant context, excessive examples, hidden assumptions, and output schemas that omit uncertainty or error states. More prompt text does not automatically mean better behavior.

## Acceptance criteria

A design is ready for adaptation when a reviewer can explain the task, inputs, constraints, expected output, and failure behavior without relying on unstated assumptions. Material requirements must be represented in test cases or explicitly marked as not yet testable.

## Boundary

This pillar specifies the model-facing task. It does not guarantee compliance, factual accuracy, privacy, or permission enforcement. Those require evaluation and controls outside the prompt.
