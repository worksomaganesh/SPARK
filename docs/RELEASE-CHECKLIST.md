# SPARK v2.0 — Release Checklist

This checklist is the final publication procedure for the SPARK v2.0 specification repository. It does not itself create a release or imply approval.

## Current release state

- Working branch: `main`
- Latest verified CI run: passed on `34aa27f818af53487f7db1a8581bb1140484d06f`.
- Branch protection: not enabled at the last branch inventory check.
- Extra branch cleanup: verified; only `main` is present at the latest branch inventory check.
- Changelog: `[Unreleased]`
- Core Specification: draft; final owner/editor approval is required.
- Live provider evaluation: not run.
- Published benchmark results: none; included datasets are synthetic fixtures.
- Git tag: not created.
- GitHub Release: not published.

## Gate A — Final approval

- [ ] Repository owner approves the V2 Core Specification as the normative v2.0 document.
- [ ] Repository owner confirms the intended scope: prompt-engineering framework/specification, not runtime, hosted service, or security enforcement product.
- [ ] Review all provider capability statements against official documentation on the release date.
- [ ] Review all third-party integration examples against the exact pinned versions selected for the release.
- [ ] Confirm the MIT license and copyright metadata are correct.
- [ ] Confirm the final V1 archive and migration guidance are complete.

## Gate B — Verification

- [x] Re-run repository-wide Markdown relative-link checks through the automated validator.
- [x] Re-parse all JSON, JSONL, and YAML artifacts through the automated validator.
- [x] Credential-free static CI workflow is enabled with actions pinned to immutable commit SHAs; first successful run: [run 48938966398](https://github.com/worksomaganesh/SPARK/actions/runs/48938966398). Configure branch protection to require its check if repository policy permits.
- [ ] Configure a real supported provider/model outside the repository and run the Promptfoo smoke suite.
- [ ] Record provider, model ID, API version, Promptfoo version, run date, test case count, and outcomes.
- [ ] If publishing benchmark claims, run the documented protocol on a versioned dataset and publish raw results and limitations.
- [ ] Do not interpret illustrative examples or synthetic fixtures as measured model performance.

## Gate C — Release metadata

- [ ] Change `CHANGELOG.md` from `[Unreleased]` to a dated `[2.0.0]` section only after Gate A and required Gate B checks pass.
- [ ] Change `specification/v2/CORE-SPECIFICATION.md` from Draft only after explicit owner/editor approval.
- [ ] Update README, Roadmap, and migration docs so every release-status statement agrees.
- [ ] Record the exact release commit SHA.
- [ ] Confirm the default branch is `main` and the working tree contains no unreviewed changes.

## Gate D — Publish from a trusted local Git checkout

Run these commands only after the preceding gates are approved and complete:

```bash
git checkout main
git pull --ff-only origin main
git status --short
git rev-parse HEAD
git tag -a v2.0.0 -m "SPARK v2.0.0"
git push origin v2.0.0
gh release create v2.0.0 --title "SPARK v2.0.0" --notes-file RELEASE-NOTES.md
```

Copy the root `RELEASE-NOTES-TEMPLATE.md` to `RELEASE-NOTES.md` only after Gates A–C are complete. Replace every placeholder using approved evidence; include the exact target commit, compatibility scope, known limitations, and links to the Core Specification and migration guide. Do not claim unrun tests or benchmarks.

## Gate E — Independent verification

- [ ] `git ls-remote --tags origin v2.0.0` returns the expected tag object/commit.
- [ ] GitHub Releases page shows the `v2.0.0` release with the correct target commit.
- [ ] The release is not marked draft or prerelease unless intentionally approved.
- [ ] README and Changelog link to the published release.
- [ ] The repository still has only the intended `main` branch.
- [ ] Save the final tag SHA, target commit SHA, release URL, and verification date in the audit record.

## Session limitation

The GitHub connection available during this work did not expose tag-creation or GitHub-release-publication actions. Therefore this session can prepare and verify repository content, but cannot honestly report that `v2.0.0` was tagged or published. Use a trusted local Git checkout or an authorized GitHub release workflow to perform Gate D, then verify Gate E.
