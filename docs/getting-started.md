# Getting started

Download a specific published release and verify its SHA-256 checksum. Copy
`design-system/` and `openmbee/` together into, for example,
`vendor/openmbee/0.1.0/`. Keep the font directory beside `fonts.css`.
Version 0.1.0 is prepared locally; do not assume a hosted release exists yet.

```html
<link rel="stylesheet" href="vendor/openmbee/0.1.0/design-system/fonts.css">
<link rel="stylesheet" href="vendor/openmbee/0.1.0/design-system/tokens.css">
<link rel="stylesheet" href="vendor/openmbee/0.1.0/design-system/foundations.css">
<link rel="stylesheet" href="vendor/openmbee/0.1.0/design-system/components.css">
<section class="openmbee-theme">
  <div class="openmbee-container openmbee-section">
    <h2>Engineering together</h2>
    <a class="openmbee-button" href="/participate.html">Participate</a>
  </div>
</section>
```

`fonts.css` is optional; it hosts ABeeZee Regular with `font-display: swap`.
Only regular weight is bundled. Do not rely on a synthesized bold face for brand
headings. Font upstream: https://github.com/google/fonts/tree/main/ofl/abeezee
(downloaded 2026-12-03, unchanged TTF and OFL).

Tokens use `--openmbee-`; classes use `openmbee-`. Foundations style elements only
inside `.openmbee-theme`. The root tokens themselves do not restyle elements.
Components assume a theme ancestor (or the same element) and the documented load order.
Override variables on your theme wrapper after loading the styles. Recheck contrast
when changing semantic colors. Add `.openmbee-dark` to a section for the dark palette.

## Website migration

After maintainers publish a release, vendor its exact archive in the website and
record the version/checksum. Replace `.panel` with `.openmbee-panel`, `.btn.primary`
with `.openmbee-button`, `.btn.ghost` with `.openmbee-button--secondary` plus the base
class, `.partner` with `.openmbee-organization-card`, `.res` with
`.openmbee-resource-card`, and `.tag` with `.openmbee-label`.

Update generators to emit these classes. Keep site navigation, content, sponsorship
records, diagrams, and scripts in the website. Remove migrated CSS only after comparing
representative pages and checking mobile layout, contrast, focus, and link behavior.
The website migration is pending a published release; this repository does not change it.
