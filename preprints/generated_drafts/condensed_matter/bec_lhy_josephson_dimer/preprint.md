# 2D BEC LHY Josephson Dimer: Exact Fold-of-Pitchfork & Codimension-2 Tricritical Boundaries, Certified Saddle-Node Correction, and Hamiltonian Hessian Stability

**Author**: Shlok Bendkule (ORCID: `0009-0004-8376-4387`)

> **Base Preprint Scaffold** — Expand the narrative sections below (manually or with an AI model) while leaving the `VEXIL-VERIFIED` block untouched, then confirm integrity with:
> `vexil preprint --check preprint.md --witness bec_lhy_josephson_dimer.witness.v1.json`

## Abstract

Computer-assisted verification of **2D BEC LHY Josephson Dimer: Exact Fold-of-Pitchfork & Codimension-2 Tricritical Boundaries, Certified Saddle-Node Correction, and Hamiltonian Hessian Stability** (13 rules checked by `vexil-kernel-1.2`). *(TODO: expand with main theorem, method, and significance.)*

## Introduction & Mathematical Formulation

*(TODO: Add governing equations, assumptions, notation, and domain motivation.)*

## Proof Strategy & Method

*(TODO: Explain the analytical reduction, interval bounds, and Lean 4 linkage.)*

<!-- BEGIN VEXIL-VERIFIED -->
## Verified Certificates & Kernel Audit

- **Kernel**: `vexil-kernel-1.2` (13 rules checked)
- **Witness SHA-256**: `46185cf9fd2d0ced7052b53de21f8a13961407b9466bb2ad249f43f7d2bc1dd0`
- **Source Module AST SHA-256**: `8d30fc5fdb6a7229953a84b08e6a56a1a21a30574c9acc0c1fb4de87db325811`
- **External / Opaque Axioms (2)**: `ieee754_round_nearest_even`, `taylor_remainder_bound`
- **Lean 4 Formal Stage**: `bec_lhy_josephson_dimer.lean` (16 theorems/lemmas, 0 `sorry`/`admit`, 0 custom axioms; SHA-256 `614aab0778163c97eabc1091c421acde91002fc393851b32c4c7bf4b445b310c`)

| Step ID | Rule | Verified Certificate Summary |
| --- | --- | --- |
| `fold_of_pitchfork_exact` | `ExactLinearConservation` | Exact Int identity `fold_of_pitchfork_exact` verified: sum(c_i * q_i) = 0 (3 terms) |
| `tricritical_alpha_zero_exact` | `ExactLinearConservation` | Exact Int identity `tricritical_alpha_zero_exact` verified: sum(c_i * q_i) = 0 (3 terms) |
| `tricritical_beta_zero_exact` | `ExactLinearConservation` | Exact Int identity `tricritical_beta_zero_exact` verified: sum(c_i * q_i) = 0 (2 terms) |
| `krawczyk_nb1_zero_phase_1d` | `KrawczykRootWitness` | n=1: K(X) strictly subset int(X) (max contraction ratio 7.6328e-8 < 1); unique nonlinear root x* in X certified |
| `krawczyk_nb2_zero_phase_1d` | `KrawczykRootWitness` | n=1: K(X) strictly subset int(X) (max contraction ratio 6.6613e-7 < 1); unique nonlinear root x* in X certified |
| `krawczyk_nb_pi_phase_1d` | `KrawczykRootWitness` | n=1: K(X) strictly subset int(X) (max contraction ratio 6.6613e-7 < 1); unique nonlinear root x* in X certified |
| `krawczyk_saddle_node_2d` | `KrawczykRootWitness` | n=2: K(X) strictly subset int(X) (max contraction ratio 5.9952e-6 < 1); unique nonlinear root x* in X certified |
| `krawczyk_hyst_outer_center_1d` | `KrawczykRootWitness` | n=1: K(X) strictly subset int(X) (max contraction ratio 4.3854e-6 < 1); unique nonlinear root x* in X certified |
| `krawczyk_hyst_inner_saddle_1d` | `KrawczykRootWitness` | n=1: K(X) strictly subset int(X) (max contraction ratio 4.2771e-5 < 1); unique nonlinear root x* in X certified |
| `krawczyk_pi_broken_center_1d` | `KrawczykRootWitness` | n=1: K(X) strictly subset int(X) (max contraction ratio 7.7716e-6 < 1); unique nonlinear root x* in X certified |
| `hessian_negH_zero_pre_exact` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `hessian_negH_zero_pre_exact` (2x2, 0 float axioms): d1=3, d2=60 > 0 |
| `hessian_negH_zero_post_exact` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `hessian_negH_zero_post_exact` (2x2, 0 float axioms): d1=1, d2=1 > 0 |
| `hessian_posH_pi_pre_exact` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `hessian_posH_pi_pre_exact` (2x2, 0 float axioms): d1=29, d2=116 > 0 |

## One-Command Independent Reproduction

```sh
vexil kernel-check bec_lhy_josephson_dimer.witness.v1.json --source bec_lhy_josephson_dimer.vxl
vexil preprint --check <preprint.md> --witness bec_lhy_josephson_dimer.witness.v1.json --source bec_lhy_josephson_dimer.vxl --lean bec_lhy_josephson_dimer.lean
```
<!-- END VEXIL-VERIFIED -->
<!-- VEXIL-VERIFIED-SHA256: 2bf43cbf76bf652227cbb77e40c4d34ba260c3b56b6b19e5dcc14b3a128a037a -->

## Limitations & What Is Not Claimed

Only the certificate steps above and any attached Lean 4 theorems are claimed. `vexil-kernel-1.2` is an independent pure-Rust outward-rounded checker, not itself formally verified in Lean 4. Independent reproduction is invited.
