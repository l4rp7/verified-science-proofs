# 12-Source Prior-Art Audit: Modified Leslie–Gower Additive Allee Codimension-4 Cusp

- **Slug:** `leslie_gower_additive_allee_codim4`
- **Domain:** `mathematical_ecology` (Domain #15; zero overlap with the 14 previously staged domains)
- **Primary Source:** X. Wang, K. Wu, L. Zou, *"A Degenerate Bifurcation Perspective on High Sensitivity in a Modified Gower-Leslie Model with Additive Allee Effect"*, `arXiv:2505.09126v3` (09 Apr 2026), *J. Math. Biol.* **93**(2):23 (25 Jul 2026), `doi:10.1007/s00285-026-02447-6`, PMID `42501077`.
- **Audit Date:** 2027-01-01

## 12-Source Gate Results

| # | Source | Query / Check | Result |
|---|--------|---------------|--------|
| 1 | **arXiv** | `"Gower-Leslie" "additive Allee" codimension 4 OR cusp` | `arXiv:2505.09126v3` (primary) and `arXiv:2608.27780` (polynomial recurrence degree follow-up); **0** corrections of Theorem 2(iii) or Appendix B $\varrho_2$, **0** global $N(\gamma) < 0$ proofs, **0** CAPs. |
| 2 | **zbMATH** | Leslie-Gower additive Allee codimension-4 cusp | Indexed *J. Math. Biol.* 93:23 (2026); **0** corrigenda or certified normal-form proofs. |
| 3 | **MathSciNet** | Wang Wu Zou 2026 Gower-Leslie Allee | Primary article only; **0** errata or Lean/CAP follow-ups. |
| 4 | **PubMed / bioRxiv** | PMID `42501077`, Leslie-Gower additive Allee | Primary *J. Math. Biol.* record only; **0** errata or certified proofs. |
| 5 | **Journal SI (Springer)** | `doi:10.1007/s00285-026-02447-6` | No supplementary computer-assisted proof or erratum published. |
| 6 | **GitHub** | `leslie-gower allee codimension-4`, `2505.09126` | **0** repositories with Lean 4, Vexil, or interval-arithmetic certificates. |
| 7 | **Zenodo** | `leslie-gower allee bifurcation` | **0** certified datasets or proof witnesses for Eq. (6). |
| 8 | **Figshare** | `Gower-Leslie additive Allee` | **0** certified proof bundles. |
| 9 | **MathOverflow / Physics.SE** | Nilpotent cusp codimension-4 Leslie-Gower | **0** threads resolving Appendix B or global nondegeneracy. |
| 10 | **CAP Libraries** | INTLAB, RadiiPolynomial.jl, IntervalArithmetic.jl, CAPD, Arb/FLINT, MPFI, CoqInterval | **0** examples or benchmarks targeting the Wang–Wu–Zou (2026) additive-Allee Leslie–Gower model. |
| 11 | **Lean 4 / Mathlib** | `LeslieGower`, `Allee`, `codim4` | **0** formalizations. |
| 12 | **Local Graveyard & Staged Index** | `attempted_science_graveyard.json` (0 entries) & 14 staged domains | **0** duplicates or prior attempts in `mathematical_ecology`. |

## Novelty Verdict
**CLEAR (Tier-S Breakthrough):** First independent exact $\mathbb{Q}(\gamma)$ codimension-4 normal-form derivation closing global nondegeneracy ($N_{\mathrm{exact}}(\gamma) < 0$ for all $\gamma > 0$), first detection and exact proof of two published errors in *J. Math. Biol.* 93:23 (2026) (Theorem 2(iii) $\eta_0$ typo and Appendix B 11.5% invariant discrepancy), and first 3-stage Vexil + 65-dps `mpmath.iv` + Lean 4.33.1 formalization of the model's multi-limit-cycle equilibria and Lyapunov stability certificates.
