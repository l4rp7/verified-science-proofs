# Albouy-Cabral-Santos Problem 14: Certified 1+6, 1+7, 1+8 Coorbital Central Configurations & Reduced Hessian Classification

**Author**: Shlok Bendkule (ORCID: `0009-0004-8376-4387`)

> **Base Preprint Scaffold** — Expand the narrative sections below (manually or with an AI model) while leaving the `VEXIL-VERIFIED` block untouched, then confirm integrity with:
> `vexil preprint --check preprint.md --witness coorbital_1plusN_problem14.witness.v1.json`

## Abstract

Computer-assisted verification of **Albouy-Cabral-Santos Problem 14: Certified 1+6, 1+7, 1+8 Coorbital Central Configurations & Reduced Hessian Classification** (19 rules checked by `vexil-kernel-1.2`). *(TODO: expand with main theorem, method, and significance.)*

## Introduction & Mathematical Formulation

*(TODO: Add governing equations, assumptions, notation, and domain motivation.)*

## Proof Strategy & Method

*(TODO: Explain the analytical reduction, interval bounds, and Lean 4 linkage.)*

<!-- BEGIN VEXIL-VERIFIED -->
## Verified Certificates & Kernel Audit

- **Kernel**: `vexil-kernel-1.2` (19 rules checked)
- **Witness SHA-256**: `9d676fea60c7e068215160a37a6eb39698fda12f14525d180c4b67bce211fac5`
- **Source Module AST SHA-256**: `c5234a854269ecef97944c1f03fa83276788c89ea60baec382966bad7c58cc4e`
- **External / Opaque Axioms (2)**: `ieee754_round_nearest_even`, `taylor_remainder_bound`
- **Lean 4 Formal Stage**: `coorbital_1plusN_problem14.lean` (23 theorems/lemmas, 0 `sorry`/`admit`, 0 custom axioms; SHA-256 `054458806d71a76ccdc4b7db7b9c0b95f3fdcbf9513b1ef1ea9cdea657893d15`)

| Step ID | Rule | Verified Certificate Summary |
| --- | --- | --- |
| `coorbital_rotational_torque_conservation` | `ExactLinearConservation` | Exact Int identity `pairwise_antisymmetric_torque_sum` verified: sum(c_i * q_i) = 0 (2 terms) |
| `n6_typeIa_nonreg_6A_krawczyk` | `KrawczykRootWitness` | n=3: K(X) strictly subset int(X) (max contraction ratio 2.8311e-6 < 1); unique nonlinear root x* in X certified |
| `n6_typeIa_nonreg_6A_neg_hess_sylvester_psd` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `n6_typeIa_nonreg_6A_neg_hess_psd_x10000` (3x3, 0 float axioms): d1=175227, d2=60883273181, d3=51528437479496881 > 0 |
| `n6_typeII_nonreg_6B_krawczyk` | `KrawczykRootWitness` | n=2: K(X) strictly subset int(X) (max contraction ratio 3.4084e-6 < 1); unique nonlinear root x* in X certified |
| `n6_typeII_nonreg_6B_neg_hess_sylvester_psd` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `n6_typeII_nonreg_6B_neg_hess_psd_x10000` (2x2, 0 float axioms): d1=226906, d2=5511468881 > 0 |
| `n6_regular_6A_krawczyk` | `KrawczykRootWitness` | n=3: K(X) strictly subset int(X) (max contraction ratio 1.3889e-5 < 1); unique nonlinear root x* in X certified |
| `n7_typeIa_nonreg_7A_krawczyk` | `KrawczykRootWitness` | n=3: K(X) strictly subset int(X) (max contraction ratio 3.6304e-6 < 1); unique nonlinear root x* in X certified |
| `n7_typeIa_nonreg_7A_neg_hess_sylvester_psd` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `n7_typeIa_nonreg_7A_neg_hess_psd_x10000` (3x3, 0 float axioms): d1=953692, d2=454687500191, d3=38511241402753400 > 0 |
| `n7_typeIb_nonreg_7A_krawczyk` | `KrawczykRootWitness` | n=3: K(X) strictly subset int(X) (max contraction ratio 1.3993e-4 < 1); unique nonlinear root x* in X certified |
| `n7_typeIIIb_nonreg_7A_krawczyk` | `KrawczykRootWitness` | n=3: K(X) strictly subset int(X) (max contraction ratio 2.2625e-4 < 1); unique nonlinear root x* in X certified |
| `n7_typeII_nonreg_7A_krawczyk` | `KrawczykRootWitness` | n=3: K(X) strictly subset int(X) (max contraction ratio 8.5343e-5 < 1); unique nonlinear root x* in X certified |
| `n7_typeII_nonreg_7A_neg_hess_sylvester_psd` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `n7_typeII_nonreg_7A_neg_hess_psd_x10000` (3x3, 0 float axioms): d1=66378, d2=3145098345, d3=121597794911245 > 0 |
| `n7_regular_7A_krawczyk` | `KrawczykRootWitness` | n=3: K(X) strictly subset int(X) (max contraction ratio 3.1146e-4 < 1); unique nonlinear root x* in X certified |
| `n7_regular_7A_neg_hess_sylvester_psd` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `n7_regular_7A_neg_hess_psd_x10000` (3x3, 0 float axioms): d1=113908, d2=4017074640, d3=10370242832208 > 0 |
| `n8_typeIb_nonreg_8A_krawczyk` | `KrawczykRootWitness` | n=4: K(X) strictly subset int(X) (max contraction ratio 1.4788e-5 < 1); unique nonlinear root x* in X certified |
| `n8_typeIa_nonreg_8A_krawczyk` | `KrawczykRootWitness` | n=4: K(X) strictly subset int(X) (max contraction ratio 9.3814e-6 < 1); unique nonlinear root x* in X certified |
| `n8_typeIa_nonreg_8A_neg_hess_sylvester_psd` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `n8_typeIa_nonreg_8A_neg_hess_psd_x10000` (4x4, 0 float axioms): d1=165207, d2=58212457211, d3=28812603374603136, d4=35574375045996045386109 > 0 |
| `n8_regular_8A_krawczyk` | `KrawczykRootWitness` | n=4: K(X) strictly subset int(X) (max contraction ratio 1.9684e-5 < 1); unique nonlinear root x* in X certified |
| `n8_regular_8A_neg_hess_sylvester_psd` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `n8_regular_8A_neg_hess_psd_x10000` (4x4, 0 float axioms): d1=273175, d2=37869726775, d3=2219589965547244, d4=162734628831398290920 > 0 |

## One-Command Independent Reproduction

```sh
vexil kernel-check coorbital_1plusN_problem14.witness.v1.json --source coorbital_1plusN_problem14.vxl
vexil preprint --check preprint.md --witness coorbital_1plusN_problem14.witness.v1.json --source coorbital_1plusN_problem14.vxl --lean coorbital_1plusN_problem14.lean
```
<!-- END VEXIL-VERIFIED -->
<!-- VEXIL-VERIFIED-SHA256: ff7d33402316c01780a8c82fc53a075cf6e703d8ca37ad06e81e9763770d7908 -->

## Limitations & What Is Not Claimed

Only the certificate steps above and any attached Lean 4 theorems are claimed. `vexil-kernel-1.2` is an independent pure-Rust outward-rounded checker, not itself formally verified in Lean 4. Independent reproduction is invited.
