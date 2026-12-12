# SPARK Specification Change Control

## 1. Change proposal

A material change proposal should state:
- problem and motivation;
- affected sections, pillars, adapters, templates, or examples;
- whether it changes normative requirements;
- compatibility impact and migration path;
- evidence, sources, and validation plan;
- security, privacy, licensing, and maintenance implications.

## 2. Change classes

| Class | Examples | Expected review |
|---|---|---|
| Editorial | Grammar, links, formatting, non-semantic clarification | Maintainer review |
| Informative | New examples, optional guidance, tool notes | Technical and source review |
| Normative | New MUST/SHOULD requirements or conformance criteria | Specification and maintainer review |
| Compatibility | Changed schema, adapter contract, or consumer assumptions | Compatibility tests and migration notes |
| Security/privacy | Trust boundary, data handling, tool/action safety | Security/privacy review proportionate to risk |
| Breaking | Removal or incompatible change to normative behavior | Explicit impact analysis and major-version consideration |

A change's label does not override the review required by its actual risk.

## 3. Specification versioning

Use Semantic Versioning for released SPARK specifications:
- **MAJOR:** incompatible normative changes or removal of established requirements.
- **MINOR:** backward-compatible additions.
- **PATCH:** backward-compatible corrections and clarifications.

A draft branch or in-progress documentation set must not be described as a stable release.

## 4. Review and merge process

1. Open a proposal or pull request with rationale and change class.
2. Check scope, terminology, links, attribution, licensing, and source freshness.
3. Review diffs for unintended changes.
4. Run relevant documentation, schema, example, and evaluation checks.
5. Complete required security/privacy/compatibility review.
6. Record unresolved issues and accepted limitations.
7. Obtain maintainer approval.
8. Merge and update changelog/version metadata as appropriate.

For material normative or security changes, independent review is preferred. When unavailable, document the limitation and do not imply independent assurance.

## 5. Deprecation

A deprecation notice should identify affected versions, reason, replacement, migration steps, support status, and removal target if known. Avoid silent removal of published requirements or links.

## 6. Release integrity

A release requires a reviewed change set, consistent version metadata, passing required checks, changelog, migration notes for breaking changes, and an immutable Git tag. A GitHub release announcement must match the tagged source. Do not call a draft or an untagged commit a release.

## 7. Evidence and records

Keep review decisions, test results, external references, and release artifacts traceable. Mark external documentation claims with the date checked when they are likely to change.
