# Spec: a GitHub Action that verifies `.pcc` programs

Status: implemented in 0.2.0.

## Purpose

A repository that writes `.pcc` programs should be able to verify them in its own
CI without writing the install step and the loop itself, and a claim that does
not go through should fail that repository's build loudly.

## Non-goals

- No hosted verification service, no upload of source or certificates anywhere.
- No matrix over Python versions inside the action; the caller picks one.
- No container image, and no support for running the toy VM in CI beyond what
  `extra-args` can express.
- No marketplace listing from automation. See "Marketplace" below.

## Interface

Inputs:

| input | required | default | meaning |
| --- | --- | --- | --- |
| `paths` | no | `examples/*.pcc` | space separated list of files or globs to verify |
| `version` | no | the released version | `pcc-lab` version installed from PyPI |
| `python-version` | no | `3.12` | interpreter for the action |
| `extra-args` | no | empty | extra arguments passed to `pcc verify` |

Outputs:

| output | meaning |
| --- | --- |
| `claims` | total claims verified across every file |

## Behaviour

1. Set up Python with `actions/setup-python`.
2. `pip install pcc-lab==<version>`.
3. For each path: run `pcc verify <path> -o <temp file>`, count the claims from
   the summary line, and on a non-zero exit write an `::error` annotation naming
   the file and remember the failure.
4. Write the total to the `claims` output.
5. Exit non-zero if any file failed.

A path that matches nothing is a failure, not a pass: a CI step that silently
verifies zero files is worse than no CI step.

## Marketplace

Listing on the GitHub Marketplace is free and needs no review, but the
"Publish this Action to the GitHub Marketplace" switch exists only in the web
release form, and the account owner has to accept the Marketplace Developer
Agreement once. The API cannot set it. So 0.2.0 ships a usable action, referenced
as `uses: simomistralii/pcc-lab@v0.2.0`, and the listing itself is one manual
step for the account owner.

## Test plan

- `tests/test_action.py` checks the manifest's required keys, that its default
  version matches `pyproject.toml`, and that the action's shell logic treats a
  failing program as a failure.
- `.github/workflows/action-selftest.yml` runs the action for real, twice: once
  on an example that verifies and once on `examples/invalid/out_of_bounds.pcc`,
  where the job must fail. The second job is the one that proves the action
  cannot pass a broken program.
