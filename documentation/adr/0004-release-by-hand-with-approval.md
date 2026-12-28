---
title: 0004 — Release by hand, with approval
owner: Jesús Omar López González
sources:
  - .github/workflows/release.yml
verified: 54abec5
status: current
---

# 0004. Release by hand, with approval

- **Status:** accepted
- **Date:** 2026-12-27 (the decision shipped in 0.1.0; this record was written afterwards)
- **Deciders:** Jesús Omar López González
- **Affects:** [deployment](../architecture/deployment.md), [threat model](../security/threat-model.md)

## Context

A published version is hard to take back: people install the fonts on their computers and projects pin the npm package. The maintainer wants to be the only one who decides when a version appears.

## Decision

We will never publish automatically. The release workflow starts by hand from `main`, checks everything again and waits for approval in the `release` environment. It then leaves a **draft** on GitHub and, if asked, a **staged** package on npm. Each becomes public only when the maintainer publishes it.

## Alternatives considered

Alternatives were not recorded at the time.

> Inferred: publishing on every tag or merge would be faster, but one mistaken or stolen action would reach users directly. An npm token kept in GitHub would be simpler than trusted publishing, but it could leak.

## Consequences

- **Good:** nobody gets a version that the maintainer has not seen, and there is no npm password or token stored in GitHub.
- **Bad:** a release takes several manual steps in two websites, and depends on one person being available.
