# Zero-Trust Reproduction Guide

This guide gives exact from-scratch commands for an independent reviewer to verify every proof bundle in `l4rp7/verified-science-proofs` without trusting pre-rendered summaries or receipts.

## Prerequisites

- **Checksums:** `sha256sum` (coreutils) or `shasum -a 256`
- **Stage 1 (Vexil Kernel):** Vexil `v4.4.2+` (`cargo install vexil_cli` or via [`l4rp7/vexil`](https://github.com/l4rp7/vexil))
- **Stage 2 (Interval Oracle):** Python 3 with `mpmath` (`pip install mpmath`)
- **Stage 3 (Lean 4 Kernel):** Lean `v4.33.1` (zero external packages required)

## 1. Clone & Verify File Integrity

```bash
git clone https://github.com/l4rp7/verified-science-proofs.git
cd verified-science-proofs
sha256sum -c SHA256SUMS.txt
```

Every tracked file across `proofs/` and `preprints/` (217/217 files) must report `OK`.

## 2. Stage 1 — Re-Verify Vexil Kernel Witnesses (`vexil-kernel-1.2`)

Re-run the zero-dependency Rust kernel checker against each bundle's `.witness.v1.json` and bound `.vxl` source file (151 kernel rules total):

```bash
for w in proofs/*/*/*.witness.v1.json; do
  dir="$(dirname "$w")"
  vxl="$(ls "$dir"/*.vxl | head -n 1)"
  echo "=== Stage 1: $(basename "$dir") ==="
  vexil kernel-check "$w" --source "$vxl"
done
```

Expected output for every bundle: `"kernel":"vexil-kernel-1.2","valid":true` with exit code `0`.

## 3. Stage 2 — Re-Run Independent 60–65-Digit `mpmath.iv` Oracles

Run each standalone Python outward-rounded interval verifier:

```bash
for f in proofs/*/*/independent_verify.py; do
  echo "=== Stage 2: $f ==="
  python3 "$f"
done
```

## 4. Stage 3 — Re-Check Standalone Lean 4 Proofs

Verify every Lean 4 module (all modules are standalone with zero external dependencies and print their axioms via `#print axioms`):

```bash
for f in proofs/*/*/*.lean; do
  echo "=== Stage 3: $f ==="
  lean "$f"
done
```

(If running inside a Lake workspace, substitute `lake env lean "$f"`.)

## 5. 1-Character Tamper Test (Demonstrating Rejection)

Verify that modifying a single character in a witness file causes `vexil kernel-check` to reject the certificate with a non-zero exit code:

```bash
cp proofs/power_grids/lossy_5bus_pv_powerflow/lossy_5bus_pv_powerflow.witness.v1.json /tmp/tampered.witness.v1.json
python3 -c '
p = "/tmp/tampered.witness.v1.json"
s = open(p).read()
i = s.find("\"source_sha256\"")
q = s.find("\"", i + 16) + 1
s = s[:q] + ("0" if s[q] != "0" else "1") + s[q+1:]
open(p, "w").write(s)
'
vexil kernel-check /tmp/tampered.witness.v1.json \
  --source proofs/power_grids/lossy_5bus_pv_powerflow/lossy_5bus_pv_powerflow.vxl
echo "Exit code: $?"   # Expected: non-zero (1) with witness_sha256 mismatch
rm -f /tmp/tampered.witness.v1.json
```

## 6. Re-Verify Tamper-Evident Preprints (`generated_drafts` & `publish_ready`)

Verify all 48 LaTeX and Markdown preprints against their underlying witnesses and `vexil-kernel-1.2`:

```bash
for tier in generated_drafts publish_ready; do
  for p in preprints/"$tier"/*/*/preprint.tex preprints/"$tier"/*/*/preprint.md; do
    rel="$(dirname "${p#preprints/$tier/}")"
    w="$(ls proofs/"$rel"/*.witness.v1.json | head -n 1)"
    v="$(ls proofs/"$rel"/*.vxl | head -n 1)"
    l="$(ls proofs/"$rel"/*.lean | head -n 1)"
    vexil preprint --check "$p" --witness "$w" --source "$v" --lean "$l"
  done
done
```

Expected output for every file: `"valid":true,"mode":"witness_verified"` with exit code `0`.
