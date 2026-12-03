# Working in this repository

Maintain a portable OpenMBEE CSS and asset library with plain HTML examples.
Keep website navigation, content, sponsor records, and generators in consumers.

## Read for the task

- Shared visual changes: read DESIGN.md and docs/maintaining.md, then affected
  CSS, component documentation, and examples before editing.
- Identity or asset changes: read guidelines/OpenMBEE_brandguidelines.pdf,
  assets/logos/README.md, and docs/brand-audit.md. Preserve supplied artwork;
  distinguish official rules from supporting website choices.
- Components/tokens: read docs/components.md and relevant design-system files.
- Consumer integration: follow docs/adopt-with-agent.md in the consumer repository.
- Packaging/releases: read docs/releases.md and scripts/package.sh.

## Change and verify

Use existing --openmbee- variables and openmbee- classes; keep foundations scoped
to .openmbee-theme. Reuse semantic tokens. Update examples and documentation with
public contract changes. Ask before adding production dependencies.
Retain licenses and asset provenance; report unresolved permissions explicitly.
Preserve unrelated work and keep changes focused.

Run from the repository root:

```sh
python3 scripts/check.py
bash scripts/package.sh
```

For script changes, add or update relevant automated checks. For visual changes,
perform the manual checks in docs/maintaining.md when available and report actual
results and skipped checks. Documentation-only changes need no new implementation
tests; verify links and packaging. Automated checks do not certify accessibility.

Follow CONTRIBUTING.md for review. Document compatibility changes and migrations
in docs/releases.md. Commit, push, publish, and change settings only when authorized.
