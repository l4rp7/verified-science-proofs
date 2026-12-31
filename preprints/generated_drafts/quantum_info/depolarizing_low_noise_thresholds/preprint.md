# Certified Low-Noise Quantum Capacity Thresholds and Finite-Block Superadditivity Witnesses for the Qubit Depolarizing Channel (arXiv:2612.27233v1)

**Author**: Shlok Bendkule (ORCID: `0009-0004-8376-4387`)

> **Base Preprint Scaffold** — Expand the narrative sections below (manually or with an AI model) while leaving the `VEXIL-VERIFIED` block untouched, then confirm integrity with:
> `vexil preprint --check preprint.md --witness depolarizing_low_noise_thresholds.witness.v1.json`

## Abstract

Computer-assisted verification of **Certified Low-Noise Quantum Capacity Thresholds and Finite-Block Superadditivity Witnesses for the Qubit Depolarizing Channel (arXiv:2612.27233v1)** (11 rules checked by `vexil-kernel-1.2`). *(TODO: expand with main theorem, method, and significance.)*

## Introduction & Mathematical Formulation

*(TODO: Add governing equations, assumptions, notation, and domain motivation.)*

## Proof Strategy & Method

*(TODO: Explain the analytical reduction, interval bounds, and Lean 4 linkage.)*

<!-- BEGIN VEXIL-VERIFIED -->
## Verified Certificates & Kernel Audit

- **Kernel**: `vexil-kernel-1.2` (11 rules checked)
- **Witness SHA-256**: `89aa2da7bfd2c63d4171b3f78cad37500105163362612b593f0ebf50dc4d7efd`
- **Source Module AST SHA-256**: `cb17ae0bbb6f39d56ab94972e2798c45e9fae8a8c5549f4d7b79530c77553585`
- **External / Opaque Axioms (2)**: `ieee754_round_nearest_even`, `taylor_remainder_bound`
- **Lean 4 Formal Stage**: `depolarizing_low_noise_thresholds.lean` (17 theorems/lemmas, 0 `sorry`/`admit`, 0 custom axioms; SHA-256 `7683ae511b6b4f4e5a3cf1690a2af547a847634734d732b2a30f2ec027346418`)

| Step ID | Rule | Verified Certificate Summary |
| --- | --- | --- |
| `depol_pauli_trace_conservation` | `ExactLinearConservation` | Exact Int identity `depol_pauli_trace_conservation` verified: sum(c_i * q_i) = 0 (5 terms) |
| `five_qubit_binomial_sector_conservation` | `ExactLinearConservation` | Exact Int identity `five_qubit_binomial_sector_conservation` verified: sum(c_i * q_i) = 0 (7 terms) |
| `five_qubit_bitflip_prob_conservation` | `ExactLinearConservation` | Exact Int identity `five_qubit_bitflip_prob_conservation` verified: sum(c_i * q_i) = 0 (3 terms) |
| `plastic_number_qb_enclosure` | `KrawczykRootWitness` | n=3: K(X) strictly subset int(X) (max contraction ratio 1.1102e-5 < 1); unique nonlinear root x* in X certified |
| `curvature_equality_qb_enclosure` | `KrawczykRootWitness` | n=3: K(X) strictly subset int(X) (max contraction ratio 9.4369e-6 < 1); unique nonlinear root x* in X certified |
| `hashing_threshold_qhash_enclosure` | `KrawczykRootWitness` | n=4: K(X) strictly subset int(X) (max contraction ratio 7.5495e-5 < 1); unique nonlinear root x* in X certified |
| `stabilizer_converse_qs_enclosure` | `KrawczykRootWitness` | n=2: K(X) strictly subset int(X) (max contraction ratio 7.7716e-6 < 1); unique nonlinear root x* in X certified |
| `css_converse_qc_enclosure` | `KrawczykRootWitness` | n=3: K(X) strictly subset int(X) (max contraction ratio 1.1657e-5 < 1); unique nonlinear root x* in X certified |
| `witness_crossing_q0185_enclosure` | `KrawczykRootWitness` | n=3: K(X) strictly subset int(X) (max contraction ratio 1.4901e-4 < 1); unique nonlinear root x* in X certified |
| `witness_crossing_q0188_enclosure` | `KrawczykRootWitness` | n=3: K(X) strictly subset int(X) (max contraction ratio 1.4849e-4 < 1); unique nonlinear root x* in X certified |
| `depol_choi_block_psd_q01892` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `depol_choi_block_psd_q01892` (2x2, 0 float axioms): d1=13108, d2=46021008 > 0 |

## One-Command Independent Reproduction

```sh
vexil kernel-check depolarizing_low_noise_thresholds.witness.v1.json --source depolarizing_low_noise_thresholds.vxl
vexil preprint --check preprint.md --witness depolarizing_low_noise_thresholds.witness.v1.json --source depolarizing_low_noise_thresholds.vxl --lean depolarizing_low_noise_thresholds.lean
```
<!-- END VEXIL-VERIFIED -->
<!-- VEXIL-VERIFIED-SHA256: b2c2318ad92abaf0e42fd30d77248678b6bd7bfb569049449b062e7dd9c2e707 -->

## Limitations & What Is Not Claimed

Only the certificate steps above and any attached Lean 4 theorems are claimed. `vexil-kernel-1.2` is an independent pure-Rust outward-rounded checker, not itself formally verified in Lean 4. Independent reproduction is invited.
