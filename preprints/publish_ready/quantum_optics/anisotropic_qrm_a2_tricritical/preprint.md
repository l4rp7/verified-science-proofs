# Exact Silver-Ratio Tricriticality, Branch-Merger Separation, and Lyapunov Stability in the Open Anisotropic Quantum Rabi Model with the TRK $A^2$ Term

**Author:** Shlok Bendkule (ORCID: [0009-0004-8376-4387](https://orcid.org/0009-0004-8376-4387))  
**Date:** December 31, 2026  
**Target Literature:** Jun-Ling Wang, Yi-Bo Liu, and Qing-Hu Chen, *Phys. Rev. A* **114**, 033707 (2026), DOI `10.1103/qscb-5mtc`, `arXiv:2601.09414v3`

## Abstract
Self-contained analytical derivation and three-stage machine-checked verification (Pure Lean 4 `v4.33.1`, 65-digit `mpmath.iv`/`Fraction`, and `vexil-kernel-1.2`) of the normal-phase stability boundaries, universal perfect-square tangency, exact silver-ratio tricritical point $\tau_{\mathrm{tri}} = 1 + \sqrt{2}$, strict 4-point anisotropy separation $1 < \tau_{\mathrm{tri}} < \tau_* = 2\sqrt{3}-1 < \tau_c^s < 3$, global stability at $\tau = \kappa = 3$, and three authentic $2\times 2$ integer Lyapunov stability pairs.

## Main Results
1. **Universal Perfect-Square Tangency:** $4\kappa^2(\tau-1)^2 Q_{\mathrm{np}}((g_c^{b,-})^2) = [\tilde{\gamma}(\tau-1)(2\kappa-(\tau+1)^2) + 2(\tau+1)(\kappa-\tau)]^2 \ge 0$ identically (`universal_perfect_square_tangency`).
2. **Exact Silver-Ratio Tricritical Point:** At $(\kappa=3, \tilde{\gamma}=1/2)$, $Q_{\mathrm{np}}((g_c^{b,-})^2) = (\tau+7)^2(\tau^2-2\tau-1)^2 / (144(\tau-1)^2)$, yielding $\tau_{\mathrm{tri}} = 1 + \sqrt{2} \approx 2.4142135624$, $\tilde{g}_{\mathrm{tri}} = \frac{1}{2}\sqrt{1+\sqrt{2}} \approx 0.7768869870$.
3. **Strict 4-Point Separation:** $1 < \tau_{\mathrm{tri}} < \tau_* < \tau_c^s \approx 2.6029823286 < 3$ (`strict_four_point_anisotropy_hierarchy`), with 2D Krawczyk contraction $\rho_K \approx 3.75\times 10^{-24}$.
4. **Global Stability & Lyapunov Pairs:** $4Q_{\mathrm{np}}(3, \tilde{g}) = 1 + 4(1-4\tilde{g}^2)^2 \ge 1 > 0$ (`global_np_stability_at_tau3`), plus exact $2\times 2$ integer Lyapunov pairs across low-coupling, re-entrant, and superradiant-free regimes.

---

## Appendix A: Machine-Verified Cryptographic Certificate Audit

<!-- BEGIN VEXIL-VERIFIED -->
## Verified Certificates & Kernel Audit

- **Kernel**: `vexil-kernel-1.2` (12 rules checked)
- **Witness SHA-256**: `71280adb088e3995c4f361f0a30315df7e2f3cc90dc153e9eb816f2ccdfd24d0`
- **Source Module AST SHA-256**: `aec31deca4cfb2132f32d7601b5bd77f632b66ccfe24a48c6aa7a2ad44cc9230`
- **External / Opaque Axioms (2)**: `ieee754_round_nearest_even`, `taylor_remainder_bound`
- **Lean 4 Formal Stage**: `anisotropic_qrm_a2_tricritical.lean` (10 theorems/lemmas, 0 `sorry`/`admit`, 0 custom axioms; SHA-256 `a10d85bb7c2a70d4f4f2f53ef13270a1a0a154a45ae58d2fef0246f2b1565141`)

| Step ID | Rule | Verified Certificate Summary |
| --- | --- | --- |
| `p_merge_at_kappa3_exact_sign` | `ExactLinearConservation` | Exact Int identity `p_merge_at_kappa3_exact_sign` verified: sum(c_i * q_i) = 0 (5 terms) |
| `det_jnp_reentrant_tau5_2_g2_exact` | `ExactLinearConservation` | Exact Int identity `det_jnp_reentrant_tau5_2_g2_exact` verified: sum(c_i * q_i) = 0 (3 terms) |
| `branch_merger_2d_krawczyk` | `KrawczykRootWitness` | n=2: K(X) strictly subset int(X) (max contraction ratio 3.9130e-6 < 1); unique nonlinear root x* in X certified |
| `cut_bistability_g_cb_krawczyk` | `KrawczykRootWitness` | n=1: K(X) strictly subset int(X) (max contraction ratio 5.0959e-7 < 1); unique nonlinear root x* in X certified |
| `cut_superradiant_g_cp_krawczyk` | `KrawczykRootWitness` | n=1: K(X) strictly subset int(X) (max contraction ratio 6.8834e-7 < 1); unique nonlinear root x* in X certified |
| `cut_reentrant_g_cm_krawczyk` | `KrawczykRootWitness` | n=1: K(X) strictly subset int(X) (max contraction ratio 1.0691e-6 < 1); unique nonlinear root x* in X certified |
| `lyapunov_P_np_low_tau5_2_g1_2` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_P_np_low_tau5_2_g1_2` (2x2, 0 float axioms): d1=229, d2=31265 > 0 |
| `lyapunov_Q_np_low_tau5_2_g1_2` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_Q_np_low_tau5_2_g1_2` (2x2, 0 float axioms): d1=2704, d2=7311616 > 0 |
| `lyapunov_P_np_reentrant_tau5_2_g2` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_P_np_reentrant_tau5_2_g2` (2x2, 0 float axioms): d1=1, d2=65 > 0 |
| `lyapunov_Q_np_reentrant_tau5_2_g2` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_Q_np_reentrant_tau5_2_g2` (2x2, 0 float axioms): d1=2, d2=4 > 0 |
| `lyapunov_P_np_above_tcs_tau3_g1` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_P_np_above_tcs_tau3_g1` (2x2, 0 float axioms): d1=1, d2=1 > 0 |
| `lyapunov_Q_np_above_tcs_tau3_g1` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_Q_np_above_tcs_tau3_g1` (2x2, 0 float axioms): d1=2, d2=4 > 0 |

## One-Command Independent Reproduction

```sh
vexil kernel-check anisotropic_qrm_a2_tricritical.witness.v1.json --source anisotropic_qrm_a2_tricritical.vxl
vexil preprint --check preprint.md --witness anisotropic_qrm_a2_tricritical.witness.v1.json --source anisotropic_qrm_a2_tricritical.vxl --lean anisotropic_qrm_a2_tricritical.lean
```
<!-- END VEXIL-VERIFIED -->
<!-- VEXIL-VERIFIED-SHA256: ed43114b1d8cb3c049944524000a8f4147e9bf2b5d9b88cb721ef332e82a5759 -->
