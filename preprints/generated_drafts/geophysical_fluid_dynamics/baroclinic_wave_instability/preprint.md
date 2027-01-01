# 8D Pedlosky-Samelson Baroclinic Wave Model: Universal All-J>=2 Linear Stability, J=1 Hopf Threshold, Finite-Truncation Amplitude Shift, and 8D Krawczyk Certification

**Author**: Shlok Bendkule (ORCID: `0009-0004-8376-4387`)

> **Base Preprint Scaffold** — Expand the narrative sections below (manually or with an AI model) while leaving the `VEXIL-VERIFIED` block untouched, then confirm integrity with:
> `vexil preprint --check preprint.md --witness baroclinic_wave_instability.witness.v1.json`

## Abstract

Computer-assisted verification of **8D Pedlosky-Samelson Baroclinic Wave Model: Universal All-J>=2 Linear Stability, J=1 Hopf Threshold, Finite-Truncation Amplitude Shift, and 8D Krawczyk Certification** (11 rules checked by `vexil-kernel-1.2`). *(TODO: expand with main theorem, method, and significance.)*

## Introduction & Mathematical Formulation

*(TODO: Add governing equations, assumptions, notation, and domain motivation.)*

## Proof Strategy & Method

*(TODO: Explain the analytical reduction, interval bounds, and Lean 4 linkage.)*

<!-- BEGIN VEXIL-VERIFIED -->
## Verified Certificates & Kernel Audit

- **Kernel**: `vexil-kernel-1.2` (11 rules checked)
- **Witness SHA-256**: `164731d5e03febf48daae4cdcb163374f59cf9798da9b4b7341f042f5ea3a7fe`
- **Source Module AST SHA-256**: `078a0441a7516c5a362afd98597aba8ef9d0d2c1ae5bae5192683e9ef6ae312c`
- **External / Opaque Axioms (2)**: `ieee754_round_nearest_even`, `taylor_remainder_bound`
- **Lean 4 Formal Stage**: `baroclinic_wave_instability.lean` (16 theorems/lemmas, 0 `sorry`/`admit`, 0 custom axioms; SHA-256 `5047adbd970955bc3ba575ea8cf040bbb7d1d2b79d137424cf2a08e7311784df`)

| Step ID | Rule | Verified Certificate Summary |
| --- | --- | --- |
| `div_factor_exact_8d` | `ExactLinearConservation` | Exact Int identity `div_factor_exact_8d` verified: sum(c_i * q_i) = 0 (2 terms) |
| `j2_unconditional_stability_sum` | `ExactLinearConservation` | Exact Int identity `j2_unconditional_stability_sum` verified: sum(c_i * q_i) = 0 (3 terms) |
| `j1_hopf_routh_hurwitz_exact` | `ExactLinearConservation` | Exact Int identity `j1_hopf_routh_hurwitz_exact` verified: sum(c_i * q_i) = 0 (3 terms) |
| `j6_truncation_amplitude_exact` | `ExactLinearConservation` | Exact Int identity `j6_truncation_amplitude_exact` verified: sum(c_i * q_i) = 0 (2 terms) |
| `krawczyk_8d_gamma01315_pos` | `KrawczykRootWitness` | n=8: K(X) strictly subset int(X) (max contraction ratio 2.0089e-5 < 1); unique nonlinear root x* in X certified |
| `krawczyk_8d_gamma01315_neg` | `KrawczykRootWitness` | n=8: K(X) strictly subset int(X) (max contraction ratio 2.0089e-5 < 1); unique nonlinear root x* in X certified |
| `krawczyk_8d_gamma01280_pos` | `KrawczykRootWitness` | n=8: K(X) strictly subset int(X) (max contraction ratio 2.0089e-5 < 1); unique nonlinear root x* in X certified |
| `lyap_j1_3x3_P` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyap_j1_3x3_P` (3x3, 0 float axioms): d1=37975, d2=2872617600, d3=3130724966400 > 0 |
| `lyap_j1_3x3_Q` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyap_j1_3x3_Q` (3x3, 0 float axioms): d1=38400, d2=1474560000, d3=56623104000000 > 0 |
| `lyap_j2_4x4_P` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyap_j2_4x4_P` (4x4, 0 float axioms): d1=105, d2=11070, d3=65640, d4=277090 > 0 |
| `lyap_j2_4x4_Q` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyap_j2_4x4_Q` (4x4, 0 float axioms): d1=31300, d2=629979776, d3=14548358551584, d4=307085291427290112 > 0 |

## One-Command Independent Reproduction

```sh
vexil kernel-check baroclinic_wave_instability.witness.v1.json --source baroclinic_wave_instability.vxl
vexil preprint --check <preprint.md> --witness baroclinic_wave_instability.witness.v1.json --source baroclinic_wave_instability.vxl --lean baroclinic_wave_instability.lean
```
<!-- END VEXIL-VERIFIED -->
<!-- VEXIL-VERIFIED-SHA256: 7b3661ba38e0e63f1a513219717d201d046ac3bc70f0b7ef9a29bd368292b0d7 -->

## Limitations & What Is Not Claimed

Only the certificate steps above and any attached Lean 4 theorems are claimed. `vexil-kernel-1.2` is an independent pure-Rust outward-rounded checker, not itself formally verified in Lean 4. Independent reproduction is invited.
