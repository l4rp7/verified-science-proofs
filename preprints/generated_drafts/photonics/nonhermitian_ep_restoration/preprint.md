# Certified Nonlinear Exceptional-Point Restoration & Synchronized Stability in Dissipatively Coupled Cavities (arXiv:2612.12342v1)

**Author**: Shlok Bendkule (ORCID: `0009-0004-8376-4387`)

> **Base Preprint Scaffold** — Expand the narrative sections below (manually or with an AI model) while leaving the `VEXIL-VERIFIED` block untouched, then confirm integrity with:
> `vexil preprint --check preprint.md --witness nonhermitian_ep_restoration.witness.v1.json`

## Abstract

Computer-assisted verification of **Certified Nonlinear Exceptional-Point Restoration & Synchronized Stability in Dissipatively Coupled Cavities (arXiv:2612.12342v1)** (11 rules checked by `vexil-kernel-1.2`). *(TODO: expand with main theorem, method, and significance.)*

## Introduction & Mathematical Formulation

*(TODO: Add governing equations, assumptions, notation, and domain motivation.)*

## Proof Strategy & Method

*(TODO: Explain the analytical reduction, interval bounds, and Lean 4 linkage.)*

<!-- BEGIN VEXIL-VERIFIED -->
## Verified Certificates & Kernel Audit

- **Kernel**: `vexil-kernel-1.2` (11 rules checked)
- **Witness SHA-256**: `23af6b5cc5e1b3174d182172ee4d9cf1f2bfb32cf3e7f763ee8609d338b3e40a`
- **Source Module AST SHA-256**: `85b8d5582672fe91c0af1b96b53014ef03758e75ae544cbd64f8173811458065`
- **External / Opaque Axioms (2)**: `ieee754_round_nearest_even`, `taylor_remainder_bound`
- **Lean 4 Formal Stage**: `nonhermitian_ep_restoration.lean` (13 theorems/lemmas, 0 `sorry`/`admit`, 0 custom axioms; SHA-256 `328d2c23d5768c73665fb1df697042f0be78fbcffe590a2c677621af34dbed5f`)

| Step ID | Rule | Verified Certificate Summary |
| --- | --- | --- |
| `ep_discriminant_real_balance` | `ExactLinearConservation` | Exact Int identity `ep_discriminant_real_balance` verified: sum(c_i * q_i) = 0 (2 terms) |
| `u1_gauge_phase_shift_invariance` | `ExactLinearConservation` | Exact Int identity `u1_gauge_phase_shift_invariance` verified: sum(c_i * q_i) = 0 (2 terms) |
| `stable_B_dk1e_2_krawczyk` | `KrawczykRootWitness` | n=3: K(X) strictly subset int(X) (max contraction ratio 1.8368e-5 < 1); unique nonlinear root x* in X certified |
| `stable_B_dk1e_2_lyapunov_psd` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `stable_B_dk1e_2_lyapunov_P_x10000` (3x3, 0 float axioms): d1=2013, d2=6732428, d3=42321054185123 > 0 |
| `saddle_A_dk1e_2_krawczyk` | `KrawczykRootWitness` | n=3: K(X) strictly subset int(X) (max contraction ratio 4.9400e-5 < 1); unique nonlinear root x* in X certified |
| `stable_B_dk1e_3_krawczyk` | `KrawczykRootWitness` | n=3: K(X) strictly subset int(X) (max contraction ratio 5.8336e-5 < 1); unique nonlinear root x* in X certified |
| `stable_B_dk1e_3_lyapunov_psd` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `stable_B_dk1e_3_lyapunov_P_x10000` (3x3, 0 float axioms): d1=2275, d2=9197789, d3=255690704802707 > 0 |
| `saddle_A_dk1e_3_krawczyk` | `KrawczykRootWitness` | n=3: K(X) strictly subset int(X) (max contraction ratio 6.9029e-5 < 1); unique nonlinear root x* in X certified |
| `stable_B_dk1e_4_krawczyk` | `KrawczykRootWitness` | n=3: K(X) strictly subset int(X) (max contraction ratio 1.8559e-4 < 1); unique nonlinear root x* in X certified |
| `stable_B_dk1e_4_lyapunov_psd` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `stable_B_dk1e_4_lyapunov_P_x10000` (3x3, 0 float axioms): d1=2382, d2=10332980, d3=1050185503875660 > 0 |
| `saddle_A_dk1e_4_krawczyk` | `KrawczykRootWitness` | n=3: K(X) strictly subset int(X) (max contraction ratio 1.9471e-4 < 1); unique nonlinear root x* in X certified |

## One-Command Independent Reproduction

```sh
vexil kernel-check nonhermitian_ep_restoration.witness.v1.json --source nonhermitian_ep_restoration.vxl
vexil preprint --check preprint.md --witness nonhermitian_ep_restoration.witness.v1.json --source nonhermitian_ep_restoration.vxl --lean nonhermitian_ep_restoration.lean
```
<!-- END VEXIL-VERIFIED -->
<!-- VEXIL-VERIFIED-SHA256: 291e7ff6e369869cfd7bfbbfd4b9fae28f1594a68b8dbf3ace6491dd3f3925af -->

## Limitations & What Is Not Claimed

Only the certificate steps above and any attached Lean 4 theorems are claimed. `vexil-kernel-1.2` is an independent pure-Rust outward-rounded checker, not itself formally verified in Lean 4. Independent reproduction is invited.
