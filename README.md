# OpenMBEE Brand & Design System

<img src="assets/logos/png/openMBEE_logo_landscape.png" alt="OpenMBEE logo" width="440">

Shared brand assets, namespaced CSS, and plain HTML examples for static websites.
No package installation, JavaScript, framework, or build step is required to use the styles.

## Use with your coding agent

Open your website repository in your coding agent, then copy and send this prompt:

```text
Apply the OpenMBEE design system to this website using
https://github.com/Open-MBEE/design-system-assets.
Read and follow docs/adopt-with-agent.md from that repository.
Preserve this website's content and functionality.
```

The [agent adoption guide](docs/adopt-with-agent.md) covers inspecting the website,
pinning a release or provisional commit, integrating shared styles, and verifying
results. Your website's own instructions continue to apply. For design-system
maintenance, use [AGENTS.md](AGENTS.md) and [CONTRIBUTING.md](CONTRIBUTING.md).

## What it looks like

Screenshots of the working examples using the shared CSS and bundled ABeeZee font.
These show component demonstrations, not a complete website template.

### Brand, typography, buttons, and panels

[![OpenMBEE example with the primary logo, ABeeZee typography, cyan and outlined buttons, and panels](docs/images/foundations.png)](examples/index.html)

### Organization cards

[![Organization cards with cyan, violet, and neutral accents](docs/images/organizations.png)](examples/organizations.html)

### Resource cards

[![Two resource cards with category labels, descriptions, and descriptive links](docs/images/resources.png)](examples/resources.html)

Open the linked HTML files from a local checkout to explore them; GitHub shows their
source. See [screenshot maintenance notes](docs/images/README.md) when updating visuals.

## Use this repository

| You want to… | Start here |
| --- | --- |
| Find a logo, approved colors, or typography | [Brand assets and usage rules](assets/logos/README.md) |
| Understand system principles and boundaries | [Design](DESIGN.md) |
| Add the shared styles to a website | [Getting started](docs/getting-started.md) |
| Choose component markup and variants | [Component reference](docs/components.md) |
| Understand official values versus website choices | [Brand audit and contrast](docs/brand-audit.md) |
| Change or extend the shared system | [Maintenance guide](docs/maintaining.md) |
| Publish, upgrade, or roll back a version | [Release guide](docs/releases.md) |

For a website, copy a specific release into your own static assets, load its CSS,
and use the `openmbee-` classes. For logos alone, use the supplied artwork and follow
the official guidelines; you do not need the CSS.

Version 0.1.0 is prepared locally and has not been published by this work. Until a
release is available, open [the HTML examples](examples/index.html) from a local
checkout to evaluate the system. GitHub displays HTML source rather than a live demo.

## Repository

`assets/logos/` preserves the supplied artwork and usage notes; `guidelines/` holds
the official brand PDF. `design-system/` contains
portable CSS and licensed fonts. `examples/` loads those exact styles. `docs/`
explains adoption and maintenance. `scripts/` validates and packages the files.
Site navigation, generators, sponsorship data,
and Python helpers remain in consuming websites.

See [CONTRIBUTING.md](CONTRIBUTING.md) for the contribution workflow.

## Development and validation

Edit CSS and HTML directly. Open all three examples at narrow and wide widths,
zoom to 200%, and check keyboard focus and links. Run `python3 scripts/check.py`
for local asset, token, font, and documented contrast checks. This is a structural
check, not a substitute for browser or assistive technology testing.

Run `bash scripts/package.sh` to build versioned ZIP and tar archives with checksums
in ignored `dist/`. Requires Bash, Python 3 for checks, and tar/zip/sha256sum for packaging.
No release has been published by this working tree.

## Provenance and licensing

Brand artwork: Robert Sheppard Design Limited; see the existing asset README and PDF.
The bundled ABeeZee font is covered by [SIL OFL 1.1](design-system/fonts/OFL.txt).
The repository includes an [MIT license](LICENSE) for its software and documentation.
Confirm distribution rights for supplied brand artwork before public release.
Font redistribution retains its OFL.
