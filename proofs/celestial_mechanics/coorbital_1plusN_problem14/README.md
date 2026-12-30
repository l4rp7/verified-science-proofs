# Albouy–Cabral–Santos Problem 14: Certified 1+6, 1+7, and 1+8 Coorbital Central Configurations & Hessian Classification

**Author**: Shlok Bendkule (ORCID: [0009-0004-8376-4387](https://orcid.org/0009-0004-8376-4387))  
**Verifiers**: Vexil `v3.2.1` (`vexil-kernel-1.2`) + Independent 60-digit `mpmath.iv` Interval $LDL^\top$ Oracle + Lean 4 `v4.33.1`

## Scientific Target
Directly addresses **Problem 14 (Jaume Llibre)** of Albouy, Cabral, & Santos (2012, `arXiv:1305.3191`) and the explicit open gap left by Huangfu & Meng (`arXiv:2610.31036`, Oct 2026) for reflection-symmetric equal-mass $(1+N)$-body coorbital central configurations ($N = 6, 7, 8$):
$$f(\phi) = \frac{\cos(\phi/2)}{4\sin^2(\phi/2)} - \sin(\phi), \qquad F_i(\theta) = \sum_{j \ne i} f\bigl((\theta_j - \theta_i) \bmod 2\pi\bigr) = 0.$$
Effective potential convention: $U(\theta) = \sum_{i<j}\bigl(\cos\phi_{ij} - \frac{1}{2\sin(\phi_{ij}/2)}\bigr)$ with $\nabla U = -F$ and tangent-space Hessian $H = \nabla^2 U = -\nabla F$. Negative-definiteness of $H$ (`inertia = (N-1, 0)`) certifies secular stability in the small-$\varepsilon$ coorbital limit (full finite-$\varepsilon$ $2N$-D symplectic stability and global simplex exhaustion are not claimed).

## Certified Results (Lower Bounds + Rigorous Full & Reduced Hessian Spectra)
All 11 $O(2)$-distinct reflection-symmetric configurations across $N = 6, 7, 8$ pass **Vexil `vexil-kernel-1.2` AD-verified `KrawczykRootWitness`** (`rules_checked: 19`, zero hand-supplied Jacobians) and **independent 60-digit `mpmath.iv`** verification (ZERO float64 proof leaks):

| $N$ | Configuration (Sector) | Angles $\alpha$ (deg) | Certified Full $(N-1)\times(N-1)$ Inertia $(n_-, n_+)$ | Reduced $-H_{\mathrm{red}}$ Lean 4 (0 axioms) |
|---|---|---|---|---|
| 6 | `n6_typeIa_nonreg_6A` | `99.4094, 135.7188, 165.7316` | **(5, 0)** (secularly stable arc) | YES (3 minors) |
| 6 | `n6_typeII_nonreg_6B` | `40.5199, 88.0439` | **(4, 1)** | YES (2 minors) |
| 6 | `n6_regular_6A` | `30, 90, 150` | **(3, 2)** (unstable hexagon) | — |
| 7 | `n7_typeIa_nonreg_7A` | `26.2777, 54.8132, 90.2764` | **(6, 0)** (secularly stable arc) | YES (3 minors) |
| 7 | `n7_typeIb_nonreg_7A` *(SY88 Ib / Dobrovolskis IIb)* | `45.4000, 94.1784, 149.7259` | **(5, 1)** | — |
| 7 | `n7_typeIIIb_nonreg_7A` | `60.3918, 112.0347, 157.9322` | **(4, 2)** | — |
| 7 | `n7_typeII_nonreg_7A` | `69.3323, 118.6147, 160.2094` | **(5, 1)** | YES (3 minors) |
| 7 | `n7_regular_7A` | `51.4286, 102.8571, 154.2857` | **(6, 0)** (Maxwell $N=7$ threshold) | YES (3 minors) |
| 8 | `n8_typeIb_nonreg_8A` | `46.1510, 95.6425, 132.3269, 164.5127` | **(6, 1)** | — |
| 8 | `n8_typeIa_nonreg_8A` | `78.5056, 114.4081, 142.5218, 167.7700` | **(7, 0)** (secularly stable arc) | YES (4 minors) |
| 8 | `n8_regular_8A` | `22.5, 67.5, 112.5, 157.5` | **(7, 0)** (stable octagon) | YES (4 minors) |

- **Pairwise $O(2)$ dihedral separation (60-digit outward `mpmath.iv`)**: $N=6$: `>= 0.5577 rad`; $N=7$: `>= 0.0845 rad`; $N=8$: `>= 0.8256 rad`.
- **Lean 4 `v4.33.1`**: **23/23 theorems** (`1` rotational torque conservation + `22` exact integer Sylvester minors across all 7 negative-definite reduced Hessians), **0 axioms**, **0 `sorry`**.
- **Precision note on Sector `6B`**: Witness DAG embeds IEEE-754 `math.pi` (`~2.38e-16` offset vs 60-digit `mp.iv.pi`); both contract cleanly (`1.27e-6` vs `8.20e-7`).

## Cryptographic Receipts
- `source_sha256`: `d7f712c9952d323719dd8e1fec69a0282d158aaad14f6057c419f8dfd771bc4b`
- `witness_sha256`: `9d676fea60c7e068215160a37a6eb39698fda12f14525d180c4b67bce211fac5`
- Note: `module_sha256` inside `coorbital_1plusN_paper.md` is Vexil's canonical AST hash, distinct from raw file `source_sha256`.
