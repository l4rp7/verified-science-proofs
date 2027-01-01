# Modified Leslie-Gower Predator-Prey Model with Additive Allee Effect: Exact Codimension-4 Cusp Invariant Correction, Global Nondegeneracy, and Multi-Limit-Cycle Stability

**Author**: Shlok Bendkule (ORCID: `0009-0004-8376-4387`)

> **Base Preprint Scaffold** — Expand the narrative sections below (manually or with an AI model) while leaving the `VEXIL-VERIFIED` block untouched, then confirm integrity with:
> `vexil preprint --check preprint.md --witness leslie_gower_additive_allee_codim4.witness.v1.json`

## Abstract

Computer-assisted verification of **Modified Leslie-Gower Predator-Prey Model with Additive Allee Effect: Exact Codimension-4 Cusp Invariant Correction, Global Nondegeneracy, and Multi-Limit-Cycle Stability** (14 rules checked by `vexil-kernel-1.2`). *(TODO: expand with main theorem, method, and significance.)*

## Introduction & Mathematical Formulation

*(TODO: Add governing equations, assumptions, notation, and domain motivation.)*

## Proof Strategy & Method

*(TODO: Explain the analytical reduction, interval bounds, and Lean 4 linkage.)*

<!-- BEGIN VEXIL-VERIFIED -->
## Verified Certificates & Kernel Audit

- **Kernel**: `vexil-kernel-1.2` (14 rules checked)
- **Witness SHA-256**: `6eddd5d591f19405b35f42633df8a6388c303bd79d718788b91dda55897fa4f1`
- **Source Module AST SHA-256**: `9e37343bd6430432677b69ddd6fc54664c8e78f37c25a48de5e6f306491ea16c`
- **External / Opaque Axioms (2)**: `ieee754_round_nearest_even`, `taylor_remainder_bound`
- **Lean 4 Formal Stage**: `leslie_gower_additive_allee_codim4.lean` (17 theorems/lemmas, 0 `sorry`/`admit`, 0 custom axioms; SHA-256 `c4bee4fb53eef9970eec9b0a2cf0af2371094d2fe9258b7613912473a36894c9`)

| Step ID | Rule | Verified Certificate Summary |
| --- | --- | --- |
| `codim4_one_minus_gamma_eta0_gamma1_exact` | `ExactLinearConservation` | Exact Int identity `codim4_one_minus_gamma_eta0_gamma1_exact` verified: sum(c_i * q_i) = 0 (3 terms) |
| `codim4_d11_zero_gamma1_exact` | `ExactLinearConservation` | Exact Int identity `codim4_d11_zero_gamma1_exact` verified: sum(c_i * q_i) = 0 (2 terms) |
| `rem1a_exact_hopf_trace_zero` | `ExactLinearConservation` | Exact Int identity `rem1a_exact_hopf_trace_zero` verified: sum(c_i * q_i) = 0 (2 terms) |
| `krawczyk_fig6_saddle_2d` | `KrawczykRootWitness` | n=2: K(X) strictly subset int(X) (max contraction ratio 2.8866e-6 < 1); unique nonlinear root x* in X certified |
| `krawczyk_fig6_focus_2d` | `KrawczykRootWitness` | n=2: K(X) strictly subset int(X) (max contraction ratio 2.6923e-6 < 1); unique nonlinear root x* in X certified |
| `krawczyk_rem1a_saddle_2d` | `KrawczykRootWitness` | n=2: K(X) strictly subset int(X) (max contraction ratio 1.0755e-7 < 1); unique nonlinear root x* in X certified |
| `krawczyk_fig8_saddle_2d` | `KrawczykRootWitness` | n=2: K(X) strictly subset int(X) (max contraction ratio 7.2858e-8 < 1); unique nonlinear root x* in X certified |
| `krawczyk_fig8_focus_2d` | `KrawczykRootWitness` | n=2: K(X) strictly subset int(X) (max contraction ratio 2.2204e-7 < 1); unique nonlinear root x* in X certified |
| `lyap_A_post_hopf_P` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyap_A_post_hopf_P` (2x2, 0 float axioms): d1=18755, d2=1434661305 > 0 |
| `lyap_A_post_hopf_Q` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyap_A_post_hopf_Q` (2x2, 0 float axioms): d1=127050, d2=16141702500 > 0 |
| `lyap_B_codim4_unfolding_P` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyap_B_codim4_unfolding_P` (2x2, 0 float axioms): d1=23427, d2=185621300 > 0 |
| `lyap_B_codim4_unfolding_Q` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyap_B_codim4_unfolding_Q` (2x2, 0 float axioms): d1=633488, d2=401307046144 > 0 |
| `lyap_C_alpha_eq_beta_P` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyap_C_alpha_eq_beta_P` (2x2, 0 float axioms): d1=784, d2=357136 > 0 |
| `lyap_C_alpha_eq_beta_Q` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyap_C_alpha_eq_beta_Q` (2x2, 0 float axioms): d1=9248, d2=85525504 > 0 |

## One-Command Independent Reproduction

```sh
vexil kernel-check leslie_gower_additive_allee_codim4.witness.v1.json --source leslie_gower_additive_allee_codim4.vxl
vexil preprint --check <preprint.md> --witness leslie_gower_additive_allee_codim4.witness.v1.json --source leslie_gower_additive_allee_codim4.vxl --lean leslie_gower_additive_allee_codim4.lean
```
<!-- END VEXIL-VERIFIED -->
<!-- VEXIL-VERIFIED-SHA256: 2e978883c166fc832b50ff0e825ec2d0977fc95b03340b7f9514a121ce6d4ae3 -->

## Limitations & What Is Not Claimed

Only the certificate steps above and any attached Lean 4 theorems are claimed. `vexil-kernel-1.2` is an independent pure-Rust outward-rounded checker, not itself formally verified in Lean 4. Independent reproduction is invited.
