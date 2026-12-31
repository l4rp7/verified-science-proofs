# Certified Finite-q 3D Hopf-Bautin Bifurcation Surface and Second Lyapunov Coefficient in the Cubic Saltzman-Maasch Paleoclimate Model (arXiv:2508.15206v2)

**Author**: Shlok Bendkule (ORCID: `0009-0004-8376-4387`)

> **Base Preprint Scaffold** — Expand the narrative sections below (manually or with an AI model) while leaving the `VEXIL-VERIFIED` block untouched, then confirm integrity with:
> `vexil preprint --check preprint.md --witness saltzman_maasch_3d_bautin.witness.v1.json`

## Abstract

Computer-assisted verification of **Certified Finite-q 3D Hopf-Bautin Bifurcation Surface and Second Lyapunov Coefficient in the Cubic Saltzman-Maasch Paleoclimate Model (arXiv:2508.15206v2)** (10 rules checked by `vexil-kernel-1.2`). *(TODO: expand with main theorem, method, and significance.)*

## Introduction & Mathematical Formulation

*(TODO: Add governing equations, assumptions, notation, and domain motivation.)*

## Proof Strategy & Method

*(TODO: Explain the analytical reduction, interval bounds, and Lean 4 linkage.)*

<!-- BEGIN VEXIL-VERIFIED -->
## Verified Certificates & Kernel Audit

- **Kernel**: `vexil-kernel-1.2` (10 rules checked)
- **Witness SHA-256**: `875822eac9deda77829aff915fcf096a7b8a07969606ac04422a7981e2b18100`
- **Source Module AST SHA-256**: `62ad298fd7acde73b79f37e17d0e7b6e6dcf62f5ed02d6c5392a731b757590bc`
- **External / Opaque Axioms (2)**: `ieee754_round_nearest_even`, `taylor_remainder_bound`
- **Lean 4 Formal Stage**: `saltzman_maasch_3d_bautin.lean` (17 theorems/lemmas, 0 `sorry`/`admit`, 0 custom axioms; SHA-256 `d95274932e04c501e1350470b36a0303c460f83c90d62e65b8052d9b7e328dec`)

| Step ID | Rule | Verified Certificate Summary |
| --- | --- | --- |
| `singular_limit_bautin_identity` | `ExactLinearConservation` | Exact Int identity `singular_limit_bautin_identity` verified: sum(c_i * q_i) = 0 (3 terms) |
| `bautin_3d_triple_q1` | `KrawczykRootWitness` | n=3: K(X) strictly subset int(X) (max contraction ratio 2.5535e-7 < 1); unique nonlinear root x* in X certified |
| `bautin_3d_triple_q2` | `KrawczykRootWitness` | n=3: K(X) strictly subset int(X) (max contraction ratio 1.9984e-7 < 1); unique nonlinear root x* in X certified |
| `bautin_3d_triple_q5` | `KrawczykRootWitness` | n=3: K(X) strictly subset int(X) (max contraction ratio 1.8874e-7 < 1); unique nonlinear root x* in X certified |
| `bautin_3d_triple_q10` | `KrawczykRootWitness` | n=3: K(X) strictly subset int(X) (max contraction ratio 2.1094e-7 < 1); unique nonlinear root x* in X certified |
| `bautin_3d_triple_q50` | `KrawczykRootWitness` | n=3: K(X) strictly subset int(X) (max contraction ratio 2.3315e-7 < 1); unique nonlinear root x* in X certified |
| `lyapunov_P_stable_q1_r025` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_P_stable_q1_r025` (3x3, 0 float axioms): d1=2075, d2=7505000, d3=385875000 > 0 |
| `lyapunov_Q_stable_q1_r025` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_Q_stable_q1_r025` (3x3, 0 float axioms): d1=400, d2=160000, d3=64000000 > 0 |
| `lyapunov_P_stable_q10_r080` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_P_stable_q10_r080` (3x3, 0 float axioms): d1=13668, d2=71221916, d3=704656144 > 0 |
| `lyapunov_Q_stable_q10_r080` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_Q_stable_q10_r080` (3x3, 0 float axioms): d1=1960, d2=3935280, d3=7790401760 > 0 |

## One-Command Independent Reproduction

```sh
vexil kernel-check saltzman_maasch_3d_bautin.witness.v1.json --source saltzman_maasch_3d_bautin.vxl
vexil preprint --check preprint.md --witness saltzman_maasch_3d_bautin.witness.v1.json --source saltzman_maasch_3d_bautin.vxl --lean saltzman_maasch_3d_bautin.lean
```
<!-- END VEXIL-VERIFIED -->
<!-- VEXIL-VERIFIED-SHA256: bdc0ff5904e470b0e85c7180e678e94af2eb07695bc4580316a51db38a98d97b -->

## Limitations & What Is Not Claimed

Only the certificate steps above and any attached Lean 4 theorems are claimed. `vexil-kernel-1.2` is an independent pure-Rust outward-rounded checker, not itself formally verified in Lean 4. Independent reproduction is invited.
