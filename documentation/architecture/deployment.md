---
title: Deployment
owner: Jesús Omar López González
sources:
  - .github/workflows/**
  - .github/dependabot.yml
  - packages/font/package.json
verified: 3e3c0f6
status: current
---

# Deployment

"Deploying" Glifia means publishing files: four zips in a GitHub release and, optionally, a version of `@glifia/font`. There are no servers and no staging copy. This page describes the automation; the steps a person follows are in [Deploy and rollback](../operations/deploy-and-rollback.md).

## Every change: build.yml

Runs on pull requests, on pushes to `main`, and when the release workflow calls it.

```mermaid
flowchart TB
    trigger["Pull request, push to main,<br/>or release.yml"] --> build
    subgraph fontsjob["Job: fonts"]
        build["Build all fonts"] --> test["pytest"]
        test --> spector["Fontspector:<br/>universal and languages"]
        spector --> pack["npm pack --dry-run"]
        pack --> artifact["Artifact: fonts"]
    end
    subgraph proofjob["Job: proof (pull requests only)"]
        old["Build the base commit,<br/>variable only"] --> compare["scripts/proof.py"]
        compare --> page["Artifact: proof"]
    end
    artifact --> compare
```

- A failure in any step of `fonts` stops the job, so `proof` does not run either.
- A new push to a pull request cancels the run in progress (`concurrency`). Runs on `main` are not cancelled.
- Limits: 30 minutes for `fonts`, 20 for `proof`.

## A release: release.yml

Started by hand (`workflow_dispatch`), and only from `main`.

```mermaid
sequenceDiagram
    autonumber
    actor M as Maintainer
    participant W as release.yml
    participant G as GitHub Releases
    participant N as npm
    M->>W: Run workflow (npm box optional)
    W->>W: build.yml: build and check everything
    W-->>M: Wait for approval (environment "release")
    M->>W: Approve
    alt version already released without the npm box, or no CHANGELOG section
        W-->>M: Job fails, nothing is created
    else
        W->>G: Create draft with four zips
        M->>G: Read and publish the draft
    end
    opt npm box ticked
        W-->>M: Wait for approval again
        M->>W: Approve
        W->>N: npm stage publish
        M->>N: Approve the staged package
    end
```

| Job | Permissions | Result |
|---|---|---|
| `build` | `contents: read` | The `fonts` artifact |
| `github` | `contents: write` | Draft release `v<version>`: one zip per family and one with everything |
| `npm` | `contents: read`, `id-token: write` | Package waiting in npm's *Staged Packages* |

Only one release runs at a time (`concurrency: release`). If the version is already published on GitHub and the npm box is ticked, the `github` job creates nothing and the package goes to npm. It stops if the fonts or the package changed since that release.

The version comes from `packages/font/package.json` and the notes from the matching section of `CHANGELOG.md`.

> Inferred: `github` and `npm` both name the `release` environment and run one after the other, so a release with npm asks for approval twice. This has not been checked in a real run.

## Dependency updates

Dependabot opens one grouped pull request a month for GitHub Actions and one for Python packages, and waits 7 days after a version appears (`.github/dependabot.yml`). It does not cover the versions written inside the workflows: Fontspector `1.9.3` and `npm@12.2.3` are changed by hand.

## GitHub settings

These live on GitHub, not in the repository. Set on 2026-12-28:

- **Environment `release`:** waits for the approval of `JesusOmarDev1` and accepts only the `main` branch. He can approve the releases he starts.
- **Rules of `main`:** a pull request, the review of the code owner, and the `fonts` job of *Build* passing. The rule finds the job by its name: if you rename it, change the rule too, or no pull request can be merged. The owner of the organization can bypass these rules.

## Open questions

For Jesús Omar López González:

- **`@glifia/font` is not on npm.** Its first version has to be published by hand.
