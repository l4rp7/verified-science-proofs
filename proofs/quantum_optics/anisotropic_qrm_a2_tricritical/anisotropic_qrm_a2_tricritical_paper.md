# Verified Scientific Proof Appendix: Open Anisotropic Quantum Rabi Model with TRK A^2 Term: Silver-Ratio Tricritical Point, Branch-Merger Separation, and Lyapunov Stability

- **Source Module**: `anisotropic_qrm_a2_tricritical.vxl` (`module_sha256`: `aec31deca4cfb2132f32d7601b5bd77f632b66ccfe24a48c6aa7a2ad44cc9230`)
- **Proof Witness**: `anisotropic_qrm_a2_tricritical.witness.v1.json` (`witness_sha256`: `71280adb088e3995c4f361f0a30315df7e2f3cc90dc153e9eb816f2ccdfd24d0`)
- **Independent Checker**: `vexil-kernel-1.2` (zero-dependency De Bruijn kernel)

## 1. Formal Model & Contracts

- **Runtime-Guarded C-ABI Kernels**: `q_np`, `p_merge`, `p_bistab_cut`, `p_qnp_cut`, `main`

## 2. Kernel-Checked Proof Derivation

| Step | Tier | Rule | Kernel-Verified Claim & Residual |
| --- | --- | --- | --- |
| `p_merge_at_kappa3_exact_sign` | Kernel-Proved (Exact `i128`) | `ExactLinearConservation` | Exact Int identity `p_merge_at_kappa3_exact_sign` verified: sum(c_i * q_i) = 0 (5 terms) |
| `det_jnp_reentrant_tau5_2_g2_exact` | Kernel-Proved (Exact `i128`) | `ExactLinearConservation` | Exact Int identity `det_jnp_reentrant_tau5_2_g2_exact` verified: sum(c_i * q_i) = 0 (3 terms) |
| `branch_merger_2d_krawczyk` | Certified-Nonlinear-Root (Outward Krawczyk) | `KrawczykRootWitness` | n=2: K(X) strictly subset int(X) (max contraction ratio 3.9130e-6 < 1); unique nonlinear root x* in X certified |
| `cut_bistability_g_cb_krawczyk` | Certified-Nonlinear-Root (Outward Krawczyk) | `KrawczykRootWitness` | n=1: K(X) strictly subset int(X) (max contraction ratio 5.0959e-7 < 1); unique nonlinear root x* in X certified |
| `cut_superradiant_g_cp_krawczyk` | Certified-Nonlinear-Root (Outward Krawczyk) | `KrawczykRootWitness` | n=1: K(X) strictly subset int(X) (max contraction ratio 6.8834e-7 < 1); unique nonlinear root x* in X certified |
| `cut_reentrant_g_cm_krawczyk` | Certified-Nonlinear-Root (Outward Krawczyk) | `KrawczykRootWitness` | n=1: K(X) strictly subset int(X) (max contraction ratio 1.0691e-6 < 1); unique nonlinear root x* in X certified |
| `lyapunov_P_np_low_tau5_2_g1_2` | Kernel-Proved (Exact `i128`, 0 float axioms) | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_P_np_low_tau5_2_g1_2` (2x2, 0 float axioms): d1=229, d2=31265 > 0 |
| `lyapunov_Q_np_low_tau5_2_g1_2` | Kernel-Proved (Exact `i128`, 0 float axioms) | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_Q_np_low_tau5_2_g1_2` (2x2, 0 float axioms): d1=2704, d2=7311616 > 0 |
| `lyapunov_P_np_reentrant_tau5_2_g2` | Kernel-Proved (Exact `i128`, 0 float axioms) | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_P_np_reentrant_tau5_2_g2` (2x2, 0 float axioms): d1=1, d2=65 > 0 |
| `lyapunov_Q_np_reentrant_tau5_2_g2` | Kernel-Proved (Exact `i128`, 0 float axioms) | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_Q_np_reentrant_tau5_2_g2` (2x2, 0 float axioms): d1=2, d2=4 > 0 |
| `lyapunov_P_np_above_tcs_tau3_g1` | Kernel-Proved (Exact `i128`, 0 float axioms) | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_P_np_above_tcs_tau3_g1` (2x2, 0 float axioms): d1=1, d2=1 > 0 |
| `lyapunov_Q_np_above_tcs_tau3_g1` | Kernel-Proved (Exact `i128`, 0 float axioms) | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_Q_np_above_tcs_tau3_g1` (2x2, 0 float axioms): d1=2, d2=4 > 0 |

## 3. Trust Boundary (`#print axioms` Equivalent)

| Axiom / Assumption | Classification |
| --- | --- |
| `ieee754_round_nearest_even` | Certified-Inner-Regime Mathematical Axiom |
| `taylor_remainder_bound` | Certified-Inner-Regime Mathematical Axiom |

## 4. Independent Replay Command

```bash
vexil kernel-check anisotropic_qrm_a2_tricritical.witness.v1.json --source anisotropic_qrm_a2_tricritical.vxl
```
