# SPARK v2.0 — Methodologies

SPARK documents established prompt-design methods as optional tools. They are complementary patterns, not universal standards or SPARK inventions.

| Approach | Useful when | Watch for |
|---|---|---|
| CO-STAR | Context, objective, style, tone, audience, and response shape matter | Avoid irrelevant fields |
| RISEN | Role, instructions, steps, end goal, and constraints clarify a task | Keep outcomes testable |
| Few-shot | Examples clarify mappings, formats, or edge cases | Poor examples teach poor behavior |
| Delimited sections | Long prompts need clear instruction/context/data separation | Delimiters are not security controls |
| Decomposition | Complex tasks can be split into inspectable stages | Intermediate errors can propagate |
| Structured output | A downstream consumer needs a defined format | Validate outside the model |

## SPARK usage
Start from canonical task intent. Choose patterns only when they address a real need. Preserve meaning during provider adaptation and evaluate the composed prompt on representative cases.

## Attribution
CO-STAR, RISEN, few-shot prompting, and the other methods described here exist independently of SPARK. SPARK documents how to apply them within its lifecycle; it does not claim authorship. This guide is informative unless the Core Specification explicitly makes a requirement normative.
