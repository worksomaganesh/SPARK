# Promptfoo Integration Guide

**Official documentation links checked:** 2026-12-13. Promptfoo configuration and assertion APIs evolve; validate examples against the pinned CLI release before use.

Promptfoo is an optional third-party open-source evaluation and red-teaming tool. SPARK describes how it can support the evaluation lifecycle; it is not a SPARK component or mandatory dependency.

## Suitable uses
- Run the same prompt/test cases against configured providers.
- Apply assertions for exact matches, contains checks, JSON/schema conditions, and custom grading logic.
- Compare outputs and inspect failures.
- Run adversarial red-team scans for relevant application risks.
- Integrate evaluation and security checks into CI/CD.

## Suggested workflow
1. Keep canonical task tests and expected outcomes in version control.
2. Configure Promptfoo targets without committing API keys.
3. Use deterministic assertions for contract checks where possible.
4. Add calibrated rubric graders only for qualities not checked deterministically.
5. Run red-team tests as a risk-appropriate CI stage.
6. Export reports and retain version/configuration metadata.
7. Fail pipelines only on explicit, reviewed thresholds; avoid brittle gates based on noisy scores.

## Security
Store credentials in secret managers or CI secrets. Do not publish artifacts containing confidential prompts, PII, secrets, or customer data. Review sharing/telemetry settings against organizational policy. Pin or control CLI versions in repeatable workflows. Red-team results require triage and do not guarantee system security.

## Official documentation
- Getting started: https://www.promptfoo.dev/docs/getting-started/
- Assertions: https://www.promptfoo.dev/docs/configuration/expected-outputs/
- CI/CD: https://www.promptfoo.dev/docs/integrations/ci-cd/
- Red-team: https://www.promptfoo.dev/docs/red-team/quickstart/


## SPARK worked fixture

For a sample classification configuration, prompt, and synthetic test cases, see the [integration example](../integrations/PROMPTFOO.md) and [`integrations/promptfoo/`](../integrations/promptfoo/promptfooconfig.yaml).
