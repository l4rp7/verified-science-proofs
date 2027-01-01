# Finite-Stiffness Critical Exceptional Point and Codimension-3 $\mathbb{Z}_2$-Bogdanov–Takens Transition in the Odd von Mises Truss

**Author:** Shlok Bendkule (ORCID: [0009-0004-8376-4387](https://orcid.org/0009-0004-8376-4387))  
**Date:** January 1, 2027  
**Target Literature:** S. C. Al-Izzi, Y. Du, J. Veenstra, R. G. Morris, J. Binysh, *et al.*, *Proc. Natl. Acad. Sci. USA* **123**(11), e2531723123 (2026), DOI `10.1073/pnas.2531723123`, `arXiv:2510.14725v1`

## Abstract
Self-contained analytical derivation and three-stage machine-checked verification (Pure Lean 4 `v4.33.1`, 65-digit `mpmath.iv`/`Fraction`, and `vexil-kernel-1.2`) of the finite-stiffness Critical Exceptional Point (CEP) manifold, exact $\mathbb{Z}_2$-Bogdanov–Takens cubic normal-form invariants $(a_{\mathrm{BT}}(k), b_{\mathrm{BT}}(k))$, unique codimension-3 sign reversal at $k^* = 160.714173160988048\ldots$, and dual-regime Krawczyk + authentic $2\times 2$ integer Lyapunov stability certificates for the odd von Mises truss.

## Main Results
1. **Sharp CEP Existence Wall:** $\mathrm{d}l_c(k) = \frac{45}{2k-81}$, $(k_c^{\mathrm{o}})^2 = \frac{(k+162)^2}{5(2k-189)(2k-27)}$ exists as a real defective CEP ($J_{\mathrm{CEP}}^2 = 0, J_{12}J_{21} \neq 0$) iff $k > \frac{189}{2} = 94.5$.
2. **Exact $\mathbb{Z}_2$-TB Invariants:** $b_{\mathrm{BT}}(k) < 0$ universally for all $k > 94.5$; $a_{\mathrm{BT}}(k)$ crosses zero uniquely at $k^* = 160.714173160988048\ldots$ (subcritical $a_{\mathrm{BT}} > 0$ on $(94.5, k^*)$, supercritical $a_{\mathrm{BT}} < 0$ on $(k^*, \infty)$).
3. **Dual-Regime Certificates:** 2D Krawczyk enclosures and 3 authentic $2\times 2$ integer Lyapunov pairs $(P, Q) \succ 0$ certify supercritical buckled stability ($k=1000$) and subcritical flat-state/buckled-saddle coexistence ($k=120$).

---

## Appendix A: Machine-Verified Cryptographic Certificate Audit

<!-- BEGIN VEXIL-VERIFIED -->
## Verified Certificates & Kernel Audit

- **Kernel**: `vexil-kernel-1.2` (12 rules checked)
- **Witness SHA-256**: `19a401fa1e438ab84b759ccfb592fec26b9e55878b468e5954840ae0262c9947`
- **Source Module AST SHA-256**: `0128f3602f033016ca0e80ca7f3db90b832d6f6d0637cf6cc086bffefce26ad2`
- **External / Opaque Axioms (2)**: `ieee754_round_nearest_even`, `taylor_remainder_bound`
- **Lean 4 Formal Stage**: `odd_von_mises_cep.lean` (17 theorems/lemmas, 0 `sorry`/`admit`, 0 custom axioms; SHA-256 `362e4fcff055a13d3b999af825b9701b334ce2e3385c23303b95802e935b1b51`)

| Step ID | Rule | Verified Certificate Summary |
| --- | --- | --- |
| `cep_trace_zero_k1000_exact` | `ExactLinearConservation` | Exact Int identity `cep_trace_zero_k1000_exact` verified: sum(c_i * q_i) = 0 (3 terms) |
| `p5_codim3_at_160_exact_neg` | `ExactLinearConservation` | Exact Int identity `p5_codim3_at_160_exact_neg` verified: sum(c_i * q_i) = 0 (7 terms) |
| `p5_codim3_at_161_exact_pos` | `ExactLinearConservation` | Exact Int identity `p5_codim3_at_161_exact_pos` verified: sum(c_i * q_i) = 0 (7 terms) |
| `codim3_k_star_1d_krawczyk` | `KrawczykRootWitness` | n=1: K(X) strictly subset int(X) (max contraction ratio 1.2790e-6 < 1); unique nonlinear root x* in X certified |
| `supercritical_buckled_eq_k1000_2d_krawczyk` | `KrawczykRootWitness` | n=2: K(X) strictly subset int(X) (max contraction ratio 4.7740e-7 < 1); unique nonlinear root x* in X certified |
| `subcritical_saddle_eq_k120_2d_krawczyk` | `KrawczykRootWitness` | n=2: K(X) strictly subset int(X) (max contraction ratio 1.5621e-5 < 1); unique nonlinear root x* in X certified |
| `lyapunov_P_origin_k1000_prebuckled` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_P_origin_k1000_prebuckled` (2x2, 0 float axioms): d1=113449119, d2=8777861516695785 > 0 |
| `lyapunov_Q_origin_k1000_prebuckled` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_Q_origin_k1000_prebuckled` (2x2, 0 float axioms): d1=1181462170650, d2=1395852860677009721422500 > 0 |
| `lyapunov_P_buckled_k1000_supercritical` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_P_buckled_k1000_supercritical` (2x2, 0 float axioms): d1=32, d2=2927 > 0 |
| `lyapunov_Q_buckled_k1000_supercritical` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_Q_buckled_k1000_supercritical` (2x2, 0 float axioms): d1=138865183712604930, d2=19422577407350135111338681423355291 > 0 |
| `lyapunov_P_origin_k120_subcritical` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_P_origin_k120_subcritical` (2x2, 0 float axioms): d1=7681436035686, d2=4236390441446593661010 > 0 |
| `lyapunov_Q_origin_k120_subcritical` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_Q_origin_k120_subcritical` (2x2, 0 float axioms): d1=169787124000, d2=28827667476191376000000 > 0 |

## One-Command Independent Reproduction

```sh
vexil kernel-check odd_von_mises_cep.witness.v1.json --source odd_von_mises_cep.vxl
vexil preprint --check preprint.md --witness odd_von_mises_cep.witness.v1.json --source odd_von_mises_cep.vxl --lean odd_von_mises_cep.lean
```
<!-- END VEXIL-VERIFIED -->
<!-- VEXIL-VERIFIED-SHA256: fbd8ac6b59fe80544ba94e5c013821e6de65ee57a577db7955d5055d14532527 -->
