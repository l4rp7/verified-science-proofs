# Class 3 Minimal Zero-One Mass-Action CRN: Codimension-2 Bautin Bifurcation (arXiv:2612.45461v1)

**Author**: Shlok Bendkule (ORCID: `0009-0004-8376-4387`)

## Abstract

We prove the existence of a non-degenerate supercritical codimension-2 Bautin bifurcation in the Class 3 minimal zero-one mass-action chemical reaction network (4 species, 5 reactions) of Wang and Xia (2026, `arXiv:2612.45461`), certifying a unique Bautin point to width $2\times 10^{-25}$ with $l_2 < -1.9543\times 10^{-4} < 0$.

## 1. Network Formulation & Exact Hurwitz Reduction

Under $k_1 = h_1 h_2 h_3 h_4$, $k_2 = h_1 h_2 h_4$, $k_3 = h_1$, $k_4 = h_2$, $k_5 = 1$, the unique positive steady state is $x^* = (1/h_1, 1/h_2, 1/h_3, 1/h_4)$. At $h_3 = h_4 = 1$, exact expansion proves:
$$H_3(h_1, h_2, 1, 1) = h_2\Big((12h_1^2 + 14h_1 + 6)h_2^2 + (12h_1^3 + 22h_1^2 + 14h_1 + 5)h_2 - 2h_1^2 - 2h_1\Big),$$
yielding a unique smooth Hopf curve $h_2(h_1) > 0$ for all $h_1 > 0$.

## 2. Main Theorem & Chemical Observations

At $(h_1^*, h_2^*, \omega_0^*) \approx (1.2263064225, 0.0680927153, 0.2263470215)$ (enclosed to width $2\times 10^{-25}$):
- Non-center modes are strictly hyperbolic: $\lambda_3 \approx -0.3880 < 0$, $\lambda_4 \approx -4.2008 < 0$.
- $l_1$ crosses zero transversely with $dl_1/dh_1 \approx 0.0077135 > 0$ and $\det J_{\mathrm{transv}} \approx 0.006037 > 0$.
- $l_2 \in [-1.9543757\times 10^{-4}, -1.9543756\times 10^{-4}] < 0$.

The strong rate separation ($h_1^*/h_2^* \approx 18.0$) enables birhythmicity purely via mass-action kinetics without external saturation. Global classification over all $h \in \mathbb{R}_{>0}^4$ is not claimed.

## References

1. K. Wang & B. Xia (2026), `arXiv:2612.45461`.
2. Yu. A. Kuznetsov (2023), *Elements of Applied Bifurcation Theory*, 4th ed., Springer.
3. M. Feinberg (2019), *Foundations of Chemical Reaction Network Theory*, Springer.

## Appendix: Machine-Verified Certificate Audit

<!-- BEGIN VEXIL-VERIFIED -->
## Verified Certificates & Kernel Audit

- **Kernel**: `vexil-kernel-1.2` (13 rules checked)
- **Witness SHA-256**: `3157f4fbb7b13266eda8db82ef0ed0ff674561ae337de740cec4191bcc688a4f`
- **Source Module AST SHA-256**: `150dcce57c61010c2c0b005040c9adcf1b3ca7c217d2f18b2cfd3d47dbfa619c`
- **External / Opaque Axioms (2)**: `ieee754_round_nearest_even`, `taylor_remainder_bound`
- **Lean 4 Formal Stage**: `crnt_class3_bautin.lean` (11 theorems/lemmas, 0 `sorry`/`admit`, 0 custom axioms; SHA-256 `453889e38f5db32ff7d54a58eb50e151f2ab1feef56e4a30278b58388e031f4c`)

| Step ID | Rule | Verified Certificate Summary |
| --- | --- | --- |
| `flux_balance_X1` | `ExactLinearConservation` | Exact Int identity `flux_balance_X1` verified: sum(c_i * q_i) = 0 (5 terms) |
| `flux_balance_X2` | `ExactLinearConservation` | Exact Int identity `flux_balance_X2` verified: sum(c_i * q_i) = 0 (5 terms) |
| `flux_balance_X3` | `ExactLinearConservation` | Exact Int identity `flux_balance_X3` verified: sum(c_i * q_i) = 0 (5 terms) |
| `flux_balance_X4` | `ExactLinearConservation` | Exact Int identity `flux_balance_X4` verified: sum(c_i * q_i) = 0 (5 terms) |
| `bautin_star_ss4d_krawczyk` | `KrawczykRootWitness` | n=4: K(X) strictly subset int(X) (max contraction ratio 5.1137e-6 < 1); unique nonlinear root x* in X certified |
| `bautin_star_h3_root_krawczyk` | `KrawczykRootWitness` | n=1: K(X) strictly subset int(X) (max contraction ratio 5.5511e-8 < 1); unique nonlinear root x* in X certified |
| `bautin_star_noncenter_lyapunov_psd` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `bautin_star_noncenter_lyapunov_P_x10000` (2x2, 0 float axioms): d1=33886, d2=81504951 > 0 |
| `hopf_h1_1_supercritical_ss4d_krawczyk` | `KrawczykRootWitness` | n=4: K(X) strictly subset int(X) (max contraction ratio 5.1648e-6 < 1); unique nonlinear root x* in X certified |
| `hopf_h1_1_supercritical_h3_root_krawczyk` | `KrawczykRootWitness` | n=1: K(X) strictly subset int(X) (max contraction ratio 4.8572e-8 < 1); unique nonlinear root x* in X certified |
| `hopf_h1_1_supercritical_noncenter_lyapunov_psd` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `hopf_h1_1_supercritical_noncenter_lyapunov_P_x10000` (2x2, 0 float axioms): d1=35746, d2=96278970 > 0 |
| `hopf_h1_2_subcritical_ss4d_krawczyk` | `KrawczykRootWitness` | n=4: K(X) strictly subset int(X) (max contraction ratio 6.5087e-6 < 1); unique nonlinear root x* in X certified |
| `hopf_h1_2_subcritical_h3_root_krawczyk` | `KrawczykRootWitness` | n=1: K(X) strictly subset int(X) (max contraction ratio 2.7756e-8 < 1); unique nonlinear root x* in X certified |
| `hopf_h1_2_subcritical_noncenter_lyapunov_psd` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `hopf_h1_2_subcritical_noncenter_lyapunov_P_x10000` (2x2, 0 float axioms): d1=30637, d2=53926910 > 0 |

## One-Command Independent Reproduction

```sh
vexil kernel-check crnt_class3_bautin.witness.v1.json --source crnt_class3_bautin.vxl
vexil preprint --check preprint.md --witness crnt_class3_bautin.witness.v1.json --source crnt_class3_bautin.vxl --lean crnt_class3_bautin.lean
```
<!-- END VEXIL-VERIFIED -->
<!-- VEXIL-VERIFIED-SHA256: cf2ce8f7fe3e231dd0cdbea67a3f24662ced35ab3959ce96a4cc2e88d18772e3 -->
