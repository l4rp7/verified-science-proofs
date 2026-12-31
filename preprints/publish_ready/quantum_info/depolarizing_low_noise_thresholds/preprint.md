# Certified Low-Noise Quantum Capacity Thresholds, Plastic-Number Local-Maximality Ceiling, and Five-Qubit Superadditivity Witnesses for the Qubit Depolarizing Channel

**Author:** Shlok Bendkule (ORCID: [0009-0004-8376-4387](https://orcid.org/0009-0004-8376-4387))  
**Date:** December 31, 2026  
**Target Literature:** Hassan Khodaiemehr and Chen Feng, `arXiv:2612.27233v1` (2026)

## Abstract
Self-contained analytical derivation and three-stage certification (Pure Lean 4 `v4.33.1`, 65-digit `mpmath.iv`, and `vexil-kernel-1.2`) of the strict low-noise threshold hierarchy $0 < q_s < q_c < q_b < q_{\mathrm{hash}} < 1/4$, plastic-number equivalence $q_b = \frac{3}{4}(2-\varrho^2)$, global monotonicity $\frac{\mathrm{d}}{\mathrm{d}q}(\beta/\lambda^2) \ge 4.35847$, sharp Theorem III.4 repetition witnesses ($w=1040, 234$), and certified five-qubit superadditivity ($\Delta I_5 > 8.76\times 10^{-4}$ bits at $q=0.1892$).

---

## Appendix A: Machine-Verified Cryptographic Certificate Audit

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
