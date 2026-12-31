# Closed-Form Finite-$q$ Three-Dimensional Hopf--Bautin Surface, Strictly Negative Second Lyapunov Coefficient, and Exact Integer Lyapunov Certificates in the Cubic Saltzman--Maasch Paleoclimate Model

**Author:** Shlok Bendkule (ORCID: [0009-0004-8376-4387](https://orcid.org/0009-0004-8376-4387))  
**Date:** December 31, 2026  
**Target Literature:** M. P. Garc'ia-Rivera, M. Alvarez-Ram'irez, and H. Jard'on-Kojakhmetov, *IJBC* **36**(15), 2630034 (2026), `arXiv:2508.15206v2`

## Abstract
Self-contained analytical derivation and three-stage machine-checked verification (Pure Lean 4 `v4.33.1`, 65-digit `mpmath.iv`, and `vexil-kernel-1.2`) of the closed-form finite-$q$ 3D Hopf--Bautin surface $s_B^2(q, u) = N(q, u)/D(q, u)$, monotone convergence $u_B(1) < u_B(2) < u_B(5) < u_B(10) < u_B(50) < 2/3$, strictly negative 3D Kuznetsov $l_2(q) < 0$ converging to $-125/(2\sqrt{6})$, and authentic $3\times 3$ integer Lyapunov stability pairs at $q=1$ and $q=10$.

---

## Appendix A: Machine-Verified Cryptographic Certificate Audit

<!-- BEGIN VEXIL-VERIFIED -->
## Verified Certificates & Kernel Audit

- **Kernel**: `vexil-kernel-1.2` (10 rules checked)
- **Witness SHA-256**: `875822eac9deda77829aff915fcf096a7b8a07969606ac04422a7981e2b18100`
- **Source Module AST SHA-256**: `62ad298fd7acde73b79f37e17d0e7b6e6dcf62f5ed02d6c5392a731b757590bc`
- **External / Opaque Axioms (2)**: `ieee754_round_nearest_even`, `taylor_remainder_bound`
- **Lean 4 Formal Stage**: `saltzman_maasch_3d_bautin.lean` (17 theorems/lemmas, 0 `sorry`/`admit`, 0 custom axioms; SHA-256 `d95274932e04c501e1350470b36a0303c460f83c90d62e65b8052d9b7e328dec`)

| Step ID | Rule | Verified Certificate Summary |
| --- | --- | --- |
| `singular_limit_bautin_identity` | `ExactLinearConservation` | Exact Int identity `singular_limit_bautin_identity` verified: sum(c_i * q_i) = 0 (3 terms) |
| `bautin_3d_triple_q1` | `KrawczykRootWitness` | n=3: K(X) strictly subset int(X) (max contraction ratio 2.5535e-7 < 1); unique nonlinear root x* in X certified |
| `bautin_3d_triple_q2` | `KrawczykRootWitness` | n=3: K(X) strictly subset int(X) (max contraction ratio 1.9984e-7 < 1); unique nonlinear root x* in X certified |
| `bautin_3d_triple_q5` | `KrawczykRootWitness` | n=3: K(X) strictly subset int(X) (max contraction ratio 1.8874e-7 < 1); unique nonlinear root x* in X certified |
| `bautin_3d_triple_q10` | `KrawczykRootWitness` | n=3: K(X) strictly subset int(X) (max contraction ratio 2.1094e-7 < 1); unique nonlinear root x* in X certified |
| `bautin_3d_triple_q50` | `KrawczykRootWitness` | n=3: K(X) strictly subset int(X) (max contraction ratio 2.3315e-7 < 1); unique nonlinear root x* in X certified |
| `lyapunov_P_stable_q1_r025` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_P_stable_q1_r025` (3x3, 0 float axioms): d1=2075, d2=7505000, d3=385875000 > 0 |
| `lyapunov_Q_stable_q1_r025` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_Q_stable_q1_r025` (3x3, 0 float axioms): d1=400, d2=160000, d3=64000000 > 0 |
| `lyapunov_P_stable_q10_r080` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_P_stable_q10_r080` (3x3, 0 float axioms): d1=13668, d2=71221916, d3=704656144 > 0 |
| `lyapunov_Q_stable_q10_r080` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_Q_stable_q10_r080` (3x3, 0 float axioms): d1=1960, d2=3935280, d3=7790401760 > 0 |

## One-Command Independent Reproduction

```sh
vexil kernel-check saltzman_maasch_3d_bautin.witness.v1.json --source saltzman_maasch_3d_bautin.vxl
vexil preprint --check preprint.md --witness saltzman_maasch_3d_bautin.witness.v1.json --source saltzman_maasch_3d_bautin.vxl --lean saltzman_maasch_3d_bautin.lean
```
<!-- END VEXIL-VERIFIED -->
<!-- VEXIL-VERIFIED-SHA256: bdc0ff5904e470b0e85c7180e678e94af2eb07695bc4580316a51db38a98d97b -->
