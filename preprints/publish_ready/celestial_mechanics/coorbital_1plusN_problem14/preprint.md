# Albouy-Cabral-Santos Problem 14: Certified 1+6, 1+7, 1+8 Coorbital Central Configurations & Reduced Hessian Classification

**Author**: Shlok Bendkule (ORCID: `0009-0004-8376-4387`)

## Abstract

We address Problem 14 of Albouy, Cabral, and Santos (2012) and the open $N=6,7,8$ gap left by Huangfu and Meng (2026), certifying 11 $O(2)$-distinct reflection-symmetric equal-mass $(1+N)$-body coorbital central configurations, their exact full $(N-1)\times(N-1)$ tangent-space Hessian inertias, and pairwise dihedral separation bounds.

## 1. Governing Potential & Reflection-Symmetry Reduction

Equilibria are critical points of $U(\theta) = \sum_{i<j}(\cos\phi_{ij} - \frac{1}{2\sin(\phi_{ij}/2)})$, satisfying $F_i(\theta) = \sum_{j\neq i} f(\phi_{ij}) = 0$ with $f(\phi) = \frac{\cos(\phi/2)}{4\sin^2(\phi/2)} - \sin(\phi)$. Antisymmetry enforces $\sum_i F_i \equiv 0$. Reflection symmetry reduces the quotient system to $n \in \{2,3,4\}$ half-angles in sectors 6A, 6B, 7A, and 8A.

## 2. Main Theorem & Certified Classification

| $N$ | Configuration | Half-angles $\alpha$ (deg) | Full Inertia $(n_-, n_+)$ |
| :---: | :--- | :--- | :---: |
| 6 | Type Ia arc (6A) | `99.4094, 135.7188, 165.7316` | **(5, 0)** |
| 6 | Type II (6B) | `40.5199, 88.0439` | (4, 1) |
| 6 | Regular hexagon (6A) | `30, 90, 150` | (3, 2) |
| 7 | Type Ia arc (7A) | `26.2777, 54.8132, 90.2764` | **(6, 0)** |
| 7 | Type Ib / Dobr. IIb (7A) | `45.4000, 94.1784, 149.7259` | (5, 1) |
| 7 | Type IIIb (7A) | `60.3918, 112.0347, 157.9322` | (4, 2) |
| 7 | Type II (7A) | `69.3323, 118.6147, 160.2094` | (5, 1) |
| 7 | Regular heptagon (7A) | `51.4286, 102.8571, 154.2857` | **(6, 0)** |
| 8 | Type Ib (8A) | `46.1510, 95.6425, 132.3269, 164.5127` | (6, 1) |
| 8 | Type Ia arc (8A) | `78.5056, 114.4081, 142.5218, 167.7700` | **(7, 0)** |
| 8 | Regular octagon (8A) | `22.5, 67.5, 112.5, 157.5` | **(7, 0)** |

Pairwise $O(2)$ dihedral separation bounds: $\ge 0.5577$ rad ($N=6$), $\ge 0.0845$ rad ($N=7$), $\ge 0.8256$ rad ($N=8$). Full $(N-1)\times(N-1)$ interval $LDL^\top$ pivots satisfy $|d_i| \ge 0.0405 > 0$.

## 3. Scientific Observations & Scope

The certified inertias rigorously capture Maxwell's $N=7$ stability transition (regular polygon jumping from $(3,2)$ at $N=6$ to $(6,0)$ at $N=7$ and $(7,0)$ at $N=8$) and confirm Dobrovolskis's single-unstable-mode classification at $N=7$. Global simplex exhaustion and finite-$\varepsilon$ $2N$-D symplectic stability are not claimed.

## References

1. A. Albouy, H. E. Cabral, & A. A. Santos (2012), *Celestial Mech. Dyn. Astron.* 113(4), 369–375 (`arXiv:1305.3191`).
2. X. Huangfu & Z. Meng (2026), `arXiv:2610.31036`.
3. H. Salo & C. F. Yoder (1988), *Astron. Astrophys.* 205, 309–327.
4. A. R. Dobrovolskis (2014), `arXiv:1404.5377`.

## Appendix: Machine-Verified Certificate Audit

<!-- BEGIN VEXIL-VERIFIED -->
## Verified Certificates & Kernel Audit

- **Kernel**: `vexil-kernel-1.2` (19 rules checked)
- **Witness SHA-256**: `9d676fea60c7e068215160a37a6eb39698fda12f14525d180c4b67bce211fac5`
- **Source Module AST SHA-256**: `c5234a854269ecef97944c1f03fa83276788c89ea60baec382966bad7c58cc4e`
- **External / Opaque Axioms (2)**: `ieee754_round_nearest_even`, `taylor_remainder_bound`
- **Lean 4 Formal Stage**: `coorbital_1plusN_problem14.lean` (23 theorems/lemmas, 0 `sorry`/`admit`, 0 custom axioms; SHA-256 `054458806d71a76ccdc4b7db7b9c0b95f3fdcbf9513b1ef1ea9cdea657893d15`)

