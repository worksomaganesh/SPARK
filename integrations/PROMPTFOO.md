# Integration Guide — Promptfoo

Promptfoo is an optional third-party tool for evaluating prompts and model configurations with test cases/assertions and for running red-team workflows.

## Install and initialize
Follow the current official installation instructions. A typical local project may initialize with:

```bash
npx promptfoo@latest init
```

Use a pinned, reviewed package version in CI rather than relying on an unreviewed latest version.

## SPARK mapping
- Canonical task and variants → Promptfoo prompt definitions.
- Provider adapter targets → Promptfoo providers/targets.
- Evaluation fixtures → Promptfoo test cases.
- Contract checks → deterministic assertions.
- Nuanced quality → calibrated rubric-based graders and human review.
- Security test cases → red-team plugins/strategies relevant to the application.
- Evaluation evidence → exported reports with run metadata.

## Included fixture
See [promptfooconfig.yaml](promptfoo/promptfooconfig.yaml), [prompt.md](promptfoo/prompt.md), and [tests.yaml](promptfoo/tests.yaml). Replace the sample provider model ID before running. Keep API keys in environment variables or secret managers.

Example commands:

```bash
npx promptfoo eval -c integrations/promptfoo/promptfooconfig.yaml
npx promptfoo redteam init
npx promptfoo redteam run
npx promptfoo redteam report
```

Red-team generation may use separate attacker-model configuration from the target; check current docs and understand what data leaves the local environment. Use a controlled environment for adversarial tests.

## CI guidance
Run evaluation on relevant pull requests and scheduled risk-based red-team scans. Set explicit thresholds and fail only on reviewed conditions. Avoid noisy assertions that turn ordinary model variance into false release failures.

## Official documentation
- [Configuration guide](https://www.promptfoo.dev/docs/configuration/guide/)
- [Test cases](https://www.promptfoo.dev/docs/configuration/test-cases/)
- [Red-team configuration](https://www.promptfoo.dev/docs/red-team/configuration/)
- [CI/CD integration](https://www.promptfoo.dev/docs/integrations/ci-cd/)
