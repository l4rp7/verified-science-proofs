# Non-Hermitian Dissipatively Coupled Nonlinear Cavities — Certified EP Restoration

**Author:** Shlok Bendkule (ORCID: `0009-0004-8376-4387`)  
**Reference:** Takahiro Uemura, Kota Yagi, Kenta Takata, and Masaya Notomi (08 Dec 2026), *Restoration of Exceptional-Point Response in Dissipatively Coupled Nonlinear Cavities*, `arXiv:2612.12342v1`.

## Summary
Triple-oracle computer-assisted proof certifying exact nonlinear exceptional-point (EP) restoration, defective $2\times 2$ Jordan-block coalescence, non-degenerate Kuznetsov Theorem 3.2 saddle-node unfolding, 6 provably disjoint synchronized steady states across $\Delta\kappa \in \{10^{-2}, 10^{-3}, 10^{-4}\}$, uniform $3\times 3$ Lyapunov orbital stability on the stable branch, and strictly monotone Petermann-factor blowup ($50.88 < 488.54 < 4805.15 \to \infty$).

## Verification Stack
1. **Stage 1 (Vexil `v4.3.0` / `vexil-kernel-1.2`):** `nonhermitian_ep_restoration.vxl` + `nonhermitian_ep_restoration.witness.v1.json` (11 certified steps).
2. **Stage 2 (60-digit `mpmath.iv` + 2nd-Order Interval Jet AD, ZERO `float64`, ZERO finite differences):** `independent_verify.py` -> `verification_receipt.json`.
3. **Stage 3 (Lean 4 `v4.33.1`, 0 custom axioms, 0 `sorry`):** `nonhermitian_ep_restoration.lean`.

## Reproduce Locally
```bash
vexil check nonhermitian_ep_restoration.vxl
vexil kernel-check nonhermitian_ep_restoration.witness.v1.json --source nonhermitian_ep_restoration.vxl
python3 independent_verify.py
lean nonhermitian_ep_restoration.lean
sha256sum -c SHA256SUMS.txt
```
