# SPARK v2.0 — Release Checklist

This checklist is the final publication procedure for the SPARK v2.0 specification repository. It does not itself create a release or imply approval.

## Current release state

- Working branch: `main`
- Repository validation workflow is active and has passing runs. The publisher runs the validator inside the publication job and requires the latest GitHub Actions check run named `Static integrity checks` to be completed successfully on the exact dispatched `main` SHA before any tag or Release operation.
- Branch protection: not enabled; configuration remains pending.
- Branch inventory: only `main` is present; `main` is the default branch.
- Changelog: dated `[2.0.0]` release-candidate entry prepared; README continues to state that the tag and GitHub Release are not yet published.
- Core Specification: **Approved** as normative SPARK v2.0 specification by repository owner on 2026-12-13.
- Live provider evaluation: not run.
- Published benchmark results: none; included datasets are synthetic fixtures.
- Git tag: not created.
- GitHub Release: not published.

## Gate A — Final approval

- [x] Repository owner approved the V2 Core Specification as the normative v2.0 document on 2026-12-13; approval is recorded in the specification.
- [x] Repository owner confirmed the intended scope: prompt-engineering framework/specification, not runtime, hosted service, or security enforcement product.
- [x] Provider capability references were reviewed against current official documentation on 2026-12-13; exact model/API compatibility remains conditional and untested.
- [x] Third-party integration examples are documented as optional/illustrative; no untested package-version compatibility is claimed.
- [x] MIT license and copyright metadata reviewed.
- [x] V1 archive and V1-to-V2 migration guidance reviewed.

## Gate B — Verification

- [x] Re-run repository-wide Markdown relative-link checks through the automated validator.
- [x] Re-parse all JSON, JSONL, and YAML artifacts through the automated validator.
- [x] Credential-free static CI workflow is enabled with actions pinned to immutable commit SHAs; successful runs have been verified. The publisher re-runs the validator and requires a completed-success `Static integrity checks` GitHub check run for the exact release commit.
- [x] Live provider evaluation was not run. This is disclosed in the audit, and the release makes no claim of tested provider/model compatibility. A live smoke test is required before making such a claim, not to publish the documentation specification itself.
- [x] Provider/model/API/tool versions, run dates, case counts, and outcomes are not represented as tested because no live evaluation was run.
- [x] No measured benchmark claims are published; included datasets are synthetic fixtures.
- [x] Synthetic fixtures and illustrative configurations are not described as measured model performance.

## Repository hardening — protect `main`

Branch protection is not currently active. Before publication, configure a repository ruleset manually:

1. Open the repository on GitHub and go to **Settings → Rules → Rulesets → New ruleset → New branch ruleset**.
2. Name it `Protect main`, set enforcement to **Active**, and target the branch `main`.
3. Enable **Require a pull request before merging** if future changes should not be pushed directly to `main`.
4. Enable **Require status checks to pass before merging** and add the check named `Static integrity checks`.
5. Enable **Block force pushes** and **Restrict deletions**. Keep any admin bypass deliberate and limited.
6. Save the ruleset, then verify that the ruleset is active and that the required check is recognized.

GitHub's official guide: [Create a repository ruleset](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/creating-rulesets-for-a-repository). Required status checks are enforced before merging into the targeted branch.

## Gate C — Release metadata

- [x] `CHANGELOG.md` contains a dated `[2.0.0]` release-candidate entry; the README still explicitly distinguishes approval from actual publication.
- [x] `RELEASE-NOTES.md` is prepared with scope, validation evidence, and explicit live-evaluation/benchmark limitations; the publisher adds the exact source commit, tag object, and CI run.
- [x] `specification/v2/CORE-SPECIFICATION.md` is Approved after explicit owner approval.
- [x] README, Roadmap, implementation plan, audit, and checklist consistently state that v2.0 is approved but not yet published.
- [ ] Record the exact final release commit SHA immediately before tagging; the publishing workflow does this from its dispatched main commit.
- [x] A guarded manual publisher workflow is committed at `.github/workflows/publish-v2-release.yml`.
- [x] Default branch is `main`; branch inventory contains only `main`; all changes in this session were committed to that branch.

## Gate D — Publish through GitHub Actions

After configuring the active `main` ruleset, open [Publish SPARK v2.0.0](https://github.com/worksomaganesh/SPARK/actions/workflows/publish-v2-release.yml), select `main`, tick `confirm_publish`, and run the workflow. It runs the repository validator on the exact dispatched `main` commit and requires the latest `Static integrity checks` GitHub check run for that same SHA to be completed successfully. It also confirms the specification approval and release notes and verifies GitHub reports `main` as protected before creating the annotated tag and publishing the matching GitHub Release. The workflow verifies the pushed tag resolves to the same commit and the Release is published, not draft or prerelease.

The connected GitHub file-editing integration cannot start this workflow or mutate branch rulesets directly. A local fallback remains available:

```bash
git checkout main
git pull --ff-only origin main
git status --short
git rev-parse HEAD
git tag -a v2.0.0 -m "SPARK v2.0.0"
git push origin v2.0.0
gh release create v2.0.0 --title "SPARK v2.0.0" --notes-file RELEASE-NOTES.md --verify-tag
```

Do not claim unrun provider tests or benchmark results.

## Gate E — Independent verification

- [ ] `git ls-remote --tags origin v2.0.0` returns the expected tag object/commit.
- [ ] GitHub Releases page shows the `v2.0.0` release with the correct target commit.
- [ ] The release is not marked draft or prerelease unless intentionally approved.
- [ ] README and Changelog link to the published release.
- [ ] The repository still has only the intended `main` branch.
- [ ] Save the final tag SHA, target commit SHA, release URL, and verification date in the audit record.

## Session limitation

The connected GitHub toolset does not expose direct branch-ruleset mutation or workflow dispatch. A guarded GitHub Actions publisher has been committed and can create the annotated tag and Release using its repository-scoped token when the owner configures the required branch ruleset and manually dispatches it. The branch-ruleset settings remain a one-time owner action in GitHub Settings. This is a tooling limitation, not a request for further specification approval.
