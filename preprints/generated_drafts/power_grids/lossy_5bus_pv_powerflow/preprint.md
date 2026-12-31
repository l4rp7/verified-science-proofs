# 5-Bus Lossy Heterogeneous K5 PV Power-Flow: >=10 Certified Real-Torus Equilibria & Uniform Lyapunov Stability

**Author**: Shlok Bendkule (ORCID: `0009-0004-8376-4387`)

> **Base Preprint Scaffold** — Expand the narrative sections below (manually or with an AI model) while leaving the `VEXIL-VERIFIED` block untouched, then confirm integrity with:
> `vexil preprint --check preprint.md --witness lossy_5bus_pv_powerflow.witness.v1.json`

## Abstract

Computer-assisted verification of **5-Bus Lossy Heterogeneous K5 PV Power-Flow: >=10 Certified Real-Torus Equilibria & Uniform Lyapunov Stability** (12 rules checked by `vexil-kernel-1.2`). *(TODO: expand with main theorem, method, and significance.)*

## Introduction & Mathematical Formulation

*(TODO: Add governing equations, assumptions, notation, and domain motivation.)*

## Proof Strategy & Method

*(TODO: Explain the analytical reduction, interval bounds, and Lean 4 linkage.)*

<!-- BEGIN VEXIL-VERIFIED -->
## Verified Certificates & Kernel Audit

- **Kernel**: `vexil-kernel-1.2` (12 rules checked)
- **Witness SHA-256**: `cb8f69cec12d3f8b565006f5c6cd6b2b38761514e9723ee0846c31ddbdbdefa4`
- **Source Module AST SHA-256**: `1cdd805f1d4bc219ab5943e2b70d271cf17e48305c0befe453a78a09248e3d9e`
- **External / Opaque Axioms (2)**: `ieee754_round_nearest_even`, `taylor_remainder_bound`
- **Lean 4 Formal Stage**: `lossy_5bus_pv_powerflow.lean` (5 theorems/lemmas, 0 `sorry`/`admit`, 0 custom axioms; SHA-256 `0f3fbfe47ad83495c633707f90301aae9c554c845aa2c8a86816eb306a476303`)

| Step ID | Rule | Verified Certificate Summary |
| --- | --- | --- |
| `net_injection_balance_x100` | `ExactLinearConservation` | Exact Int identity `active_power_injection_balance_x100` verified: sum(c_i * q_i) = 0 (5 terms) |
| `eq_00_morse0_krawczyk` | `KrawczykRootWitness` | n=4: K(X) strictly subset int(X) (max contraction ratio 1.8369e-6 < 1); unique nonlinear root x* in X certified |
| `eq_01_morse1_krawczyk` | `KrawczykRootWitness` | n=4: K(X) strictly subset int(X) (max contraction ratio 1.8763e-6 < 1); unique nonlinear root x* in X certified |
| `eq_02_morse1_krawczyk` | `KrawczykRootWitness` | n=4: K(X) strictly subset int(X) (max contraction ratio 2.4808e-6 < 1); unique nonlinear root x* in X certified |
| `eq_03_morse1_krawczyk` | `KrawczykRootWitness` | n=4: K(X) strictly subset int(X) (max contraction ratio 2.5503e-6 < 1); unique nonlinear root x* in X certified |
| `eq_04_morse1_krawczyk` | `KrawczykRootWitness` | n=4: K(X) strictly subset int(X) (max contraction ratio 2.5553e-6 < 1); unique nonlinear root x* in X certified |
| `eq_05_morse1_krawczyk` | `KrawczykRootWitness` | n=4: K(X) strictly subset int(X) (max contraction ratio 2.4988e-6 < 1); unique nonlinear root x* in X certified |
| `eq_06_morse2_krawczyk` | `KrawczykRootWitness` | n=4: K(X) strictly subset int(X) (max contraction ratio 4.5253e-6 < 1); unique nonlinear root x* in X certified |
| `eq_07_morse2_krawczyk` | `KrawczykRootWitness` | n=4: K(X) strictly subset int(X) (max contraction ratio 5.6466e-6 < 1); unique nonlinear root x* in X certified |
| `eq_08_morse2_krawczyk` | `KrawczykRootWitness` | n=4: K(X) strictly subset int(X) (max contraction ratio 5.4362e-6 < 1); unique nonlinear root x* in X certified |
| `eq_09_morse2_krawczyk` | `KrawczykRootWitness` | n=4: K(X) strictly subset int(X) (max contraction ratio 4.4309e-6 < 1); unique nonlinear root x* in X certified |
| `stable_eq00_uniform_sylvester_psd` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lossy_5bus_eq00_uniform_lyapunov_psd_x10000` (4x4, 0 float axioms): d1=38486, d2=1389779156, d3=43686088410014, d4=990066448013009307 > 0 |

## One-Command Independent Reproduction

```sh
vexil kernel-check lossy_5bus_pv_powerflow.witness.v1.json --source lossy_5bus_pv_powerflow.vxl
vexil preprint --check preprint.md --witness lossy_5bus_pv_powerflow.witness.v1.json --source lossy_5bus_pv_powerflow.vxl --lean lossy_5bus_pv_powerflow.lean
```
<!-- END VEXIL-VERIFIED -->
<!-- VEXIL-VERIFIED-SHA256: 0c880523462b3f5eb451bcdda8d5560e9379b35f0473ff44bbcb882e70f37981 -->

## Limitations & What Is Not Claimed

Only the certificate steps above and any attached Lean 4 theorems are claimed. `vexil-kernel-1.2` is an independent pure-Rust outward-rounded checker, not itself formally verified in Lean 4. Independent reproduction is invited.
