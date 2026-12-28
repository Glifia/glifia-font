---
title: Threat model (STRIDE)
owner: Jesús Omar López González
sources:
  - .github/**
  - packages/font/package.json
  - pyproject.toml
  - uv.lock
verified: 15454b9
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
| Pull request → drawings | Tampering | A letter is altered among thousands of files | The *proof* page shows every changed glyph; tests | The proof [misses removed glyphs and spacing](../features/font-build/README.md#findings) |
| Dependencies → build | Tampering | An action or package is replaced by a malicious one | Actions pinned by commit; `uv.lock` with `--locked`; 7-day wait in Dependabot | The Fontspector download is chosen by version, and this repository does not check its hash |
| Release → GitHub | Spoofing, elevation | Someone with write access starts a release | Runs only from `main`; approval in the `release` environment; the result is a draft | The approval depends on a GitHub setting (see below) |
| Release → npm | Spoofing | A stolen token publishes a fake version | Trusted publishing with `id-token: write`: no stored npm token; staged package with second factor | The first version is published by hand from a computer |
| Published version | Repudiation | Nobody knows which code produced a zip | The release tag targets `$GITHUB_SHA`; the version is inside the fonts | Zips have no checksum or signature |
| CI | Denial of service | A pull request blocks the runners | Time limits, and new pushes cancel old runs | None needed |

Information disclosure does not apply: the fonts and their sources are made to be shared under the [OFL](../../OFL.txt), and the workflows use no stored secrets of the project.

## Open questions

For Jesús Omar López González. The repository cannot show these settings:

- Is the `release` environment protected with a required reviewer and limited to `main`?
- Does `main` require a pull request and passing checks?
- Is trusted publishing set up on npm, limited to `npm stage publish`?
