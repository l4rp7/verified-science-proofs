# Open Anisotropic Quantum Rabi Model with the TRK $A^2$ Term: Silver-Ratio Tricritical Point, Branch-Merger Separation, and Lyapunov Stability

- **Author:** Shlok Bendkule (ORCID: [0009-0004-8376-4387](https://orcid.org/0009-0004-8376-4387))
- **Primary Literature Target:** Jun-Ling Wang, Yi-Bo Liu, and Qing-Hu Chen, *Emergence of Rich Dissipative Phases in the Anisotropic Quantum Rabi Model Driven by the $A^2$ Term*, *Phys. Rev. A* **114**, 033707 (2026), DOI `10.1103/qscb-5mtc`, `arXiv:2601.09414v3`.
- **Domain:** Quantum Optics / Open Quantum Many-Body Systems

## Certified Results (3-Stage Fail-Closed Verification)

1. **Universal Perfect-Square Tangency Identity & Silver-Ratio Tricritical Point:** Proved identically in Pure Lean 4 (`universal_perfect_square_tangency`, `tricritical_silver_ratio_factorization`) that $Q_{\mathrm{np}}((g_c^{b,-})^2)$ is an exact perfect square for all $(\kappa, \tilde{\gamma}, \tau)$, factoring at $(\kappa=3, \tilde{\gamma}=1/2)$ into $(\tau+7)^2(\tau^2-2\tau-1)^2 / (144(\tau-1)^2)$ and yielding the exact closed-form tricritical point $\tau_{\mathrm{tri}} = 1 + \sqrt{2} \approx 2.4142135624$, $\tilde{g}_{\mathrm{tri}} = \frac{1}{2}\sqrt{1+\sqrt{2}} \approx 0.7768869870$.
2. **Strict 4-Point Anisotropy Separation ($1 < \tau_{\mathrm{tri}} < \tau_* < \tau_c^s < 3$):** Proved via 0-axiom Lean 4 (`strict_four_point_anisotropy_hierarchy`) and 2D Krawczyk contraction (`branch_merger_2d_krawczyk`, $\tau_c^s \approx 2.6029823286$, $\tilde{g}_{c0} \approx 0.8390591711$, Krawczyk contraction factor $\rho_K \approx 3.75 \times 10^{-24}$ at 65 dps), rigorously confirming $A^2$-driven separation of the tricritical point from the branch-merger.
3. **Cut Thresholds along $\tau\tilde{g} = 3$:** Certified exact quartic roots $\tilde{g}_c^b \approx 0.4149467675 < \tilde{g}_c^+ \approx 1.1734944586 < \tilde{g}_c^- \approx 1.9947618947$ across `vexil-kernel-1.2`, 65-dps `mpmath.iv`, and 0-axiom Lean 4.
4. **Authentic $2\times 2$ Integer Lyapunov Stability Pairs & Global Stability at $\tau = \kappa = 3$:** Proved $\det J_{\mathrm{np}} = Q_{\mathrm{np}}$ identically (`det_jnp_equals_qnp`), global stability $4Q_{\mathrm{np}}(3, \tilde{g}) = 1 + 4(1-4\tilde{g}^2)^2 \ge 1 > 0$ (`global_np_stability_at_tau3`), and exact integer Lyapunov pairs $(P_{\mathrm{int}}, Q_{\mathrm{int}}) \succ 0$ satisfying $P_{\mathrm{int}} J_{\mathrm{int}} + J_{\mathrm{int}}^\top P_{\mathrm{int}} + Q_{\mathrm{int}} = 0$ across low-coupling ($\tau=5/2, \tilde{g}=1/2$), re-entrant ($\tau=5/2, \tilde{g}=2$), and superradiant-free ($\tau=3, \tilde{g}=1$) normal-phase regimes.

## Formalization Note
- Universal polynomial identities in `anisotropic_qrm_a2_tricritical.lean` are proved over `Int` with zero Mathlib dependencies and transfer identically to every commutative ring (including $\mathbb{Q}$ and $\mathbb{R}$) by standard polynomial ring-homomorphism transfer.

## Scope & Limitations
- Certified in the thermodynamic ($\Delta/\omega \to \infty$) mean-field steady-state and normal-phase linearized Lindblad quadrature regime studied in Sections II--III of Wang, Liu, and Chen (2026). Finite-$\Delta/\omega$ quantum-fluctuation corrections and full superradiant-phase nonlinear global attractors are outside the scope of this bundle.

## Independent Replay
```bash
vexil check anisotropic_qrm_a2_tricritical.vxl
vexil kernel-check anisotropic_qrm_a2_tricritical.witness.v1.json --source anisotropic_qrm_a2_tricritical.vxl
python3 independent_verify.py
lean anisotropic_qrm_a2_tricritical.lean
```
