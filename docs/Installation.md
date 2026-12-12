# Using and Setting Up SPARK v2.0

SPARK is an open-source, documentation-based prompt engineering framework. It is distributed as specifications, guides, templates, examples, and optional integration configurations. It is **not** a software package, model, hosted service, or runtime that must be installed.

> **Development status:** The repository's `main` branch contains the staged v2 documentation. It is not a published stable `v2.0.0` release until the final Git tag and GitHub release are created.

## 1. Requirements

- A modern operating system and text editor.
- A Git client for cloning and updating the repository, or a browser to download a ZIP.
- Access to an AI model/provider for testing prompts. SPARK documentation itself can be read offline.

No Python, Node.js, package manager, server, or SPARK-specific compiler is required to read and use the Markdown framework. Optional integration examples may have their own tool/runtime requirements.

## 2. Get SPARK

### Option A — Clone with Git

```bash
git clone https://github.com/worksomaganesh/SPARK.git
cd SPARK
```

To update an existing clone:

```bash
git pull
```

### Option B — Download ZIP

Download the [SPARK main branch ZIP](https://github.com/worksomaganesh/SPARK/archive/refs/heads/main.zip), extract it, and open the extracted folder in your editor.

### Option C — GitHub Desktop

1. Open GitHub Desktop.
2. Choose **File → Clone Repository**.
3. Select the URL option.
4. Enter `https://github.com/worksomaganesh/SPARK.git`.
5. Choose a local destination and clone.

## 3. First reading path

1. [Root README](../README.md) — overview and navigation.
2. [Quick Start](Quickstart-v2.md) — first prompt workflow.
3. [Core Specification](../specification/v2/CORE-SPECIFICATION.md) — framework scope and requirements.
4. [Architecture](../specification/v2/ARCHITECTURE.md) — conceptual architecture.
5. [Methodologies](../methodologies/README.md) — optional design approaches.
6. [Templates](../templates/README.md) — practical starting points.

## 4. Use a template

Open the [templates directory](../templates/README.md) and choose a task template. Replace placeholders, remove irrelevant sections, and ensure that the objective, constraints, input trust level, output contract, and failure behavior are clear.

For an end-to-end worked task, see [examples/v2](../examples/v2/README.md).

## 5. Use SPARK with an AI provider

SPARK does not require a specific provider. Draft provider-independent task intent first, then follow the relevant [adapter guide](../adapters/README.md).

Before using a provider-specific capability:
- identify the exact API surface and model ID;
- check the provider's current official documentation;
- record any transformation or unsupported feature;
- run task and contract tests on the target configuration.

SPARK does not guarantee identical behavior across models or providers.

## 6. Optional tooling

DSPy, GEPA, Promptfoo, and GitHub Actions are documented as optional integrations. They are not required to use SPARK Core.

- [Optimization guides](../optimization/README.md)
- [Evaluation guides](../evaluation/README.md)
- [Integrations](../integrations/README.md)

Review tool versions, licenses, credentials, data handling, and costs before running the examples. Replace placeholders such as model IDs and pinned package versions.

## 7. Security and data handling

Do not paste secrets or confidential information into public examples or test fixtures. Read [SPARK Security](../security/README.md) before using prompts with private data or consequential tools.

A prompt is not an access-control mechanism. The application must enforce identity, permissions, output validation, and tool authorization.

## 8. Troubleshooting

- **A link is missing:** check the [Documentation Index](README.md) and report the broken path.
- **A provider feature is unavailable:** consult the model-specific documentation and mark the capability unsupported or unknown instead of silently weakening the requirement.
- **Output is invalid:** validate it in the consuming application; prompt instructions alone cannot guarantee schema compliance.
- **A model behaves differently after an update:** record the model/API change and rerun relevant evaluations and regression tests.

## Historical V1 guide

The original V1 setup guide is preserved at [docs/legacy/INSTALLATION-V1.md](legacy/INSTALLATION-V1.md).
