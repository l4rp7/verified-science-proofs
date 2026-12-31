# Open Anisotropic Quantum Rabi Model with the TRK A^2 Term: Silver-Ratio Tricritical Point, Branch-Merger Separation, and Lyapunov Stability

**Author**: Shlok Bendkule (ORCID: `0009-0004-8376-4387`)

> **Base Preprint Scaffold** — Expand the narrative sections below (manually or with an AI model) while leaving the `VEXIL-VERIFIED` block untouched, then confirm integrity with:
> `vexil preprint --check preprint.md --witness anisotropic_qrm_a2_tricritical.witness.v1.json`

## Abstract

Computer-assisted verification of **Open Anisotropic Quantum Rabi Model with the TRK A^2 Term: Silver-Ratio Tricritical Point, Branch-Merger Separation, and Lyapunov Stability** (12 rules checked by `vexil-kernel-1.2`). *(TODO: expand with main theorem, method, and significance.)*

## Introduction & Mathematical Formulation

*(TODO: Add governing equations, assumptions, notation, and domain motivation.)*

## Proof Strategy & Method

*(TODO: Explain the analytical reduction, interval bounds, and Lean 4 linkage.)*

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

## Limitations & What Is Not Claimed

Only the certificate steps above and any attached Lean 4 theorems are claimed. `vexil-kernel-1.2` is an independent pure-Rust outward-rounded checker, not itself formally verified in Lean 4. Independent reproduction is invited.
