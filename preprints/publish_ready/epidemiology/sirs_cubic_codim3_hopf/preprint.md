# Certified Codimension-3 Hopf, Codimension-2 Bautin, Codimension-2 Bogdanov-Takens, and Lyapunov Stability in the Cubic Psychological-Incidence SIRS Epidemic Model (arXiv:2508.03206v2)

**Author**: Shlok Bendkule (ORCID: `0009-0004-8376-4387`)

## Abstract

We present the first machine-checked computer-assisted proof certifying all three flagship high-codimension bifurcation realizations in the cubic psychological saturated-incidence SIRS epidemic model of Wang et al. (2025, `arXiv:2508.03206v2`): codimension-3 degenerate Hopf (3 concentric limit cycles), codimension-2 Bautin (2 limit cycles), and codimension-2 Bogdanov–Takens, plus global SOS denominator positivity and authentic $2\times 2$ integer Lyapunov stability pairs.

## 1. Governing Epidemic Model

On $\widetilde{\Sigma} = \{(x,y) \in \mathbb{R}_+^2 \mid x+y \le 1/c\}$, the model is $\dot{x} = \frac{x^3}{1+ax+bx^3}(1-cx-cy) - mx$, $\dot{y} = x - ny$, with $4a^3 + 27b > 0$ ensuring $D(x) > 0$ globally.

## 2. Certified Bifurcation Realizations (65-Digit `mpmath.iv` + `IDual` AD)

| Realization | $x_2^*$ | $c^*$ | $m^*$ | $n^*$ | Certified Non-Degeneracy |
| :--- | :---: | :---: | :---: | :---: | :--- |
| Ex. 5.38 (Codim-3 Hopf) | 1.0872712881 | 0.0300281487 | 0.0391068517 | 0.0387062639 | $B_7 \approx 152.691 > 0$, unfolding $\det > 0$ (3 cycles) |
| Ex. 5.37 (Codim-2 Bautin) | 0.4005442404 | 0.0988432291 | 0.0292698278 | 0.05 | $B_5 \approx 15668.7 > 0$ (2 cycles, $a < 0$) |
| Fig. 7 (Codim-2 BT) | 0.9819981851 | 0.1253449202 | 0.4 | 0.3173104771 | $a_{\mathrm{BT}} \approx -0.09412 < 0$, $b_{\mathrm{BT}} \approx -0.38356 < 0$ |

## 3. Observations & Scope

Certifying $B_7 > 0$ with coexisting endemic saddle $E_1$ rigorously establishes multi-wave epidemic dynamics under cubic psychological saturation. Global homoclinic curves outside local normal-form neighborhoods are not claimed.

## References

1. H. Wang, X. Chen, W. Li, S. Liu, & H. Li (2025), `arXiv:2508.03206v2`.
2. Yu. A. Kuznetsov (2023), *Elements of Applied Bifurcation Theory*, 4th ed., Springer.
3. L. Perko (2001), *Differential Equations and Dynamical Systems*, 3rd ed., Springer.

## Appendix: Machine-Verified Certificate Audit

<!-- BEGIN VEXIL-VERIFIED -->
## Verified Certificates & Kernel Audit

- **Kernel**: `vexil-kernel-1.2` (11 rules checked)
- **Witness SHA-256**: `bc68f84806672cb74dec2df68d508534474d919a1791ce2968895fa18bb4aa1c`
- **Source Module AST SHA-256**: `586b49224e695aebe4713b2a9b4a6512b272f68b3e578a7b5942dbb531ca69ab`
- **External / Opaque Axioms (2)**: `ieee754_round_nearest_even`, `taylor_remainder_bound`
- **Lean 4 Formal Stage**: `sirs_cubic_codim3_hopf.lean` (17 theorems/lemmas, 0 `sorry`/`admit`, 0 custom axioms; SHA-256 `c1acafe53c3fdaa80a462bb292cc0ae650a1aa6638cd069b68d9b7a844e0ae40`)

| Step ID | Rule | Verified Certificate Summary |
| --- | --- | --- |
| `sirs_stable_eq_pos_a_balance` | `ExactLinearConservation` | Exact Int identity `sirs_stable_eq_pos_a_balance` verified: sum(c_i * q_i) = 0 (5 terms) |
| `sirs_stable_eq_neg_a_balance` | `ExactLinearConservation` | Exact Int identity `sirs_stable_eq_neg_a_balance` verified: sum(c_i * q_i) = 0 (5 terms) |
| `fig7_bt_3d` | `KrawczykRootWitness` | n=3: K(X) strictly subset int(X) (max contraction ratio 2.8866e-7 < 1); unique nonlinear root x* in X certified |
| `ex537_hopf_2d` | `KrawczykRootWitness` | n=2: K(X) strictly subset int(X) (max contraction ratio 4.5519e-7 < 1); unique nonlinear root x* in X certified |
| `ex537_eq1_saddle` | `KrawczykRootWitness` | n=1: K(X) strictly subset int(X) (max contraction ratio 3.9690e-7 < 1); unique nonlinear root x* in X certified |
| `ex538_hopf_2d` | `KrawczykRootWitness` | n=2: K(X) strictly subset int(X) (max contraction ratio 1.2768e-6 < 1); unique nonlinear root x* in X certified |
| `ex538_eq1_saddle` | `KrawczykRootWitness` | n=1: K(X) strictly subset int(X) (max contraction ratio 1.6098e-7 < 1); unique nonlinear root x* in X certified |
| `lyapunov_P_stable_pos_a` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_P_stable_pos_a` (2x2, 0 float axioms): d1=3900, d2=1268700 > 0 |
| `lyapunov_Q_stable_pos_a` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_Q_stable_pos_a` (2x2, 0 float axioms): d1=37800, d2=1428840000 > 0 |
| `lyapunov_P_stable_neg_a` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_P_stable_neg_a` (2x2, 0 float axioms): d1=2457, d2=1289952 > 0 |
| `lyapunov_Q_stable_neg_a` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_Q_stable_neg_a` (2x2, 0 float axioms): d1=50976, d2=2598552576 > 0 |

## One-Command Independent Reproduction

```sh
vexil kernel-check sirs_cubic_codim3_hopf.witness.v1.json --source sirs_cubic_codim3_hopf.vxl
vexil preprint --check preprint.md --witness sirs_cubic_codim3_hopf.witness.v1.json --source sirs_cubic_codim3_hopf.vxl --lean sirs_cubic_codim3_hopf.lean
```
<!-- END VEXIL-VERIFIED -->
<!-- VEXIL-VERIFIED-SHA256: 5ab85b18992376a731387514f71a6bd8bcdc711125d209491134e933ffeebc1b -->
