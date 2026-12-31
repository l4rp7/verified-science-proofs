# Certified Low-Noise Quantum Capacity Thresholds and Finite-Block Superadditivity Witnesses for the Qubit Depolarizing Channel (arXiv:2612.27233v1)

**Author**: Shlok Bendkule (ORCID: `0009-0004-8376-4387`)

## Abstract

We certify all algebraic, radical, and transcendental low-noise thresholds and finite-block superadditivity witnesses for the qubit depolarizing channel $\mathcal{D}_q$ (Khodaiemehr & Feng, 2026, `arXiv:2612.27233v1`), including the exact plastic-number cubic reduction $\lambda_b^3 + \lambda_b^2 - 1 = 0$, strict curvature monotonicity, sharp minimal even weights ($w=1040, 234$), and 5-qubit stabilizer superadditivity at $q=0.1892$.

## 1. Plastic-Number Derivation & Certified Threshold Hierarchy

Setting $eta(\lambda) = \lambda^2$ and factoring $(1-\lambda)$ gives $4\lambda(\lambda^3 + \lambda^2 - 1) = 0$, linking $q_b = rac{3}{4}(1-\lambda_b)$ directly to the plastic number $arrho = 1/\lambda_b$ ($arrho^3 = arrho + 1$).

| Quantity | Defining Relation | Certified Value (width $< 10^{-59}$) |
| :--- | :--- | :--- |
| $q_s$ | $(2-\sqrt{3})/4$ | `0.0669872981077807` |
| $q_c$ | $rac{3}{4}(1-\sqrt{2\sqrt{2}-2})$ | `0.0673652091566590` |
| $q_b$ | $rac{3}{4}(1-\lambda_b)$ | `0.1838417503149804` |
| $q_5^*$ | 5-qubit crossover | `0.1891460254` |
| $q_{\mathrm{hash}}$ | $1 - H_4(q_{\mathrm{hash}}) = 0$ | `0.1892896249152318` |

## 2. Observations & Scope

On $[0.01, 0.24]$, $R'(q) \ge 4.35847 > 0$. In $(q_b, q_{\mathrm{hash}})$, minimal even superadditive weight collapses from $w=1040$ ($q=0.185$) to $w=234$ ($q=0.188$) and $n=5$ ($q=0.1892$, $\Delta I_5 pprox 8.76	imes 10^{-4}$). This preprint does **not** resolve the global Low-Noise Hashing Conjecture (Conjecture I.1) or formalize Theorems III.2, V.12, or V.13 in Lean 4.

## References

1. H. Khodaiemehr & C. Feng (2026), `arXiv:2612.27233v1`.
2. D. P. DiVincenzo, P. W. Shor, & J. A. Smolin (1998), *Phys. Rev. A* 57(2), 830–839.
3. G. Smith & J. A. Smolin (2007), *Phys. Rev. Lett.* 98(3), 030501.

## Appendix: Machine-Verified Certificate Audit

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
