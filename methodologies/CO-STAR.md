# CO-STAR — Prompt Design Guide

CO-STAR is commonly expanded as Context, Objective, Style, Tone, Audience, and Response. It is a useful checklist for communication and generation tasks where these dimensions materially shape the answer.

- **Context:** relevant background, source material, and operating situation.
- **Objective:** concrete task and desired outcome.
- **Style:** form or genre, such as a technical brief or tutorial.
- **Tone:** manner of communication, such as neutral or formal.
- **Audience:** intended reader and assumed knowledge.
- **Response:** expected structure, length, format, and required elements.

## Example
Task: explain a software outage to a non-technical customer.
- Context: use only verified incident facts supplied.
- Objective: explain impact and current status.
- Style: short customer-facing incident update.
- Tone: clear, accountable, calm.
- Audience: customers without infrastructure knowledge.
- Response: what happened, impact, current status, next update. Do not invent a root cause or restoration time.

## When to use
Use CO-STAR when audience and communication style are important. For extraction or classification, a compact task and output contract may be better.

## Limitations
CO-STAR does not define evaluation, security boundaries, provider compatibility, or factual grounding. Add trust boundaries, constraints, failure behavior, and tests where required.
