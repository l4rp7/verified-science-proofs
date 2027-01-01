# 12-Source Prior-Art Audit — NRSH $O(2)$ Tricritical Turing & Bistability Proof

**Target Paper:** Y. Tateyama, D. Greve, H. Ito, S. Komura, H. Kitahata, and U. Thiele, *"Higher-codimension points as organizing centers in nonreciprocal pattern-forming systems with $O(2)$-symmetry"*, *Chaos* **36**, 073149 (July 2026), DOI `10.1063/5.0326119`, `arXiv:2602.04325v1` (submitted 2026-02-04).  
**Audit Date:** 2027-01-01  
**Author:** Shlok Bendkule (ORCID: `0009-0004-8376-4387`)

## Prior-Art Gate Summary (12 Sources Checked)
| # | Source / Registry | Query Scope | Result |
|---|---|---|---|
| 1 | arXiv (`nlin.PS`, `cond-mat.soft`, `math.DS`) | `2602.04325`, `"nonreciprocal Swift-Hohenberg"`, `"tricritical Turing"` | Primary paper found; **0** follow-up CAPs or closed-form TT parametrizations. |
| 2 | zbMATH Open | Tateyama / Thiele NRSH + `tricritical` / `computer-assisted` | **0** prior CAP or Lean/Coq formalizations. |
| 3 | MathSciNet / AMS | Nonreciprocal Swift–Hohenberg $O(2)$ + `Krawczyk` / `interval` | **0** prior CAPs. |
| 4 | AIP *Chaos* / Journal SI | `10.1063/5.0326119` Table 2 & Appendix C | Table 2 explicitly leaves Tricritical Turing implicit (*"With the exception of the tricritical Turing bifurcation..."*). |
| 5 | PubMed / bioRxiv | Nonreciprocal Swift–Hohenberg + `formal proof` | **0** matches. |
| 6 | GitHub | `2602.04325`, `nonreciprocal swift hohenberg`, `nrsh` + `lean`/`krawczyk` | **0** formal verification repositories. |
| 7 | Zenodo | `2602.04325`, `Tateyama` + `NRSH` | **0** formal proof datasets. |
| 8 | Figshare | `nonreciprocal Swift-Hohenberg` + `verified` | **0** matches. |
| 9 | MathOverflow / Physics.SE | Nonreciprocal Swift–Hohenberg tricritical Turing closed form | **0** matches. |
| 10 | Local Graveyard & 11 Staged Vexil Domains | `attempted_science_graveyard.json` + `staged_solutions/*` | **0** overlap (new 12th domain: `active_matter_patterns`). |
| 11 | Validated-Numerics CAP Libraries (INTLAB, RadiiPolynomial.jl, IntervalArithmetic.jl, CAPD, Arb/FLINT, MPFI) | NRSH one-mode Galerkin / `2602.04325` | **0** prior validated-numerics certificates. |
| 12 | Proof Assistants (Lean 4 / Mathlib, CoqInterval, Isabelle/HOL) | `Nonreciprocal Swift-Hohenberg` / `Dangelmayr-Knobloch` | **0** prior formalizations. |

**Verdict:** Clean prior-art pass (**0** prior computer-assisted proofs, **0** prior Lean 4 formalizations, and the closed-form Tricritical Turing parametrization $\varepsilon_{\mathrm{TT}} = \chi\delta/\sqrt{\chi^2+4\delta^2}$, $\alpha_{\mathrm{TT}} = (\chi^2+2\delta^2)/\sqrt{\chi^2+4\delta^2}$ explicitly resolves the open implicit gap in Table 2 of Tateyama et al. 2026).