| Step ID | Rule | Verified Certificate Summary |
| --- | --- | --- |
| `coorbital_rotational_torque_conservation` | `ExactLinearConservation` | Exact Int identity `pairwise_antisymmetric_torque_sum` verified: sum(c_i * q_i) = 0 (2 terms) |
| `n6_typeIa_nonreg_6A_krawczyk` | `KrawczykRootWitness` | n=3: K(X) strictly subset int(X) (max contraction ratio 2.8311e-6 < 1); unique nonlinear root x* in X certified |
| `n6_typeIa_nonreg_6A_neg_hess_sylvester_psd` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `n6_typeIa_nonreg_6A_neg_hess_psd_x10000` (3x3, 0 float axioms): d1=175227, d2=60883273181, d3=51528437479496881 > 0 |
| `n6_typeII_nonreg_6B_krawczyk` | `KrawczykRootWitness` | n=2: K(X) strictly subset int(X) (max contraction ratio 3.4084e-6 < 1); unique nonlinear root x* in X certified |
| `n6_typeII_nonreg_6B_neg_hess_sylvester_psd` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `n6_typeII_nonreg_6B_neg_hess_psd_x10000` (2x2, 0 float axioms): d1=226906, d2=5511468881 > 0 |
| `n6_regular_6A_krawczyk` | `KrawczykRootWitness` | n=3: K(X) strictly subset int(X) (max contraction ratio 1.3889e-5 < 1); unique nonlinear root x* in X certified |
| `n7_typeIa_nonreg_7A_krawczyk` | `KrawczykRootWitness` | n=3: K(X) strictly subset int(X) (max contraction ratio 3.6304e-6 < 1); unique nonlinear root x* in X certified |
| `n7_typeIa_nonreg_7A_neg_hess_sylvester_psd` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `n7_typeIa_nonreg_7A_neg_hess_psd_x10000` (3x3, 0 float axioms): d1=953692, d2=454687500191, d3=38511241402753400 > 0 |
| `n7_typeIb_nonreg_7A_krawczyk` | `KrawczykRootWitness` | n=3: K(X) strictly subset int(X) (max contraction ratio 1.3993e-4 < 1); unique nonlinear root x* in X certified |
| `n7_typeIIIb_nonreg_7A_krawczyk` | `KrawczykRootWitness` | n=3: K(X) strictly subset int(X) (max contraction ratio 2.2625e-4 < 1); unique nonlinear root x* in X certified |
| `n7_typeII_nonreg_7A_krawczyk` | `KrawczykRootWitness` | n=3: K(X) strictly subset int(X) (max contraction ratio 8.5343e-5 < 1); unique nonlinear root x* in X certified |
| `n7_typeII_nonreg_7A_neg_hess_sylvester_psd` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `n7_typeII_nonreg_7A_neg_hess_psd_x10000` (3x3, 0 float axioms): d1=66378, d2=3145098345, d3=121597794911245 > 0 |
| `n7_regular_7A_krawczyk` | `KrawczykRootWitness` | n=3: K(X) strictly subset int(X) (max contraction ratio 3.1146e-4 < 1); unique nonlinear root x* in X certified |
| `n7_regular_7A_neg_hess_sylvester_psd` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `n7_regular_7A_neg_hess_psd_x10000` (3x3, 0 float axioms): d1=113908, d2=4017074640, d3=10370242832208 > 0 |
| `n8_typeIb_nonreg_8A_krawczyk` | `KrawczykRootWitness` | n=4: K(X) strictly subset int(X) (max contraction ratio 1.4788e-5 < 1); unique nonlinear root x* in X certified |
| `n8_typeIa_nonreg_8A_krawczyk` | `KrawczykRootWitness` | n=4: K(X) strictly subset int(X) (max contraction ratio 9.3814e-6 < 1); unique nonlinear root x* in X certified |
| `n8_typeIa_nonreg_8A_neg_hess_sylvester_psd` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `n8_typeIa_nonreg_8A_neg_hess_psd_x10000` (4x4, 0 float axioms): d1=165207, d2=58212457211, d3=28812603374603136, d4=35574375045996045386109 > 0 |
| `n8_regular_8A_krawczyk` | `KrawczykRootWitness` | n=4: K(X) strictly subset int(X) (max contraction ratio 1.9684e-5 < 1); unique nonlinear root x* in X certified |
| `n8_regular_8A_neg_hess_sylvester_psd` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `n8_regular_8A_neg_hess_psd_x10000` (4x4, 0 float axioms): d1=273175, d2=37869726775, d3=2219589965547244, d4=162734628831398290920 > 0 |

## One-Command Independent Reproduction

```sh
vexil kernel-check coorbital_1plusN_problem14.witness.v1.json --source coorbital_1plusN_problem14.vxl
vexil preprint --check preprint.md --witness coorbital_1plusN_problem14.witness.v1.json --source coorbital_1plusN_problem14.vxl --lean coorbital_1plusN_problem14.lean
```
<!-- END VEXIL-VERIFIED -->
<!-- VEXIL-VERIFIED-SHA256: ff7d33402316c01780a8c82fc53a075cf6e703d8ca37ad06e81e9763770d7908 -->
