# Vexil Preprints: Raw Generated Drafts vs. Publish-Ready Manuscripts

Every proof bundle in `l4rp7/verified-science-proofs` is paired with two side-by-side preprint directories built with `vexil preprint` (`vexil 4.4.2`):

- **`preprints/generated_drafts/`** — Exact, unmodified base scaffolds (`preprint.tex`, `preprint.md`, `preprint.pdf`) emitted directly by `vexil preprint` from each bundle's `.witness.v1.json`, `.vxl`, and `.lean` files.
- **`preprints/publish_ready/`** — Publication-ready manuscripts (`preprint.tex`, `preprint.md`, `preprint.pdf`) obtained by expanding the `HUMAN-EDITABLE` sections (Abstract, Mathematical Formulation, Proof Strategy, Limitations & Scope, and Bibliography) while keeping every locked `VEXIL-VERIFIED` block byte-for-byte intact.

## Cryptographic Integrity Check

All 32 `.tex` and `.md` files across both directories pass cryptographic re-verification against `vexil-kernel-1.2`:

```bash
vexil preprint --check preprints/publish_ready/<domain>/<bundle>/preprint.tex \
  --witness <domain>/<bundle>/<name>.witness.v1.json \
  --source <domain>/<bundle>/<name>.vxl \
  --lean <domain>/<bundle>/<name>.lean
```
