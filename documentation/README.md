# Glifia — architecture documentation

How this repository turns the drawings of Glifia Sans, Mono and Serif into fonts, and why it works that way. To install and use the fonts, read the [main README](../README.md).

## Start here

1. [Set up and build](../CONTRIBUTING.md#set-up): two commands, no other preparation than installing uv.
2. [System context](architecture/c4-context.md): the parts and the people around them.
3. [Glossary](glossary.md): what master, designspace or proof mean here.

## Features

| Feature | What it covers |
|---|---|
| [Typefaces](features/typefaces/README.md) | The three families and their sources. [Data model](features/typefaces/data.md): what the files contain and the rules they must follow |
| [Programming symbols](features/programming-symbols/README.md) | How Glifia Mono joins `=>` or `!==` and keeps every character's width |
| [Font build](features/font-build/README.md) | From sources to installable and web fonts, the proof page and the README images |
| [npm package](features/npm-package/README.md) | `@glifia/font`: its imports, how it is packed and Next.js |

## Architecture and operations

| Document | What it answers |
|---|---|
| [Deployment](architecture/deployment.md) | What runs on each change and on a release |
| [Non-functional requirements](architecture/nfr.md) | Which limits are checked automatically |
| [Deploy and rollback](operations/deploy-and-rollback.md) | How to publish and what to do with a bad version |
| [Threat model](security/threat-model.md) | How the published fonts are protected from tampering |

## Decisions

| ADR | Status | Decision |
|---|---|---|
| [0001](adr/0001-ufo-sources-are-the-only-original.md) | accepted | UFO sources are the only original |
| [0002](adr/0002-generate-italics-by-slanting.md) | accepted | Generate the italics by slanting |
| [0003](adr/0003-one-version-number.md) | accepted | One version number for everything |
| [0004](adr/0004-release-by-hand-with-approval.md) | accepted | Release by hand, with approval |
| [0005](adr/0005-support-browsers-without-variable-fonts.md) | accepted | Support browsers without variable fonts |

Name a new one with the next number: `adr/0006-short-title.md`.

## Keeping this current

Each document lists the files it describes (`sources`) and the commit it was last checked against (`verified`). When you change those files, update the document in the same pull request. `/skill:architecture-docs check` lists the ones that fell behind; its checker needs `--docs documentation` in this repository.

`specimen-light.svg` and `specimen-dark.svg` in this folder are the images of the main README. `uv run scripts/specimen.py` generates them.
