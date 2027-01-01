# 2D BEC LHY Josephson Dimer: Exact Bifurcation Boundaries, Saddle-Node Correction, and Hamiltonian Stability

**Author:** Shlok Bendkule (ORCID: `0009-0004-8376-4387`)  
**Domain:** `condensed_matter` (Cold Atoms & Quantum Gases)  
**Primary Source:** S. R. Otajonov & F. Kh. Abdullaev, *"Josephson Dynamics of 2D Bose-Einstein Condensates in Dual-Core Trap: Homogeneous, Droplet-Droplet, and Vortex-Vortex Regimes"*, `arXiv:2602.05001v2` (2026), Sec. III (Eqs. 4–5, 12–14, Figs. 6–7).

## Verified Results

1. **Exact Fold-of-Pitchfork Boundary ($\sigma = +1$):** Zero-phase pitchforks exist iff $0 < \kappa \le \kappa_{\max}(q, g) = \frac{16 q^3}{243 g^2}$ (coalescing at $N_{\mathrm{double}} = \frac{32 q^2}{81 g^2}$), making the qualitative Fig. 7 strong-$\kappa$ disappearance exact.
2. **Exact Codimension-2 Tricritical Point ($\sigma = +1$):** $\alpha = \beta = 0$ at $\kappa_{\mathrm{TC}} = \frac{64 q^3}{2197 g^2}$, $N_{\mathrm{TC}} = \frac{128 q^2}{169 g^2}$, with $\gamma(N_{\mathrm{TC}}) = -\frac{36 q^3}{2197 g^2} < 0$, marking the exact boundary where the local subcritical pitchfork at $Z = 0$ turns supercritical.
3. **Universal $\pi$-Phase Supercriticality ($\sigma = -1$):** $\beta(N) = \frac{g x^3}{8} + \kappa > 0$ globally for all $q, g, \kappa > 0$, resolving the paper's internal Fig. 6c caption (supercritical) vs. Sec. III.2 text (subcritical) contradiction.
4. **Certified Saddle-Node Correction ($q=g=1, \kappa=0.01$):** 2D Krawczyk (`||M||_inf = 3.17e-7`) + 65-dps `mpmath.iv` certifies $N_s \in [0.87620162563, 0.87620163092]$, $Z_s \in [0.81582085334, 0.81582085534]$, correcting Fig. 6b's uncertified `0.876157` by $+4.46 \times 10^{-5}$ (matching Sec. III.2's `0.8762`).
5. **Authentic Hamiltonian Hessian Stability (2D Dimer):** Three exact integer Hessians (`ExactIntegerSylvesterPSD`) at rational symmetric centers + uniform interval-box Hessian PD on symmetry-broken hysteresis ($N=0.86$) and $\pi$-phase ($N=1.0$) centers.

## 3-Stage Fail-Closed Reproduction

```bash
vexil check bec_lhy_josephson_dimer.vxl
vexil build bec_lhy_josephson_dimer.vxl -o bec_lhy_bin && ./bec_lhy_bin
vexil kernel-check bec_lhy_josephson_dimer.witness.v1.json --source bec_lhy_josephson_dimer.vxl
python3 independent_verify.py
lean bec_lhy_josephson_dimer.lean
sha256sum -c SHA256SUMS.txt
```
