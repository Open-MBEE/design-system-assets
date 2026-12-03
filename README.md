# OpenMBEE branding

Shared brand assets, namespaced CSS, and plain HTML examples for static websites.
No package installation, JavaScript, framework, or build step is required to use the styles.

- [Official assets and logo rules](openmbee/README.md)
- [Getting started](docs/getting-started.md)
- [Components and accessibility](docs/components.md)
- [Brand audit and contrast](docs/brand-audit.md)
- [Releases and upgrades](docs/releases.md)
- [Working examples](examples/index.html) (open locally in a browser)

## Repository

`openmbee/` preserves the supplied guidelines and artwork. `design-system/` contains
portable CSS and licensed fonts. `examples/` loads those exact styles. `docs/`
explains adoption and maintenance. Site navigation, generators, sponsorship data,
and Python helpers remain in consuming websites.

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
No blanket license for the artwork or new CSS is asserted here; maintainers should
establish distribution terms before public release. Font redistribution retains its OFL.
