# Odd von Mises Truss — Finite-Stiffness CEP & Codimension-3 $\mathbb{Z}_2$-BT Transition

- **Domain:** `mechanical_metamaterials`
- **Primary Reference:** Al-Izzi et al., *PNAS* **123**(11), e2531723123 (2026), DOI `10.1073/pnas.2531723123`, `arXiv:2510.14725v1` (SM §III, Eqs. 47–52)
- **Author:** Shlok Bendkule (ORCID: `0009-0004-8376-4387`)

## Key Certified Findings
1. **Exact Finite-$k$ CEP & Existence Threshold:** $\mathrm{d}l_c = \frac{45}{2k-81}$, $(k_c^{\mathrm{o}})^2 = \frac{(k+162)^2}{5(2k-189)(2k-27)}$ exists as a real physical defective Jordan block ($J_{\mathrm{CEP}}^2 = 0$, $J_{12} J_{21} \neq 0$) iff $k > \frac{189}{2} = 94.5$.
2. **Exact $\mathbb{Z}_2$-Takens–Bogdanov Normal Form & Codimension-3 Transition at $k^*$:** $b_{\mathrm{BT}}(k) < 0$ universally for all $k > 94.5$, whereas $a_{\mathrm{BT}}(k)$ flips sign at the unique algebraic stiffness $k^* = 160.714173160988048137\ldots$ (supercritical $-u^3$ for $k > k^*$; subcritical $+u^3$ for $94.5 < k < k^*$).
3. **Dual-Regime Krawczyk & Authentic Integer Lyapunov Certificates:** 1D Krawczyk for $k^*$, 2D Krawczyk for supercritical buckled ($k=1000$) and subcritical coexisting saddle ($k=120$) equilibria, plus 3 authentic $2\times 2$ integer Lyapunov pairs $(P, Q) \succ 0$.

## Reproduction
```bash
# Stage 1: Vexil v4.4.2 + vexil-kernel-1.2
vexil check odd_von_mises_cep.vxl
vexil build odd_von_mises_cep.vxl -o /tmp/odd_von_mises_cep_bin && /tmp/odd_von_mises_cep_bin
vexil kernel-check odd_von_mises_cep.witness.v1.json --source odd_von_mises_cep.vxl

# Stage 2: Independent 65-dps mpmath.iv + exact Fraction oracle
python3 independent_verify.py

# Stage 3: Pure Lean 4 v4.33.1 (zero Mathlib, zero sorry, zero custom axioms)
lean odd_von_mises_cep.lean
```
