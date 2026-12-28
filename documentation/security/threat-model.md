---
title: Threat model (STRIDE)
owner: Jesús Omar López González
sources:
  - .github/**
  - packages/font/package.json
  - pyproject.toml
  - uv.lock
verified: 3e3c0f6
status: current
---

# Threat model

Glifia has no accounts, server or personal data. What needs protecting is the **supply chain**: a font or npm package that reaches users under the Glifia name must be the one the maintainer reviewed.

```mermaid
flowchart LR
    pr["Pull request<br/>(untrusted)"] --> ci["CI, read only"]
    deps["Actions, Python packages,<br/>Fontspector"] --> ci
    main["main branch"] --> release["Release workflow"]
    deps --> release
    release -->|"Approval"| draft["Draft and staged package"]
    draft -->|"Maintainer publishes"| users(["Users"])
```

| Boundary | Threat (STRIDE) | Example | Protection in place | Gap or action |
|---|---|---|---|---|
| Pull request → CI | Elevation of privilege | A pull request changes `build.py` to steal a token | `pull_request` trigger, `contents: read`, `persist-credentials: false` | A read-only `GITHUB_TOKEN` still reaches the Fontspector setup step |
| Pull request → drawings | Tampering | A letter is altered among thousands of files | The *proof* page shows changed glyphs, spacing and features; the code owner reviews; tests | The proof has [some limits](../features/font-build/README.md#limits-of-the-proof) |
| Dependencies → build | Tampering | An action or package is replaced by a malicious one | Actions pinned by commit; `uv.lock` with `--locked`; 7-day wait in Dependabot | The Fontspector download is chosen by version, and this repository does not check its hash |
| Release → GitHub | Spoofing, elevation | Someone with write access starts a release | Runs only from `main`; approval in the `release` environment; the result is a draft | None known |
| Release → npm | Spoofing | A stolen token publishes a fake version | Trusted publishing with `id-token: write`: no stored npm token; staged package with second factor | The first version is published by hand from a computer |
| Published version | Repudiation | Nobody knows which code produced a zip | The release tag targets `$GITHUB_SHA`; the version is inside the fonts | Zips have no checksum or signature |
| CI | Denial of service | A pull request blocks the runners | Time limits, and new pushes cancel old runs | None needed |

Information disclosure does not apply: the fonts and their sources are made to be shared under the [OFL](../../OFL.txt), and the workflows use no stored secrets of the project.

## State of the settings

Seen on GitHub and npm on 2026-12-28. The repository cannot show these, so check them again before a release.

| Setting | State |
|---|---|
| Pull request and one review to change `main` | On. Jesús Omar López González is the only person with access, and can bypass it as owner of the organization |
| Review by the code owner | On, with `.github/CODEOWNERS` naming him for every file |
| Passing checks before a merge | On: the `fonts` job of *Build* |
| `release` environment with a required reviewer | On, and limited to `main`. An administrator can skip the wait |
| Trusted publishing on npm | Not possible yet: the package has not been published |
