---
title: System context (C4 level 1)
owner: Jesús Omar López González
sources:
  - scripts/**
  - packages/font/**
  - .github/workflows/**
  - pyproject.toml
verified: 54abec5
status: current
---

# System context

Glifia is a type family for interfaces, code and reading. This repository holds its editable drawings and the programs that turn them into installable fonts and an npm package.

There is no server, database or user account. Everything runs on a contributor's computer or in GitHub Actions, and the result is files.

```mermaid
flowchart LR
    contributor(["Contributor"])
    maintainer(["Maintainer"])
    glifia["<b>glifia-font</b><br/>Drawings, build and checks"]
    github["GitHub<br/>(external)"]
    npm["npm registry<br/>(external)"]
    desktop(["Desktop user"])
    web(["Web developer"])
    contributor -->|"Changes a letter"| glifia
    maintainer -->|"Starts and approves a release"| github
    glifia -->|"Runs its checks and stores zips"| github
    github -->|"Sends the package for approval"| npm
    github -->|"Zip files"| desktop
    npm -->|"@glifia/font"| web
```

| Actor or system | Role | How it connects |
|---|---|---|
| Contributor | Edits `sources/` in Fontra or a UFO editor and opens a pull request | [CONTRIBUTING.md](../../CONTRIBUTING.md) |
| Maintainer | Decides the version, approves and publishes it | [Deploy and rollback](../operations/deploy-and-rollback.md) |
| Desktop user | Installs a zip from GitHub Releases | [README.md](../../README.md#install) |
| Web developer | Installs `@glifia/font`, with or without Next.js | [npm package](../features/npm-package/README.md) |
| GitHub | Hosts the code, runs the workflows and stores the releases | `.github/workflows/` |
| npm registry | Holds the package until the maintainer approves it, then serves it | `npm stage publish` in `release.yml` |
| Fontspector | Font quality checker, version 1.9.3, downloaded in CI | `fonttools/setup-fontspector` in `build.yml` |

## What it is made of

Nothing here is deployed as a running service, so there is no separate containers document (C4 level 2). These are the parts:

```mermaid
flowchart LR
    sources["sources/<br/>UFO masters"] --> build["scripts/build.py"]
    version["package.json<br/>version"] --> build
    build --> fonts["fonts/<br/>variable, ttf, webfonts"]
    fonts --> tests["tests/"]
    fonts --> proof["scripts/proof.py"]
    fonts --> specimen["scripts/specimen.py"]
    fonts --> prepare["prepare.mjs"]
    prepare --> package["npm package"]
    fonts --> zips["Release zips"]
```

| Part | Technology | Code | Documented in |
|---|---|---|---|
| Drawings and features | UFO, designspace, OpenType feature code | `sources/` | [Typefaces](../features/typefaces/README.md), [programming symbols](../features/programming-symbols/README.md) |
| Build and visual checks | Python 3.13, fontmake, fontTools, uv | `scripts/` | [Font build](../features/font-build/README.md) |
| Web package | JavaScript modules, CSS | `packages/font/` | [npm package](../features/npm-package/README.md) |
| Tests | pytest, HarfBuzz | `tests/` | The feature each test covers |
| Automation | GitHub Actions | `.github/workflows/` | [Deployment](deployment.md) |
