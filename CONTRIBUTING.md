# Contributing

## Set up

Install [uv](https://docs.astral.sh/uv/). Every command below runs from the root of the repository on Windows, macOS and Linux.

| Command | Result |
| --- | --- |
| `uv run scripts/build.py` | All the fonts, in `fonts/` |
| `uv run scripts/build.py Mono --variable-only` | One family, variable only: quick check of a change |
| `uv run pytest` | Tests. They need a full build |
| `uv run scripts/proof.py path/to/old/fonts` | `out/proof.html`: what changed since another build |
| `uv run scripts/specimen.py` | The images of the README |

`fonts/` and `out/` are not committed. GitHub builds the fonts again for every pull request and release.

## Change a letter

`sources/` is the only original. Each family has three masters, and the build calculates everything in between:

| Family | Lightest | Middle | Heaviest |
| --- | --- | --- | --- |
| Sans, Mono | Thin 100 | Regular 400 | Black 900 |
| Serif | Light 300 | Regular 400 | Black 900 |

1. Keep a copy of the current fonts to compare: build, then copy `fonts/` somewhere else.
2. Open the `.designspace` file of the family in [Fontra](https://fontra.xyz), which is free, or in any UFO editor.
3. Make the change **in the three masters**. They must keep the same points in the same order.
4. Build, run the tests and open the proof. Look at the lightest weight, Regular, SemiBold and Black at a large size: a drawing can be right in the masters and wrong in between.
5. Open a pull request. The *proof* artifact shows the reviewer every glyph, spacing and feature that changed.

Good to know:

- The italics of Sans and Mono have no files of their own. The build slants the upright masters 9.5 degrees and keeps boxes, arrows and interface symbols upright.
- Accented letters are made of parts: changing `a` also changes `á`, `à` and `ä`.
- The programming symbols are at the end of `features.fea`, in the three Mono masters. Keep the three files equal.

## Quality checks

GitHub blocks a change when the tests or [Fontspector](https://github.com/fonttools/fontspector) fail. To run Fontspector on your computer, download version 1.9.3 from its releases page:

```sh
fontspector --profile universal --loglevel warn fonts/GlifiaSans/variable/*.ttf
```

## Publish a version

Only the maintainer decides when the version changes. It lives in one place, `packages/font/package.json`, and the build writes it into the fonts: 0.1.0 becomes 0.100. A font has room for only three decimals, so after 0.9 comes 1.0: 0.10.0 does not build.

1. Change the version and add its section to `CHANGELOG.md`, in a pull request.
2. Run the *Release* workflow from `main`. It builds and checks everything, then waits for approval.
3. Approve it. A **draft** release appears with four `.zip` files. Read it and publish it.
4. If you ticked the npm box, the package is waiting on npmjs.com, in *Staged Packages*. Approve it there with your second factor. If you did not tick it, publish the release and run the workflow again with the box ticked, before the fonts or the package change.

<details>
<summary>One-time setup</summary>

**GitHub**, before the first release: in *Settings › Environments* create `release` and add yourself as a required reviewer. On free plans this needs a public repository. Without the reviewer, the workflow does not wait for approval.

**npm**, once the `@glifia` organization exists:

1. Publish the first version by hand from a computer: build the fonts, then run `npm publish` in `packages/font`.
2. On npmjs.com, in the settings of the package, add a trusted publisher: repository `Glifia/glifia-font`, workflow `release.yml`, environment `release`. Allow only `npm stage publish`.

</details>

## License of contributions

By contributing you agree to publish your work under the [SIL Open Font License 1.1](OFL.txt).
