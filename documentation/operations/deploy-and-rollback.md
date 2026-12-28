---
title: Deploy and rollback
owner: Jesús Omar López González
sources:
  - .github/workflows/release.yml
  - packages/font/package.json
verified: 54abec5
status: current
---

# Deploy and rollback

## Deploy

Follow [Publish a version](../../CONTRIBUTING.md#publish-a-version) in CONTRIBUTING.md. What the workflow does at each step is in [Deployment](../architecture/deployment.md#a-release-releaseyml).

| The release stops with | Do this |
|---|---|
| `v… already has a release` | Change the version. If it is only a draft you do not want, delete the draft and run the workflow again |
| `v… is still a draft` | Publish the draft, or delete it, and run the workflow again |
| `The fonts or the package changed after v…` | That version can no longer go to npm from `main`: raise the version |
| `CHANGELOG.md has no section for …` | Add a `## <version>` section to `CHANGELOG.md` on `main` |

## Verify

1. The GitHub release has four zips: `Glifia-<version>.zip` and one for each family.
2. Install a font from a zip and check that its version matches: `0.1.0` appears as `0.100`.
3. If it went to npm, `npm view @glifia/font version` prints the new version.

## Roll back

**Before publishing**, nothing is public: delete the GitHub draft and do not approve the staged package on npmjs.com.

**After publishing**, the policy is to publish a fix and mark the bad version. Do not delete it: projects that already use it would stop installing.

1. Fix the problem in a pull request. To return to earlier drawings, use `git revert <commit>`.
2. Raise the patch version, for example from `0.1.0` to `0.1.1`, and explain the fix in `CHANGELOG.md`.
3. Publish it as usual.
4. Mark the bad version on npm:

   ```sh
   npm deprecate @glifia/font@0.1.0 "Broken accents: use 0.1.1"
   ```

5. Edit the bad GitHub release and put a warning with a link to the new version at the top of its notes.

There is no stored data to migrate. People who installed desktop fonts must install the new zip themselves; nothing updates their computer.

## Who can release

Only Jesús Omar López González, and always after his own review. Nobody replaces him: if he is not available, there is no release.
