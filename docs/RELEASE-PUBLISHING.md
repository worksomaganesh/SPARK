# Publishing SPARK v2.0.0

The Core Specification is owner-approved. This procedure creates the immutable annotated tag and publishes the matching GitHub Release only after explicit confirmation and automated preflight checks.

## 1. Protect the only working branch

Open [Repository Rulesets](https://github.com/worksomaganesh/SPARK/settings/rules) and create an active branch ruleset:

- Target branch: 'main'.
- Require status check: 'Static integrity checks'.
- Block force pushes.
- Restrict branch deletion.

A pull-request requirement is optional. Enable it only if the project is ready to use temporary PR branches; keeping a single 'main' branch does not require that rule.

The publishing workflow verifies that GitHub reports the main branch as protected. Its workflow token does not have the administration permission needed to inspect every ruleset rule, so verify manually that the active ruleset contains all three controls above before running the publisher. The workflow stops if GitHub reports main as unprotected.

## 2. Allow the publisher token to create the tag and Release

The workflow requests `checks: read` to inspect the exact-commit CI result and `contents: write` to create the annotated tag and GitHub Release. In repository Settings → Actions → General, confirm the workflow permission policy permits these operations. Do not create or store a personal access token for this workflow; it uses the repository-scoped `GITHUB_TOKEN`.

## 3. Run the publisher workflow

1. Open [GitHub Actions](https://github.com/worksomaganesh/SPARK/actions/workflows/publish-v2-release.yml).
2. Select **Run workflow**.
3. Select 'main' as the branch.
4. Tick 'confirm_publish' to explicitly approve the publication.
5. Run the workflow and inspect every step.

The workflow checks out the exact dispatched `main` commit, runs the repository validator, and requires the latest GitHub Actions check run named `Static integrity checks` for that exact SHA to be completed successfully. Only if these checks, Core Specification approval, release notes, and protected-main checks all pass does it create/push the annotated `v2.0.0` tag and publish the GitHub Release. It verifies the tag resolves to the same commit and that the Release is published (not draft or prerelease).

It is safe to re-run after a partial failure only when an existing remote tag points to the exact same commit and no Release exists. A tag pointing elsewhere or an existing Release causes the workflow to stop rather than overwrite it.

## Evidence boundaries

The release notes explicitly state that live provider/model evaluation was not run and that included benchmark datasets are synthetic. Do not add provider compatibility claims, performance scores, or security assurances without separate reproducible evidence.

## Manual fallback

If the workflow is unavailable, use the commands in [Release Checklist](RELEASE-CHECKLIST.md) from a trusted local clone with Git and GitHub CLI authenticated to 'worksomaganesh/SPARK'. Before using this fallback, independently verify that `main` is protected and the `Static integrity checks` GitHub check run for the exact target SHA completed successfully. Verify the remote annotated tag and published Release independently.
