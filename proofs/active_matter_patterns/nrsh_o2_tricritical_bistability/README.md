# NRSH $O(2)$ Tricritical Turing, Codimension-2 Organizing Centers & Bistability — Verified Proof Bundle

**Author:** Shlok Bendkule (ORCID: `0009-0004-8376-4387`)  
**Domain:** Active Matter & Nonreciprocal Pattern Formation (`active_matter_patterns`)  
**Target:** Y. Tateyama, D. Greve, H. Ito, S. Komura, H. Kitahata, and U. Thiele, *Chaos* **36**, 073149 (July 2026), DOI `10.1063/5.0326119`, `arXiv:2602.04325v1`.

## Highlights
1. **Closed-Form Tricritical Turing Parametrization (Closing Table 2 Gap):** Proved universally that for all $\chi > 0, \delta < 0$, $\varepsilon_{\mathrm{TT}} = \frac{\chi\delta}{\sqrt{\chi^2+4\delta^2}}$ and $\alpha_{\mathrm{TT}} = \frac{\chi^2+2\delta^2}{\sqrt{\chi^2+4\delta^2}}$, yielding the exact horizontal asymptote $\varepsilon_{\mathrm{TT}} \to -\chi/2$, universal $\alpha_{\mathrm{TT}} > \chi$, and global impossibility of subcritical Turing onset for all $\delta \ge 0$.
2. **Global Codimension-2 Organizing Centers:** Formally proved the $O(2)$-TB structural lock ($D/M = 1/3$, $D < 0$, $\operatorname{sgn}(A) = -\operatorname{sgn}(\delta)$), universal triple coincidence of DP (Eq. 29) + TW Hopf (Eq. 30) + SS Saddle-Node discriminant (Eq. 24), and universal Double-SNIPer quartic perfect-square factorization (Eq. 32).
3. **3-Stage Verified Nonlinear Stability & Hysteretic Bistability:** Certified coexisting locally asymptotically stable Null state $N$ (2×2 exact integer Lyapunov) and stable AP-SS (2D Krawczyk + 3×3 uniform box-Lyapunov), separated by a disjoint hyperbolic saddle AP-SS, plus the TW Hopf threshold $\alpha_H \approx 1.4337300123$ and stable 3D polar TW (3D transcendental Krawczyk + 3×3 coupled uniform box-Lyapunov).

## Scope & Claim Calibration
- Lean 4 algebraic theorems are proved over `Int` in cleared-denominator form (transferring identically to `Real` wherever denominators $S, T, \alpha+\delta > 0$).
- All stability and Krawczyk certificates govern the one-mode Galerkin ODE reduction (Eqs. 2a–2b / 3a–3c) of Tateyama et al. (2026), not the full NRSH PDE (Eqs. 1a–1b) or global saddle-loop orbits.

## Reproduce All 3 Stages
```bash
vexil check nrsh_o2_tricritical_bistability.vxl
vexil build nrsh_o2_tricritical_bistability.vxl -o /tmp/nrsh_bin && /tmp/nrsh_bin
vexil kernel-check nrsh_o2_tricritical_bistability.witness.v1.json --source nrsh_o2_tricritical_bistability.vxl
python3 independent_verify.py
lean nrsh_o2_tricritical_bistability.lean
sha256sum -c SHA256SUMS.txt
```
