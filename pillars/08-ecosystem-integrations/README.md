# Pillar 8 — Ecosystem & Integrations

## Purpose
Connect SPARK practices to providers, optimization systems, evaluation tools, repositories, and delivery workflows without coupling the core specification to one vendor or product.

## Scope
This pillar defines integration principles, categories, documentation requirements, and selection criteria. Integrations are optional implementation choices; no external tool is required for SPARK Core alignment.

## Integration categories
| Category | Purpose | Responsibility |
|---|---|---|
| Model providers / SDKs | Submit model requests | Provider adapter and request compatibility |
| Prompt optimization | Generate or select candidates | Objectives, constraints, experiment tracking |
| Evaluation platforms | Run datasets and comparisons | Test orchestration and result export |
| Version control | Review prompt changes | Diffs, history, approvals, tags |
| CI/CD | Gate releases | Repeatable tests and release policy |
| Observability | Track production behavior | Privacy-aware telemetry and failure analysis |
| Dataset management | Maintain evaluation cases | Provenance, access, versioning |
| Human review | Assess nuanced outputs | Rubrics, calibration, escalation |

DSPy, GEPA, and Promptfoo are examples of third-party projects that may support parts of these workflows. They are not SPARK inventions or mandatory dependencies. Verify current features, licensing, compatibility, security posture, and data-handling terms from official documentation before adoption.

## Selection criteria
Assess task fit, supported providers/models, reproducibility, exportability, extensibility, license and commercial-use terms, privacy, retention, data residency, cost, latency, rate limits, maintenance, and exit strategy. Popularity alone is not sufficient reason to adopt a tool.

## Integration guide requirements
An integration guide should document tool name/version/project URL and documentation check date; purpose and SPARK lifecycle stage; prerequisites; data transmitted and retained; configuration and artifact mapping; example workflow and captured outputs; limitations and failure modes; replacement path; and license/security review notes.

Never include API keys or private customer prompts in public examples. Use secure secret handling and sanitized fixtures.

## Reference CI workflow
```text
Pull request
    |
Static prompt checks
    |
Adapter contract tests
    |
Representative evaluation suite
    |
Regression and policy gates
    |
Risk-appropriate human approval
    |
Versioned prompt release
```

This is illustrative, not tied to a particular CI product.

## Interoperability and maintenance
Prefer documented, exportable artifacts and explicit interfaces. Keep canonical prompt definitions independent of proprietary optimizer formats where possible. Document lossy conversions. Assign owners, pin versions where feasible, monitor upstream changes, test upgrades, and reassess privacy or licensing changes.

## Acceptance criteria
An integration is ready to recommend when its use case is clear, current documentation has been checked, data handling and licensing are reviewed, setup and limitations are documented, and outputs can be traced to prompt and evaluation versions.

## Boundary
Documenting a tool does not make it part of SPARK Core. Tool availability and features can change independently of this specification.
