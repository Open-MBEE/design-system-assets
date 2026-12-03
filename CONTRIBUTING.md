# Contributing

Start with the [maintenance guide](docs/maintaining.md). It explains where changes
belong, public class and token conventions, examples, accessibility checks, and review.
Use the [official guidelines](guidelines/OpenMBEE_brandguidelines.pdf) as the source
for brand identity and the [brand audit](docs/brand-audit.md) for supporting UI choices.

For each change:

1. Explain the consumer need and keep the change focused.
2. Update shared CSS, working examples, and documentation together.
3. Run `python3 scripts/check.py` and `bash scripts/package.sh`.
4. Review affected examples in a browser and report checks performed or skipped.
5. Describe compatibility changes and migration steps in [release notes](docs/releases.md).

Preserve supplied artwork and font licensing. Keep website content and generators
in consuming repositories. Generated `dist/` archives are ignored; the
[release guide](docs/releases.md) describes publication and adoption.

## Welcome contributions

Bug reports, documentation corrections, accessibility improvements, reusable CSS,
and examples based on real website needs are welcome. Use an issue to describe a
problem or propose a larger change; small fixes can go directly to a pull request.
No package installation is needed for the existing checks.

## Review and testing

Open a pull request targeting `main`. The repository's code owner,
[@rororowyourboat](https://github.com/rororowyourboat), maintains the shared system
and reviews contributions. Explain what changed, why it is useful, and how it was
checked. For code changes, include or update relevant automated checks; for CSS
and markup changes, update the working examples and report visual and accessibility
checks performed. Documentation-only changes do not need new tests.

The `basic-checks` CI job must pass before merging. It validates examples, token
references, fonts and contrast pairs, then builds and verifies archives/checksums.
It does not replace browser or screen-reader checks. Report skipped checks plainly.

The default branch requires pull requests and passing `basic-checks`, and blocks
force pushes and deletion. No additional approval is required while the project
has a sole maintainer; external contributions should be reviewed by the code owner.
Adding another maintainer is a good point to revisit approval requirements.
