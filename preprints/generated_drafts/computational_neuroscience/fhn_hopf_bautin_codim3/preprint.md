# Complete Hopf Criticality, Universal Non-Degenerate Bautin Curve, and Codimension-3 Z2-DZ Organizing Center in the FitzHugh-Nagumo Model

**Author**: Shlok Bendkule (ORCID: `0009-0004-8376-4387`)

> **Base Preprint Scaffold** — Expand the narrative sections below (manually or with an AI model) while leaving the `VEXIL-VERIFIED` block untouched, then confirm integrity with:
> `vexil preprint --check preprint.md --witness fhn_hopf_bautin_codim3.witness.v1.json`

## Abstract

Computer-assisted verification of **Complete Hopf Criticality, Universal Non-Degenerate Bautin Curve, and Codimension-3 Z2-DZ Organizing Center in the FitzHugh-Nagumo Model** (12 rules checked by `vexil-kernel-1.2`). *(TODO: expand with main theorem, method, and significance.)*

## Introduction & Mathematical Formulation

*(TODO: Add governing equations, assumptions, notation, and domain motivation.)*

## Proof Strategy & Method

*(TODO: Explain the analytical reduction, interval bounds, and Lean 4 linkage.)*

<!-- BEGIN VEXIL-VERIFIED -->
## Verified Certificates & Kernel Audit

- **Kernel**: `vexil-kernel-1.2` (12 rules checked)
- **Witness SHA-256**: `8daff6449af7255948a789e74bd751d9a3eb41362d7fce3334ca956c660e854b`
- **Source Module AST SHA-256**: `4c9b9a11e1a886e0aea118e1a85a6b3bde05e991a4f8ad2de2cb35dd764a1b87`
- **External / Opaque Axioms (2)**: `ieee754_round_nearest_even`, `taylor_remainder_bound`
- **Lean 4 Formal Stage**: `fhn_hopf_bautin_codim3.lean` (14 theorems/lemmas, 0 `sorry`/`admit`, 0 custom axioms; SHA-256 `529f249040d5e18e35590a286410ec2c7dc776fc6f119e4f81fdbe3797e72d44`)

| Step ID | Rule | Verified Certificate Summary |
| --- | --- | --- |
| `codim3_dz_trace_zero_exact` | `ExactLinearConservation` | Exact Int identity `codim3_dz_trace_zero_exact` verified: sum(c_i * q_i) = 0 (2 terms) |
| `bautin_b3_4_l1_zero_exact` | `ExactLinearConservation` | Exact Int identity `bautin_b3_4_l1_zero_exact` verified: sum(c_i * q_i) = 0 (2 terms) |
| `bautin_b3_4_l2_five_term_collapse_exact` | `ExactLinearConservation` | Exact Int identity `bautin_b3_4_l2_five_term_collapse_exact` verified: sum(c_i * q_i) = 0 (6 terms) |
| `bautin_b3_4_3d_krawczyk` | `KrawczykRootWitness` | n=3: K(X) strictly subset int(X) (max contraction ratio 1.7764e-7 < 1); unique nonlinear root x* in X certified |
| `case_c_resting_eq_a1_b3_4_2d_krawczyk` | `KrawczykRootWitness` | n=2: K(X) strictly subset int(X) (max contraction ratio 1.6653e-7 < 1); unique nonlinear root x* in X certified |
| `case_a_e23_hopf_c3_2_1d_krawczyk` | `KrawczykRootWitness` | n=1: K(X) strictly subset int(X) (max contraction ratio 7.7716e-8 < 1); unique nonlinear root x* in X certified |
| `lyapunov_P_caseA_origin_b1_2_c1_2` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_P_caseA_origin_b1_2_c1_2` (2x2, 0 float axioms): d1=11, d2=13 > 0 |
| `lyapunov_Q_caseA_origin_b1_2_c1_2` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_Q_caseA_origin_b1_2_c1_2` (2x2, 0 float axioms): d1=2, d2=4 > 0 |
| `lyapunov_P_caseC_supercritical_c1` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_P_caseC_supercritical_c1` (2x2, 0 float axioms): d1=59, d2=3708 > 0 |
| `lyapunov_Q_caseC_supercritical_c1` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_Q_caseC_supercritical_c1` (2x2, 0 float axioms): d1=100327577730662, d2=10082012888758136895648352871 > 0 |
| `lyapunov_P_caseC_subcritical_c3_2` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_P_caseC_subcritical_c3_2` (2x2, 0 float axioms): d1=38, d2=3530 > 0 |
| `lyapunov_Q_caseC_subcritical_c3_2` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_Q_caseC_subcritical_c3_2` (2x2, 0 float axioms): d1=600339518370956, d2=356541137125369250243340703356 > 0 |

## One-Command Independent Reproduction

```sh
vexil kernel-check fhn_hopf_bautin_codim3.witness.v1.json --source fhn_hopf_bautin_codim3.vxl
vexil preprint --check preprint.md --witness fhn_hopf_bautin_codim3.witness.v1.json --source fhn_hopf_bautin_codim3.vxl --lean fhn_hopf_bautin_codim3.lean
```
<!-- END VEXIL-VERIFIED -->
<!-- VEXIL-VERIFIED-SHA256: fbc01995cb147fd70039f75cd81701921b2c73996f9b8904d7975b40dc83138b -->

## Limitations & What Is Not Claimed

Only the certificate steps above and any attached Lean 4 theorems are claimed. `vexil-kernel-1.2` is an independent pure-Rust outward-rounded checker, not itself formally verified in Lean 4. Independent reproduction is invited.
