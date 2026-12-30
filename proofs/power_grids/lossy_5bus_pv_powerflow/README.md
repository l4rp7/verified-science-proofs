# 5-Bus Lossy Heterogeneous $K_5$ PV Power-Flow: Certified Real-Torus Equilibria & Uniform Lyapunov Stability

**Author**: Shlok Bendkule (ORCID: [0009-0004-8376-4387](https://orcid.org/0009-0004-8376-4387))  
**Verifier**: Vexil `v3.2.1` (`vexil-kernel-1.2`) + Independent 60-digit `mpmath.iv` Oracle + Lean 4 `v4.33.1`

## Problem Statement
For a 5-bus all-to-all ($K_5$) lossy heterogeneous PV power-flow network with slack bus $\theta_0 = 0$, susceptance $b = 1.0$, conductance $g = 0.2$, and net injections $P = [0.25, -0.15, 0.35, -0.20]$ (with constant diagonal shunt $G_{ii} V_i^2$ absorbed into $P_i$, matching the algebraic PV form of `arXiv:2210.00784v3` Sec. 2.4):
$$f_i(\theta) = P_i - \sum_{j \ne i} \bigl(b \sin(\theta_i - \theta_j) + g \cos(\theta_i - \theta_j)\bigr) = 0, \quad i \in \{1, 2, 3, 4\}.$$

## Certified Results
1. **Lower Bound of $\ge 10$ Distinct Real-Torus Equilibria on $(\mathbb{S}^1)^4$** *(global exhaustion not claimed)*:
   - All 10 boxes ($r = 10^{-7}$) pass `vexil-kernel-1.2` AD-verified `KrawczykRootWitness` (`rules_checked: 12`, max contraction ratio `5.6466e-6 < 1` under outward Taylor intervals; `2.3370e-6` under 60-digit `mpmath.iv` — difference reflects Vexil's conservative outward Taylor remainder bounds).
   - Pairwise disjointness on $(\mathbb{S}^1)^4$ (mod $2\pi$): minimum $\ell_\infty$ torus separation `1.6245 rad` ($\approx 93.1^\circ$).
   - Advisory Morse-index classification (semi-rigorous float64 Bauer-Fike perturbation check): `1` Morse-0 (`eq_00`), `5` Morse-1 (`eq_01`–`eq_05`), `4` Morse-2 (`eq_06`–`eq_09`).
2. **Uniform Small-Signal Exponential Stability on $X^*_0$ (`eq_00`)**:
   - Exact symmetric integer matrix $M$ (scale $1/10000$) has leading principal minors `38486`, `1389779156`, `43686088410014`, `990066448013009307 > 0`, formally proven in Lean 4 `v4.33.1` (`lossy_5bus_pv_powerflow.lean`, **0 axioms**, **0 `sorry`**).
   - Independent 60-digit `mpmath.iv` Gershgorin margin proves $-\frac{1}{2}(J(\theta) + J(\theta)^\top) - \frac{1}{10000} M \succeq 0$ (row margin $\ge 1.238 \times 10^{-4} > 0$) for all $\theta \in X^*_0$.

## Cryptographic Receipts & Reproduction
- `source_sha256` (`lossy_5bus_pv_powerflow.vxl` raw bytes): `d2b450785dfce3364d11aca32c29cf78625b07d5a00f483b27b4a8f6a44ab509`
- `witness_sha256` (`lossy_5bus_pv_powerflow.witness.v1.json`): `cb8f69cec12d3f8b565006f5c6cd6b2b38761514e9723ee0846c31ddbdbdefa4`
- Note: `module_sha256` inside `lossy_5bus_paper.md` is Vexil's canonical AST hash, distinct from raw file `source_sha256`.

```bash
vexil kernel-check lossy_5bus_pv_powerflow.witness.v1.json --source lossy_5bus_pv_powerflow.vxl
python3 independent_verify.py
lean lossy_5bus_pv_powerflow.lean
```
