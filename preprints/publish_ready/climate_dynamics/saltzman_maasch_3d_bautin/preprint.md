# Certified Finite-q 3D Hopf-Bautin Bifurcation Surface and Second Lyapunov Coefficient in the Cubic Saltzman-Maasch Paleoclimate Model (arXiv:2508.15206v2)

**Author**: Shlok Bendkule (ORCID: `0009-0004-8376-4387`)

## Abstract

We derive and formally certify the first exact closed-form 3D codimension-2 Hopf–Bautin bifurcation surface $s_B^2(q,u)=N(q,u)/D(q,u)$ and strictly negative second Lyapunov coefficient ($l_2 < 0$) for the full finite-$q$ cubic Saltzman–Maasch paleoclimate model (García-Rivera et al., 2026, `arXiv:2508.15206v2`).

## 1. Governing 3D ODE & Exact Hopf–Bautin Surface

The 3D cubic Saltzman–Maasch model is $\dot{x} = -x - y$, $\dot{y} = ry - pz - sy^2 - y^3$, $\dot{z} = -q(x + z)$. For finite $q > 0$ and $u = \omega^2 \in (0, q)$, the exact 3D Hopf manifold is $r_H = (q-u)/(q+1)$, $p_H = (q^2+u)(u+1)/(q(q+1))$, $\lambda_3 = -(q^2+q+u+1)/(q+1) < -q < 0$. Kuznetsov's 3D center-manifold projection on the rank-1 nonlinearity yields $s_B^2(q, u) = N(q, u)/D(q, u)$ with all positive integer coefficients and $\lim_{q\to\infty} s_B^2(q,u) = \frac{3}{2}u$.

## 2. Certified Finite-$q$ Bautin Branch ($s = 1$)

| $q$ | $u_B = \omega_B^2$ | $r_B$ | $p_B$ | $\lambda_3$ | $l_2$ (3D Kuznetsov) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | 0.418447 | 0.290777 | 1.005995 | -1.709223 | -19.9394 |
| 2 | 0.550193 | 0.483269 | 1.175613 | -2.516731 | -21.7262 |
| 5 | 0.638398 | 0.726934 | 1.410688 | -5.273066 | -23.8165 |
| 10 | 0.658458 | 0.849231 | 1.525730 | -10.150769 | -24.6424 |
| 50 | 0.666308 | 0.967327 | 1.637371 | -50.032673 | -25.3358 |
| $\infty$ | 2/3 | 1 | 5/3 | $-\infty$ | $-125/(2\sqrt{6}) \approx -25.5155$ |

## 3. Scientific Observations & Scope

Slowing deep-ocean relaxation from $q=50$ to $q=1$ shifts $r_B$ from $0.967$ down to $0.291$ while keeping $l_2 \le -19.9394 < 0$, confirming persistence of nested glacial–interglacial limit cycles at $O(1)$ timescale ratios. Global homoclinic orbits outside local normal-form neighborhoods are not mechanized here.

## References

1. M. P. García-Rivera, M. Alvarez-Ramírez, & H. Jardón-Kojakhmetov (2026), *Int. J. Bifurcation Chaos* 36(15), 2630034 (`arXiv:2508.15206v2`).
2. B. Saltzman & K. A. Maasch (1991), *Climate Dynamics* 5, 201–210.
3. Yu. A. Kuznetsov (2023), *Elements of Applied Bifurcation Theory*, 4th ed., Springer.

## Appendix: Machine-Verified Certificate Audit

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
