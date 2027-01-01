# 8D Pedlosky–Samelson Baroclinic Wave Instability Proof Bundle

**Author:** Shlok Bendkule (ORCID: 0009-0004-8376-4387)  
**Domain:** Geophysical Fluid Dynamics (`geophysical_fluid_dynamics`)  
**Primary Reference:** N. B. Tufillaro, *"Testing periodic-orbit theory on a chaotic baroclinic wave"*, `arXiv:2612.12065v1` (07 Dec 2026).

## Summary of Certified Results
1. **Universal All-$J \ge 2$, All-$\gamma > 0$ Linear Stability:** Proves $\sum_{j=1}^J a_j(2b_j - 1) \ge \frac{66496}{245025\pi^2} > 0$ for all $J \ge 2$, ruling out Hopf or steady-state destabilization of $E_\pm^*$ for all $\gamma > 0$ (including Samelson's $J = 6$ 8D chaotic model and the $J = \infty$ PDE limit).
2. **Exact $J = 1$ Hopf Threshold:** Proves the 1-mode ($n = 3$) truncation destabilizes at exact $\gamma_H^{(1)} = \sqrt{2/33} \approx 0.246182981959$ via Routh–Hurwitz $c_2 c_1 - c_0 = \frac{\gamma}{36}(33\gamma^2 - 2)$.
3. **Exact 8D Divergence & Finite-Truncation Shift:** Certifies $\nabla \cdot \mathbf{v}(\gamma = 0.1315) = -\frac{58725132451}{68726988000} \approx -0.854470$ and proves $A_*^{(6)} = \pi\sqrt{2029052025/20013170048} \approx 1.0003190077 > 1$ (finite-$J$ shift vs. $J = \infty$ limit $A = 1$).
4. **Max-Dimension 8D Krawczyk & $3\times 3 / 4\times 4$ Authentic Lyapunov Certificates:** 3 full 8-dimensional `KrawczykRootWitness`es ($\|M\|_\infty = 2.01 \times 10^{-5}$) with 65-dps uniform $8 \times 8$ interval Cholesky Lyapunov stability, plus authentic exact-integer $3\times 3$ ($J=1$) and $4\times 4$ ($J=2$) Lyapunov pairs.

## Reproducibility (3-Stage Fail-Closed Pipeline)
```bash
# Stage 1: Vexil v4.4.4 (commit fe43f235, vexil-kernel-1.2, 11/11 rules)
vexil check baroclinic_wave_instability.vxl
vexil build baroclinic_wave_instability.vxl -o bw_bin && ./bw_bin
vexil kernel-check baroclinic_wave_instability.witness.v1.json --source baroclinic_wave_instability.vxl

# Stage 2: Independent 65-dps mpmath.iv + exact Fraction + 8x8 interval Cholesky oracle
python3 independent_verify.py

# Stage 3: Pure Lean 4 v4.33.1 (15/15 theorems, 0 sorry, 0 warnings)
lean baroclinic_wave_instability.lean

# Bundle integrity
sha256sum -c SHA256SUMS.txt
```
