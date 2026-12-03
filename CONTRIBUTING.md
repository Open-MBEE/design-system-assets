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
