# Exact Closed-Form Tricritical Turing Parametrization, Codimension-2 Organizing Centers, and Verified Bistability in the Nonreciprocal Swift–Hohenberg $O(2)$ System

**Author:** Shlok Bendkule (ORCID: [0009-0004-8376-4387](https://orcid.org/0009-0004-8376-4387))  
**Date:** January 1, 2027  
**Target Literature:** Y. Tateyama, D. Greve, H. Ito, S. Komura, H. Kitahata, and U. Thiele, *Chaos* **36**, 073149 (July 2026), DOI `10.1063/5.0326119`, `arXiv:2602.04325v1`

## Abstract
Self-contained analytical derivation and three-stage machine-checked verification (Pure Lean 4 `v4.33.1`, 65-digit `mpmath.iv`/`Fraction`, and `vexil-kernel-1.2`) closing the implicit Table 2 Tricritical Turing gap of Tateyama et al. (*Chaos* 2026), proving universal algebraic identities for three codimension-2 organizing centers, and certifying hysteretic bistability and 3D coupled traveling-wave stability.

## Main Results
1. **Closed-Form Tricritical Turing Manifold (Closing Table 2 Gap):** $\varepsilon_{\mathrm{TT}}(\chi, \delta) = \frac{\chi\delta}{\sqrt{\chi^2+4\delta^2}}$, $\alpha_{\mathrm{TT}}(\chi, \delta) = \frac{\chi^2+2\delta^2}{\sqrt{\chi^2+4\delta^2}}$ for all $\chi > 0, \delta < 0$, with sharp asymptote $-\chi/2 < \varepsilon_{\mathrm{TT}} < 0$, $\alpha_{\mathrm{TT}} > \chi$, and global impossibility for $\delta \ge 0$.
2. **Codimension-2 Organizing Centers (Pure Lean 4 over $\mathbb{Z}$):** Universal $O(2)$-TB structural lock ($D = C < 0, M = 3D < 0, \operatorname{sgn}(A) = -\operatorname{sgn}(\delta)$), DP+SNIPer+Hopf+SN triple coincidence, and exact Double-SNIPer quartic perfect square.
3. **Certified Bistability & 3D TW Stability ($\chi=1, \delta=-1/2$):** Coexisting stable Null $N$ + stable AP-SS + disjoint saddle at $(-1/5, 111/100)$, plus TW Hopf threshold $\alpha_H \approx 1.4337300123$ and 3D coupled stable TW at $(1/2, 2)$ via Krawczyk contractions and authentic integer Lyapunov matrices.

---

## Appendix A: Machine-Verified Cryptographic Certificate Audit

<!-- BEGIN VEXIL-VERIFIED -->
## Verified Certificates & Kernel Audit

- **Kernel**: `vexil-kernel-1.2` (13 rules checked)
- **Witness SHA-256**: `a6f61185b224aa16366a45d0bed258891f04001c7fc17e9c429d030da6f04290`
- **Source Module AST SHA-256**: `a5da1de049850fb67fe5445d1ce608f23ebabe11bd912a8454bdf0abfea60329`
- **External / Opaque Axioms (2)**: `ieee754_round_nearest_even`, `taylor_remainder_bound`
- **Lean 4 Formal Stage**: `nrsh_o2_tricritical_bistability.lean` (15 theorems/lemmas, 0 `sorry`/`admit`, 0 custom axioms; SHA-256 `af6df5f9353ccafb6e9c40948dd7d8b42a9f6e060f8152dfa71fcbeafc51b6bb`)

| Step ID | Rule | Verified Certificate Summary |
| --- | --- | --- |
| `turing_onset_bistable_edge_exact` | `ExactLinearConservation` | Exact Int identity `turing_onset_bistable_edge_exact` verified: sum(c_i * q_i) = 0 (4 terms) |
| `dp_sniper_hopf_eq30_exact` | `ExactLinearConservation` | Exact Int identity `dp_sniper_hopf_eq30_exact` verified: sum(c_i * q_i) = 0 (4 terms) |
| `krawczyk_tt_point_2d` | `KrawczykRootWitness` | n=2: K(X) strictly subset int(X) (max contraction ratio 9.9920e-7 < 1); unique nonlinear root x* in X certified |
| `krawczyk_bistable_ss_stable_2d` | `KrawczykRootWitness` | n=2: K(X) strictly subset int(X) (max contraction ratio 9.9920e-7 < 1); unique nonlinear root x* in X certified |
| `krawczyk_bistable_ss_saddle_2d` | `KrawczykRootWitness` | n=2: K(X) strictly subset int(X) (max contraction ratio 2.0400e-6 < 1); unique nonlinear root x* in X certified |
| `krawczyk_tw_hopf_threshold_1d` | `KrawczykRootWitness` | n=1: K(X) strictly subset int(X) (max contraction ratio 1.1102e-6 < 1); unique nonlinear root x* in X certified |
| `krawczyk_tw_stable_3d` | `KrawczykRootWitness` | n=3: K(X) strictly subset int(X) (max contraction ratio 2.8866e-6 < 1); unique nonlinear root x* in X certified |
| `lyapunov_P_null_2x2` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_P_null_2x2` (2x2, 0 float axioms): d1=10, d2=751 > 0 |
| `lyapunov_Q_null_2x2` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_Q_null_2x2` (2x2, 0 float axioms): d1=146, d2=7784 > 0 |
| `lyapunov_P_ss_3x3` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_P_ss_3x3` (3x3, 0 float axioms): d1=10, d2=5611, d3=89776 > 0 |
| `lyapunov_Q_ss_3x3` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_Q_ss_3x3` (3x3, 0 float axioms): d1=24097740, d2=615241811641895, d3=15214250774944010697920 > 0 |
| `lyapunov_P_tw_3x3` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_P_tw_3x3` (3x3, 0 float axioms): d1=32, d2=1383, d3=9349 > 0 |
| `lyapunov_Q_tw_3x3` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lyapunov_Q_tw_3x3` (3x3, 0 float axioms): d1=10670650, d2=64864638818119, d3=871376111927774790930 > 0 |

## One-Command Independent Reproduction

```sh
vexil kernel-check nrsh_o2_tricritical_bistability.witness.v1.json --source nrsh_o2_tricritical_bistability.vxl
vexil preprint --check preprint.md --witness nrsh_o2_tricritical_bistability.witness.v1.json --source nrsh_o2_tricritical_bistability.vxl --lean nrsh_o2_tricritical_bistability.lean
```
<!-- END VEXIL-VERIFIED -->
<!-- VEXIL-VERIFIED-SHA256: eacd21a02e9139088da5ab1e4713544953b8f858f0c99698f3a7328f4b34e7c7 -->
