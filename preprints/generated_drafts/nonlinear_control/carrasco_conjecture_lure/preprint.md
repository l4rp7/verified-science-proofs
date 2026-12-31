# Exact Algebraic, Interpolation, Spectral, Routh-Hurwitz, and Integer Lyapunov Certificates for the Continuous-Time Carrasco Conjecture Counterexample (arXiv:2612.40107v1)

**Author**: Shlok Bendkule (ORCID: `0009-0004-8376-4387`)

> **Base Preprint Scaffold** — Expand the narrative sections below (manually or with an AI model) while leaving the `VEXIL-VERIFIED` block untouched, then confirm integrity with:
> `vexil preprint --check preprint.md --witness carrasco_conjecture_lure.witness.v1.json`

## Abstract

Computer-assisted verification of **Exact Algebraic, Interpolation, Spectral, Routh-Hurwitz, and Integer Lyapunov Certificates for the Continuous-Time Carrasco Conjecture Counterexample (arXiv:2612.40107v1)** (15 rules checked by `vexil-kernel-1.2`). *(TODO: expand with main theorem, method, and significance.)*

## Introduction & Mathematical Formulation

*(TODO: Add governing equations, assumptions, notation, and domain motivation.)*

## Proof Strategy & Method

*(TODO: Explain the analytical reduction, interval bounds, and Lean 4 linkage.)*

<!-- BEGIN VEXIL-VERIFIED -->
## Verified Certificates & Kernel Audit

- **Kernel**: `vexil-kernel-1.2` (15 rules checked)
- **Witness SHA-256**: `c714780efe1cfa43831fa874c6a6dd8dd5e07ccb7cec6ddd9a91eb8e362b34d8`
- **Source Module AST SHA-256**: `25f0b443b0278c590e7e6a42a94b0cb805d78c63a8cd8210b85c766bce648328`
- **External / Opaque Axioms (2)**: `ieee754_round_nearest_even`, `taylor_remainder_bound`
- **Lean 4 Formal Stage**: `carrasco_conjecture_lure.lean` (15 theorems/lemmas, 0 `sorry`/`admit`, 0 custom axioms; SHA-256 `7853c33ee35d187bc3fed68bf90b4cf1e1956ab8c7defc5cb31d3c413c7c24a0`)

| Step ID | Rule | Verified Certificate Summary |
| --- | --- | --- |
| `table1_eq14_a4_scale_conservation` | `ExactLinearConservation` | Exact Int identity `table1_eq14_a4_scale_conservation` verified: sum(c_i * q_i) = 0 (3 terms) |
| `table1_interpolation_Pi_real_balance` | `ExactLinearConservation` | Exact Int identity `table1_interpolation_Pi_real_balance` verified: sum(c_i * q_i) = 0 (3 terms) |
| `table1_nyquist_sign_check` | `ExactLinearConservation` | Exact Int identity `table1_nyquist_sign_check` verified: sum(c_i * q_i) = 0 (3 terms) |
| `cl_pole_k0_w1` | `KrawczykRootWitness` | n=2: K(X) strictly subset int(X) (max contraction ratio 1.4433e-4 < 1); unique nonlinear root x* in X certified |
| `cl_pole_k0_w3` | `KrawczykRootWitness` | n=2: K(X) strictly subset int(X) (max contraction ratio 4.2188e-4 < 1); unique nonlinear root x* in X certified |
| `cl_pole_k1_w1` | `KrawczykRootWitness` | n=2: K(X) strictly subset int(X) (max contraction ratio 8.8818e-5 < 1); unique nonlinear root x* in X certified |
| `cl_pole_k1_w3` | `KrawczykRootWitness` | n=2: K(X) strictly subset int(X) (max contraction ratio 3.9968e-4 < 1); unique nonlinear root x* in X certified |
| `cl_pole_kbar_w1` | `KrawczykRootWitness` | n=2: K(X) strictly subset int(X) (max contraction ratio 7.7716e-5 < 1); unique nonlinear root x* in X certified |
| `cl_pole_kbar_w3` | `KrawczykRootWitness` | n=2: K(X) strictly subset int(X) (max contraction ratio 3.7748e-4 < 1); unique nonlinear root x* in X certified |
| `lyapunov_P_4x4_k0` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_P_4x4_k0` (4x4, 0 float axioms): d1=3575003903, d2=4637577423910628065, d3=2659308540487601700083604863, d4=466944672015649641453014932152379425 > 0 |
| `lyapunov_P_4x4_k1` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_P_4x4_k1` (4x4, 0 float axioms): d1=1787496909, d2=1159389290706508886, d3=332412545415480185732844650, d4=29183986846656218601113758180135106 > 0 |
| `lyapunov_P_4x4_kbar` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_P_4x4_kbar` (4x4, 0 float axioms): d1=1787487960, d2=1159377682317604031, d3=332407552516995342275849309, d4=29183402335446006352399169245625671 > 0 |
| `lyapunov_Q_4x4_k0` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_Q_4x4_k0` (4x4, 0 float axioms): d1=7776003888000108, d2=56017797724024976416985627748488, d3=432920140242276399210562360807955640667388004476, d4=3092674569952693239645612673131284450108719436892064055032560689 > 0 |
| `lyapunov_Q_4x4_k1` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_Q_4x4_k1` (4x4, 0 float axioms): d1=7775994816000108, d2=56045838380590692393179481024687, d3=433420120334925763022070013708498298950632948568, d4=3096271563441255086714001758798249372260977580413104030158657777 > 0 |
| `lyapunov_Q_4x4_kbar` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_Q_4x4_kbar` (4x4, 0 float axioms): d1=77759948159093880000, d2=5602023046029494376225595243507988879676, d3=432848718458511064026004992644547210934002377960465160280000, d4=30921880421816692859929579228179456989395344511329462359778354608831948800000000 > 0 |

## One-Command Independent Reproduction

```sh
vexil kernel-check carrasco_conjecture_lure.witness.v1.json --source carrasco_conjecture_lure.vxl
vexil preprint --check preprint.md --witness carrasco_conjecture_lure.witness.v1.json --source carrasco_conjecture_lure.vxl --lean carrasco_conjecture_lure.lean
```
<!-- END VEXIL-VERIFIED -->
<!-- VEXIL-VERIFIED-SHA256: d11894414708a368c6947c149e27358dd54bff3eb913afd40a34c787004d5324 -->

## Limitations & What Is Not Claimed

Only the certificate steps above and any attached Lean 4 theorems are claimed. `vexil-kernel-1.2` is an independent pure-Rust outward-rounded checker, not itself formally verified in Lean 4. Independent reproduction is invited.
