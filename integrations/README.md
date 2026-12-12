# SPARK v2.0 — Optional Integrations

SPARK Core defines prompt-engineering practices. Third-party tools can implement parts of the lifecycle but are not mandatory SPARK dependencies.

## Guides
- [DSPy and GEPA](DSPY-GEPA.md) — programmatic prompt optimization.
- [Promptfoo](PROMPTFOO.md) — evaluation, assertions, cross-provider comparison, and red-team testing.
- [GitHub Actions example](github-actions.example.yml) — optional CI pattern; not enabled by placing the example under this directory.

## Integration requirements
Evaluate task fit, provider/model support, reproducibility, data transmitted and retained, licensing, security posture, cost, latency, maintainability, exportability, and exit strategy. Pin tested versions where practical. Keep secrets in approved secret stores and sanitize artifacts.

A tool documented here remains independently maintained. Verify its current API, feature support, license, and security terms before adoption.
