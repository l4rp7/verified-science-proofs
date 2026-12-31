# Certified Real-Torus Equilibria, Pairwise Disjointness, and Uniform Small-Signal Lyapunov Stability for the Lossy Heterogeneous $K_5$ PV Power-Flow Network

**Author:** Shlok Bendkule (ORCID: [0009-0004-8376-4387](https://orcid.org/0009-0004-8376-4387))  
**Date:** December 31, 2026  
**Target Literature:** Algebraic lossy PV formulation of `arXiv:2210.00784v3` Sec. 2.4 ($K_5$, $b=1.0, g=0.2$)

## Abstract
Self-contained analytical derivation and three-stage certification (Pure Lean 4 `v4.33.1`, 60-digit `mpmath.iv`, and `vexil-kernel-1.2`) establishing a rigorous lower bound of $\ge 10$ pairwise disjoint real-torus equilibria on $(\mathbb{S}^1)^4$ ($\min d_\infty = 1.6245\;\mathrm{rad}$) and uniform small-signal exponential stability of the Morse-0 operating point `eq_00` via an exact $4\times 4$ integer Lyapunov matrix.

---

## Appendix A: Machine-Verified Cryptographic Certificate Audit

<!-- BEGIN VEXIL-VERIFIED -->
## Verified Certificates & Kernel Audit

- **Kernel**: `vexil-kernel-1.2` (12 rules checked)
- **Witness SHA-256**: `cb8f69cec12d3f8b565006f5c6cd6b2b38761514e9723ee0846c31ddbdbdefa4`
- **Source Module AST SHA-256**: `1cdd805f1d4bc219ab5943e2b70d271cf17e48305c0befe453a78a09248e3d9e`
- **External / Opaque Axioms (2)**: `ieee754_round_nearest_even`, `taylor_remainder_bound`
- **Lean 4 Formal Stage**: `lossy_5bus_pv_powerflow.lean` (5 theorems/lemmas, 0 `sorry`/`admit`, 0 custom axioms; SHA-256 `0f3fbfe47ad83495c633707f90301aae9c554c845aa2c8a86816eb306a476303`)

| Step ID | Rule | Verified Certificate Summary |
| --- | --- | --- |
| `net_injection_balance_x100` | `ExactLinearConservation` | Exact Int identity `active_power_injection_balance_x100` verified: sum(c_i * q_i) = 0 (5 terms) |
| `eq_00_morse0_krawczyk` | `KrawczykRootWitness` | n=4: K(X) strictly subset int(X) (max contraction ratio 1.8369e-6 < 1); unique nonlinear root x* in X certified |
| `eq_01_morse1_krawczyk` | `KrawczykRootWitness` | n=4: K(X) strictly subset int(X) (max contraction ratio 1.8763e-6 < 1); unique nonlinear root x* in X certified |
| `eq_02_morse1_krawczyk` | `KrawczykRootWitness` | n=4: K(X) strictly subset int(X) (max contraction ratio 2.4808e-6 < 1); unique nonlinear root x* in X certified |
| `eq_03_morse1_krawczyk` | `KrawczykRootWitness` | n=4: K(X) strictly subset int(X) (max contraction ratio 2.5503e-6 < 1); unique nonlinear root x* in X certified |
| `eq_04_morse1_krawczyk` | `KrawczykRootWitness` | n=4: K(X) strictly subset int(X) (max contraction ratio 2.5553e-6 < 1); unique nonlinear root x* in X certified |
| `eq_05_morse1_krawczyk` | `KrawczykRootWitness` | n=4: K(X) strictly subset int(X) (max contraction ratio 2.4988e-6 < 1); unique nonlinear root x* in X certified |
| `eq_06_morse2_krawczyk` | `KrawczykRootWitness` | n=4: K(X) strictly subset int(X) (max contraction ratio 4.5253e-6 < 1); unique nonlinear root x* in X certified |
| `eq_07_morse2_krawczyk` | `KrawczykRootWitness` | n=4: K(X) strictly subset int(X) (max contraction ratio 5.6466e-6 < 1); unique nonlinear root x* in X certified |
| `eq_08_morse2_krawczyk` | `KrawczykRootWitness` | n=4: K(X) strictly subset int(X) (max contraction ratio 5.4362e-6 < 1); unique nonlinear root x* in X certified |
| `eq_09_morse2_krawczyk` | `KrawczykRootWitness` | n=4: K(X) strictly subset int(X) (max contraction ratio 4.4309e-6 < 1); unique nonlinear root x* in X certified |
| `stable_eq00_uniform_sylvester_psd` | `ExactIntegerSylvesterPSD` | Exact Int Sylvester PSD `lossy_5bus_eq00_uniform_lyapunov_psd_x10000` (4x4, 0 float axioms): d1=38486, d2=1389779156, d3=43686088410014, d4=990066448013009307 > 0 |

## One-Command Independent Reproduction

```sh
vexil kernel-check lossy_5bus_pv_powerflow.witness.v1.json --source lossy_5bus_pv_powerflow.vxl
vexil preprint --check preprint.md --witness lossy_5bus_pv_powerflow.witness.v1.json --source lossy_5bus_pv_powerflow.vxl --lean lossy_5bus_pv_powerflow.lean
```
<!-- END VEXIL-VERIFIED -->
<!-- VEXIL-VERIFIED-SHA256: 0c880523462b3f5eb451bcdda8d5560e9379b35f0473ff44bbcb882e70f37981 -->
