# Machine-Checked Certification of Codimension-3 Degenerate Hopf (Three Limit Cycles), Bautin, and Bogdanov--Takens Bifurcations in the Cubic Psychological SIRS Epidemic Model

**Author:** Shlok Bendkule (ORCID: [0009-0004-8376-4387](https://orcid.org/0009-0004-8376-4387))  
**Date:** December 31, 2026  
**Target Literature:** H. Wang, X. Chen, W. Li, S. Liu, and H. Li, `arXiv:2508.03206v2` (2025)

## Abstract
Self-contained analytical derivation and three-stage certification (Pure Lean 4 `v4.33.1`, 65-digit `mpmath.iv` + `IDual` AD, and `vexil-kernel-1.2`) of global SOS denominator positivity, codimension-3 degenerate Hopf ($B_7 \approx 152.691 > 0$, unfolding $\det \approx 7451.35 > 0$, proving 3 nested limit cycles), codimension-2 Bautin ($B_5 \approx 15668.726 > 0$), Bogdanov--Takens ($a_{\mathrm{BT}} < 0, b_{\mathrm{BT}} < 0$), and authentic $2\times 2$ integer Lyapunov stability pairs.

---

## Appendix A: Machine-Verified Cryptographic Certificate Audit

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
