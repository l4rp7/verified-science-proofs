# Class 3 Minimal Zero-One CRN — Certified Codimension-2 Bautin Bifurcation

**Author:** Shlok Bendkule (ORCID: `0009-0004-8376-4387`)  
**Reference:** Kaizhang Wang & Bican Xia (Dec 2026), *Classification of minimal zero-one reaction networks admitting nondegenerate Hopf bifurcations*, `arXiv:2612.45461`.

## Summary
Triple-oracle computer-assisted proof certifying a non-degenerate supercritical order-2 **codimension-2 Bautin (generalized Hopf) bifurcation** in the 4-species, 5-reaction Class 3 minimal zero-one mass-action chemical reaction network, proving local coexistence of **two positive limit cycles** (stable outer + unstable inner) via Kuznetsov Theorem 8.2.

## Verification Stack
1. **Stage 1 (Vexil `v4.2.0` / `vexil-kernel-1.2`):** `crnt_class3_bautin.vxl` + `crnt_class3_bautin.witness.v1.json` (13 certified steps).
2. **Stage 2 (60-digit `mpmath.iv` + Interval Dual-Number AD, ZERO `float64`, ZERO finite differences):** `independent_verify.py` -> `verification_receipt.json`.
3. **Stage 3 (Lean 4 `v4.33.1`, 0 custom axioms, 0 `sorry`):** `crnt_class3_bautin.lean`.

## Reproduce Locally
```bash
vexil check crnt_class3_bautin.vxl
vexil kernel-check crnt_class3_bautin.witness.v1.json --source crnt_class3_bautin.vxl
python3 independent_verify.py
lean crnt_class3_bautin.lean
sha256sum -c SHA256SUMS.txt
```
