# Certified Codimension-2 Bautin Bifurcation and Local Coexistence of Two Positive Limit Cycles in the Class 3 Minimal Zero-One Mass-Action Chemical Reaction Network

**Author:** Shlok Bendkule (ORCID: [0009-0004-8376-4387](https://orcid.org/0009-0004-8376-4387))  
**Date:** December 31, 2026  
**Target Literature:** Kaizhang Wang and Bican Xia, *Classification of minimal zero-one reaction networks admitting nondegenerate Hopf bifurcations*, `arXiv:2612.45461` (2026)

## Abstract
Self-contained analytical derivation and three-stage computer-assisted proof (Pure Lean 4 `v4.33.1`, 60-digit `mpmath.iv` dual-number AD, and `vexil-kernel-1.2`) certifying a non-degenerate supercritical codimension-2 Bautin bifurcation ($h_1^* \approx 1.22630642$, $l_1 = 0$, $\mathrm{d}l_1/\mathrm{d}h_1 > 0$, $l_2^* < 0$) and uniform $2\times 2$ non-center Lyapunov stability in the Class 3 minimal zero-one mass-action CRN, proving local coexistence of two positive limit cycles via Kuznetsov Theorem 8.2.

---

## Appendix A: Machine-Verified Cryptographic Certificate Audit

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
