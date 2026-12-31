# Certified Codimension-3 Hopf, Codimension-2 Bautin, Codimension-2 Bogdanov-Takens, and Lyapunov Stability in the Cubic Psychological-Incidence SIRS Epidemic Model (arXiv:2508.03206v2)

**Author**: Shlok Bendkule (ORCID: `0009-0004-8376-4387`)

> **Base Preprint Scaffold** — Expand the narrative sections below (manually or with an AI model) while leaving the `VEXIL-VERIFIED` block untouched, then confirm integrity with:
> `vexil preprint --check preprint.md --witness sirs_cubic_codim3_hopf.witness.v1.json`

## Abstract

Computer-assisted verification of **Certified Codimension-3 Hopf, Codimension-2 Bautin, Codimension-2 Bogdanov-Takens, and Lyapunov Stability in the Cubic Psychological-Incidence SIRS Epidemic Model (arXiv:2508.03206v2)** (11 rules checked by `vexil-kernel-1.2`). *(TODO: expand with main theorem, method, and significance.)*

## Introduction & Mathematical Formulation

*(TODO: Add governing equations, assumptions, notation, and domain motivation.)*

## Proof Strategy & Method

*(TODO: Explain the analytical reduction, interval bounds, and Lean 4 linkage.)*

<!-- BEGIN VEXIL-VERIFIED -->
## Verified Certificates & Kernel Audit

- **Kernel**: `vexil-kernel-1.2` (11 rules checked)
- **Witness SHA-256**: `bc68f84806672cb74dec2df68d508534474d919a1791ce2968895fa18bb4aa1c`
- **Source Module AST SHA-256**: `586b49224e695aebe4713b2a9b4a6512b272f68b3e578a7b5942dbb531ca69ab`
- **External / Opaque Axioms (2)**: `ieee754_round_nearest_even`, `taylor_remainder_bound`
- **Lean 4 Formal Stage**: `sirs_cubic_codim3_hopf.lean` (17 theorems/lemmas, 0 `sorry`/`admit`, 0 custom axioms; SHA-256 `c1acafe53c3fdaa80a462bb292cc0ae650a1aa6638cd069b68d9b7a844e0ae40`)

| Step ID | Rule | Verified Certificate Summary |
| --- | --- | --- |
| `sirs_stable_eq_pos_a_balance` | `ExactLinearConservation` | Exact Int identity `sirs_stable_eq_pos_a_balance` verified: sum(c_i * q_i) = 0 (5 terms) |
| `sirs_stable_eq_neg_a_balance` | `ExactLinearConservation` | Exact Int identity `sirs_stable_eq_neg_a_balance` verified: sum(c_i * q_i) = 0 (5 terms) |
| `fig7_bt_3d` | `KrawczykRootWitness` | n=3: K(X) strictly subset int(X) (max contraction ratio 2.8866e-7 < 1); unique nonlinear root x* in X certified |
| `ex537_hopf_2d` | `KrawczykRootWitness` | n=2: K(X) strictly subset int(X) (max contraction ratio 4.5519e-7 < 1); unique nonlinear root x* in X certified |
| `ex537_eq1_saddle` | `KrawczykRootWitness` | n=1: K(X) strictly subset int(X) (max contraction ratio 3.9690e-7 < 1); unique nonlinear root x* in X certified |
| `ex538_hopf_2d` | `KrawczykRootWitness` | n=2: K(X) strictly subset int(X) (max contraction ratio 1.2768e-6 < 1); unique nonlinear root x* in X certified |
| `ex538_eq1_saddle` | `KrawczykRootWitness` | n=1: K(X) strictly subset int(X) (max contraction ratio 1.6098e-7 < 1); unique nonlinear root x* in X certified |
| `lyapunov_P_stable_pos_a` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_P_stable_pos_a` (2x2, 0 float axioms): d1=3900, d2=1268700 > 0 |
| `lyapunov_Q_stable_pos_a` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_Q_stable_pos_a` (2x2, 0 float axioms): d1=37800, d2=1428840000 > 0 |
| `lyapunov_P_stable_neg_a` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_P_stable_neg_a` (2x2, 0 float axioms): d1=2457, d2=1289952 > 0 |
| `lyapunov_Q_stable_neg_a` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_Q_stable_neg_a` (2x2, 0 float axioms): d1=50976, d2=2598552576 > 0 |

## One-Command Independent Reproduction

```sh
vexil kernel-check sirs_cubic_codim3_hopf.witness.v1.json --source sirs_cubic_codim3_hopf.vxl
vexil preprint --check preprint.md --witness sirs_cubic_codim3_hopf.witness.v1.json --source sirs_cubic_codim3_hopf.vxl --lean sirs_cubic_codim3_hopf.lean
```
<!-- END VEXIL-VERIFIED -->
<!-- VEXIL-VERIFIED-SHA256: 5ab85b18992376a731387514f71a6bd8bcdc711125d209491134e933ffeebc1b -->

## Limitations & What Is Not Claimed

Only the certificate steps above and any attached Lean 4 theorems are claimed. `vexil-kernel-1.2` is an independent pure-Rust outward-rounded checker, not itself formally verified in Lean 4. Independent reproduction is invited.
