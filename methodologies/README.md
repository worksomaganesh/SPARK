# SPARK v2.0 — Methodologies

SPARK documents established prompt-design methods as optional tools. They are complementary patterns, not universal standards or SPARK inventions.

## Method selection guide

| Task condition | Useful pattern | Design emphasis |
|---|---|---|
| Requirements are broad or underspecified | CO-STAR or RISEN | Audience, context, objective, constraints, observable outcome |
| Desired behavior is hard to explain abstractly | Few-shot prompting | Representative demonstrations and edge cases |
| Prompt contains instructions plus reference material | Delimited sections | Explicitly separate instruction, context, and untrusted data |
| Work has separable sub-problems | Task decomposition | Define stage inputs, outputs, dependencies, and hand-off checks |
| Output feeds software or a workflow | Structured output | Schema, allowed values, parsing, and external validation |
| Model may call tools | Tool-assisted workflow | Tool contracts, least privilege, approval, and side-effect verification |

No method is automatically superior. Select the smallest set that addresses the task's actual failure modes. Combining patterns adds complexity and should be justified by evaluation.

## Included guides

- [CO-STAR](CO-STAR.md) — context, objective, style, tone, audience, and response.
- [RISEN](RISEN.md) — role, instructions, steps, end goal, and narrow constraints.
- [Few-shot prompting](FEW-SHOT-PROMPTING.md) — demonstrations for behavior and format.
- [Core specification](../specification/v2/CORE-SPECIFICATION.md) — SPARK's canonical lifecycle and design requirements.

## Practical workflow

1. Define the task, intended user, inputs, constraints, and success criteria.
2. Choose a method based on the task and known failure modes.
3. Compose the prompt using the SPARK design architecture.
4. Keep examples representative and separate untrusted data from instructions.
5. Adapt to the target model/provider without changing the intended task.
6. Evaluate on representative, held-out cases; inspect errors and regressions.
7. Record the prompt version, model identifier, adapter version, and evaluation context.

## Attribution and limitations

CO-STAR, RISEN, few-shot prompting, decomposition, and structured-output techniques are established methods that predate this guide. SPARK documents how to use selected methods within its lifecycle; it does not claim to have invented them. Delimiters help communicate structure but do not prevent prompt injection. JSON or schema instructions do not replace application-side parsing and validation.

This guide is informative. Normative requirements, where applicable, are defined by the SPARK v2 Core Specification.
