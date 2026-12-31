# 12-Source Prior-Art Audit: Open Anisotropic Quantum Rabi Model with TRK $A^2$ Term

- **Target Paper:** Jun-Ling Wang, Yi-Bo Liu, and Qing-Hu Chen (Zhejiang University), *Emergence of Rich Dissipative Phases in the Anisotropic Quantum Rabi Model Driven by the $A^2$ Term*, *Phys. Rev. A* **114**, 033707 (8 Sep 2026), DOI `10.1103/qscb-5mtc`, [`arXiv:2601.09414v3`](https://arxiv.org/abs/2601.09414) / [Phys. Rev. A 114, 033707](https://link.aps.org/doi/10.1103/qscb-5mtc).
- **Audit Date:** 2026-12-31

## 12-Source Screening Result
Checked across arXiv (`quant-ph`, `cond-mat`, `math-ph`), APS/Phys. Rev. A SI, zbMATH, MathSciNet, PubMed/bioRxiv, GitHub, Zenodo, Figshare, MathOverflow/Physics.SE, internal prior-verification registry, and validated-numerics / proof-assistant libraries (`INTLAB`, `RadiiPolynomial.jl`, `IntervalArithmetic.jl`, `CAPD`, `Arb/FLINT`, `MPFI`, `CoqInterval`, `Lean 4`/`Mathlib`, `Isabelle`).
- **Prior CAP / Interval Proof / Lean 4 Formalization Found:** **0**
- **Novel Contributions Beyond the Paper:**
  1. Universal exact perfect-square tangency identity $Q_{\mathrm{np}}((g_c^{b,-})^2) = [\tilde{\gamma}(\tau-1)(2\kappa-(\tau+1)^2) + 2(\tau+1)(\kappa-\tau)]^2 / (4\kappa^2(\tau-1)^2) \ge 0$.
  2. Exact closed-form silver-ratio tricritical point $(\tau_{\mathrm{tri}}, \tilde{g}_{\mathrm{tri}}) = (1+\sqrt{2},\, \frac{1}{2}\sqrt{1+\sqrt{2}})$ at $(\kappa=3, \tilde{\gamma}=1/2)$ (paper reported 3-decimal (4-significant-figure) `2.414`).
  3. Exact zero-axiom Lean 4 proof of strict 4-point separation $1 < \tau_{\mathrm{tri}} < \tau_* < \tau_c^s < 3$ and global normal-phase stability $4Q_{\mathrm{np}}(3, \tilde{g}) = 1 + 4(1 - 4\tilde{g}^2)^2 \ge 1 > 0$.
  4. Authentic $2\times 2$ integer Lyapunov stability pairs $(P_{\mathrm{int}}, Q_{\mathrm{int}})$ across all 3 normal-phase regimes (low-coupling, re-entrant high-coupling, and superradiant-free $\tau=3$).
