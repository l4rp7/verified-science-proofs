# Exact Closed-Form Tricritical Turing Parametrization, Codimension-2 Organizing Centers, and Verified Bistability in the Nonreciprocal Swift-Hohenberg O(2) System

**Author**: Shlok Bendkule (ORCID: `0009-0004-8376-4387`)

> **Base Preprint Scaffold** — Expand the narrative sections below (manually or with an AI model) while leaving the `VEXIL-VERIFIED` block untouched, then confirm integrity with:
> `vexil preprint --check preprint.md --witness nrsh_o2_tricritical_bistability.witness.v1.json`

## Abstract

Computer-assisted verification of **Exact Closed-Form Tricritical Turing Parametrization, Codimension-2 Organizing Centers, and Verified Bistability in the Nonreciprocal Swift-Hohenberg O(2) System** (13 rules checked by `vexil-kernel-1.2`). *(TODO: expand with main theorem, method, and significance.)*

## Introduction & Mathematical Formulation

*(TODO: Add governing equations, assumptions, notation, and domain motivation.)*

## Proof Strategy & Method

*(TODO: Explain the analytical reduction, interval bounds, and Lean 4 linkage.)*

<!-- BEGIN VEXIL-VERIFIED -->
## Verified Certificates & Kernel Audit

- **Kernel**: `vexil-kernel-1.2` (13 rules checked)
- **Witness SHA-256**: `a6f61185b224aa16366a45d0bed258891f04001c7fc17e9c429d030da6f04290`
- **Source Module AST SHA-256**: `a5da1de049850fb67fe5445d1ce608f23ebabe11bd912a8454bdf0abfea60329`
- **External / Opaque Axioms (2)**: `ieee754_round_nearest_even`, `taylor_remainder_bound`
- **Lean 4 Formal Stage**: `nrsh_o2_tricritical_bistability.lean` (15 theorems/lemmas, 0 `sorry`/`admit`, 0 custom axioms; SHA-256 `af6df5f9353ccafb6e9c40948dd7d8b42a9f6e060f8152dfa71fcbeafc51b6bb`)

| Step ID | Rule | Verified Certificate Summary |
| --- | --- | --- |
| `turing_onset_bistable_edge_exact` | `ExactLinearConservation` | Exact Int identity `turing_onset_bistable_edge_exact` verified: sum(c_i * q_i) = 0 (4 terms) |
| `dp_sniper_hopf_eq30_exact` | `ExactLinearConservation` | Exact Int identity `dp_sniper_hopf_eq30_exact` verified: sum(c_i * q_i) = 0 (4 terms) |
| `krawczyk_tt_point_2d` | `KrawczykRootWitness` | n=2: K(X) strictly subset int(X) (max contraction ratio 9.9920e-7 < 1); unique nonlinear root x* in X certified |
| `krawczyk_bistable_ss_stable_2d` | `KrawczykRootWitness` | n=2: K(X) strictly subset int(X) (max contraction ratio 9.9920e-7 < 1); unique nonlinear root x* in X certified |
| `krawczyk_bistable_ss_saddle_2d` | `KrawczykRootWitness` | n=2: K(X) strictly subset int(X) (max contraction ratio 2.0400e-6 < 1); unique nonlinear root x* in X certified |
| `krawczyk_tw_hopf_threshold_1d` | `KrawczykRootWitness` | n=1: K(X) strictly subset int(X) (max contraction ratio 1.1102e-6 < 1); unique nonlinear root x* in X certified |
| `krawczyk_tw_stable_3d` | `KrawczykRootWitness` | n=3: K(X) strictly subset int(X) (max contraction ratio 2.8866e-6 < 1); unique nonlinear root x* in X certified |
| `lyapunov_P_null_2x2` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_P_null_2x2` (2x2, 0 float axioms): d1=10, d2=751 > 0 |
| `lyapunov_Q_null_2x2` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_Q_null_2x2` (2x2, 0 float axioms): d1=146, d2=7784 > 0 |
| `lyapunov_P_ss_3x3` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_P_ss_3x3` (3x3, 0 float axioms): d1=10, d2=5611, d3=89776 > 0 |
| `lyapunov_Q_ss_3x3` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_Q_ss_3x3` (3x3, 0 float axioms): d1=24097740, d2=615241811641895, d3=15214250774944010697920 > 0 |
| `lyapunov_P_tw_3x3` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_P_tw_3x3` (3x3, 0 float axioms): d1=32, d2=1383, d3=9349 > 0 |
| `lyapunov_Q_tw_3x3` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_Q_tw_3x3` (3x3, 0 float axioms): d1=10670650, d2=64864638818119, d3=871376111927774790930 > 0 |

## One-Command Independent Reproduction

```sh
vexil kernel-check nrsh_o2_tricritical_bistability.witness.v1.json --source nrsh_o2_tricritical_bistability.vxl
vexil preprint --check preprint.md --witness nrsh_o2_tricritical_bistability.witness.v1.json --source nrsh_o2_tricritical_bistability.vxl --lean nrsh_o2_tricritical_bistability.lean
```
<!-- END VEXIL-VERIFIED -->
<!-- VEXIL-VERIFIED-SHA256: eacd21a02e9139088da5ab1e4713544953b8f858f0c99698f3a7328f4b34e7c7 -->

## Limitations & What Is Not Claimed

Only the certificate steps above and any attached Lean 4 theorems are claimed. `vexil-kernel-1.2` is an independent pure-Rust outward-rounded checker, not itself formally verified in Lean 4. Independent reproduction is invited.
