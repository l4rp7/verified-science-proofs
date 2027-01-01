# Complete Hopf Criticality, Universal Non-Degenerate Bautin Curve, and Codimension-3 $\mathbb{Z}_2$-DZ Organizing Center in the 3-Parameter FitzHugh–Nagumo Model

**Author:** Shlok Bendkule (ORCID: [0009-0004-8376-4387](https://orcid.org/0009-0004-8376-4387))  
**Date:** January 1, 2027  
**Target Literature:** Alexandre A. P. Rodrigues & Nasrin Sadri, *FitzHugh-Nagumo equation: bifurcations, slow-fast system and dynamics near infinity*, `arXiv:2507.01623v4` (31 May 2026)

## Abstract
Self-contained analytical derivation and three-stage machine-checked verification (Pure Lean 4 `v4.33.1`, 65-digit `mpmath.iv`/`Fraction`, and `vexil-kernel-1.2`) resolving Remark 3.13, Theorem 3.4(5), and Remark 3.6 of Rodrigues & Sadri (`arXiv:2507.01623v4`) for the 3-parameter FitzHugh–Nagumo system.

## Main Results
1. **Exact First Focal Value & Case C Bautin Curve (Remark 3.13):** $L_1(b, c) = \frac{c^3((2b-1)c^2 - b^2)}{8(c^2 - b^2)}$; strictly supercritical for $0 < b \le \frac{1}{2}$, and exact Bautin curve $c_{\mathrm{GH}}(b) = \frac{b}{\sqrt{2b-1}}$, $x_{\mathrm{GH}}(b) = \sqrt{\frac{1-b}{b}}$, $a_{\mathrm{GH}}(b) = \frac{4}{3}(1-b)\sqrt{\frac{1-b}{b}}$ for $\frac{1}{2} < b < 1$.
2. **Universal Bautin Non-Degeneracy:** $L_2(b) = -\frac{5b^6}{288(1-b)(2b-1)^{5/2}} < 0$ for all $b \in (\frac{1}{2}, 1)$.
3. **Global Case A Subcriticality (Theorem 3.4(5)):** $L_1|_{E_{2,3}} = \frac{b^3}{4(3-2b)^{3/2}} > 0$ for all $b \in (1, \frac{3}{2})$ and $L_1|_{E_1} = -\frac{c^3}{8} < 0$ for $0 < c < 1$.
4. **Codimension-3 $\mathbb{Z}_2$-DZ Center (Remark 3.6):** Exact nilpotent $J^2 = 0$ and supercritical normal-form invariants $(a_{\mathrm{BT}}, b_{\mathrm{BT}}) = (-\frac{1}{3}, -1)$ at $(0, 1, 1)$, plus 3D/2D/1D Krawczyk enclosures and 3 authentic integer Lyapunov pairs.

---

## Appendix A: Machine-Verified Cryptographic Certificate Audit

<!-- BEGIN VEXIL-VERIFIED -->
## Verified Certificates & Kernel Audit

- **Kernel**: `vexil-kernel-1.2` (12 rules checked)
- **Witness SHA-256**: `8daff6449af7255948a789e74bd751d9a3eb41362d7fce3334ca956c660e854b`
- **Source Module AST SHA-256**: `4c9b9a11e1a886e0aea118e1a85a6b3bde05e991a4f8ad2de2cb35dd764a1b87`
- **External / Opaque Axioms (2)**: `ieee754_round_nearest_even`, `taylor_remainder_bound`
- **Lean 4 Formal Stage**: `fhn_hopf_bautin_codim3.lean` (14 theorems/lemmas, 0 `sorry`/`admit`, 0 custom axioms; SHA-256 `529f249040d5e18e35590a286410ec2c7dc776fc6f119e4f81fdbe3797e72d44`)

| Step ID | Rule | Verified Certificate Summary |
| --- | --- | --- |
| `codim3_dz_trace_zero_exact` | `ExactLinearConservation` | Exact Int identity `codim3_dz_trace_zero_exact` verified: sum(c_i * q_i) = 0 (2 terms) |
| `bautin_b3_4_l1_zero_exact` | `ExactLinearConservation` | Exact Int identity `bautin_b3_4_l1_zero_exact` verified: sum(c_i * q_i) = 0 (2 terms) |
| `bautin_b3_4_l2_five_term_collapse_exact` | `ExactLinearConservation` | Exact Int identity `bautin_b3_4_l2_five_term_collapse_exact` verified: sum(c_i * q_i) = 0 (6 terms) |
| `bautin_b3_4_3d_krawczyk` | `KrawczykRootWitness` | n=3: K(X) strictly subset int(X) (max contraction ratio 1.7764e-7 < 1); unique nonlinear root x* in X certified |
| `case_c_resting_eq_a1_b3_4_2d_krawczyk` | `KrawczykRootWitness` | n=2: K(X) strictly subset int(X) (max contraction ratio 1.6653e-7 < 1); unique nonlinear root x* in X certified |
| `case_a_e23_hopf_c3_2_1d_krawczyk` | `KrawczykRootWitness` | n=1: K(X) strictly subset int(X) (max contraction ratio 7.7716e-8 < 1); unique nonlinear root x* in X certified |
| `lyapunov_P_caseA_origin_b1_2_c1_2` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_P_caseA_origin_b1_2_c1_2` (2x2, 0 float axioms): d1=11, d2=13 > 0 |
| `lyapunov_Q_caseA_origin_b1_2_c1_2` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_Q_caseA_origin_b1_2_c1_2` (2x2, 0 float axioms): d1=2, d2=4 > 0 |
| `lyapunov_P_caseC_supercritical_c1` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_P_caseC_supercritical_c1` (2x2, 0 float axioms): d1=59, d2=3708 > 0 |
| `lyapunov_Q_caseC_supercritical_c1` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_Q_caseC_supercritical_c1` (2x2, 0 float axioms): d1=100327577730662, d2=10082012888758136895648352871 > 0 |
| `lyapunov_P_caseC_subcritical_c3_2` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_P_caseC_subcritical_c3_2` (2x2, 0 float axioms): d1=38, d2=3530 > 0 |
| `lyapunov_Q_caseC_subcritical_c3_2` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_Q_caseC_subcritical_c3_2` (2x2, 0 float axioms): d1=600339518370956, d2=356541137125369250243340703356 > 0 |

## One-Command Independent Reproduction

```sh
vexil kernel-check fhn_hopf_bautin_codim3.witness.v1.json --source fhn_hopf_bautin_codim3.vxl
vexil preprint --check preprint.md --witness fhn_hopf_bautin_codim3.witness.v1.json --source fhn_hopf_bautin_codim3.vxl --lean fhn_hopf_bautin_codim3.lean
```
<!-- END VEXIL-VERIFIED -->
<!-- VEXIL-VERIFIED-SHA256: fbc01995cb147fd70039f75cd81701921b2c73996f9b8904d7975b40dc83138b -->
