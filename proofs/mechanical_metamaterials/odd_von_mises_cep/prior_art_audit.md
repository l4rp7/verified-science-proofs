# 12-Source Prior-Art Audit — Odd von Mises Truss Finite-Stiffness CEP & Codimension-3 Transition

- **Target Model:** Al-Izzi et al., *"Non-reciprocal buckling makes active filaments polyfunctional"*, *PNAS* **123**(11), e2531723123 (Mar 13, 2026), DOI `10.1073/pnas.2531723123`, `arXiv:2510.14725v1` (Oct 16, 2025), Supplemental Material §III Eqs. (47)–(52).
- **Author:** Shlok Bendkule (ORCID: `0009-0004-8376-4387`)
- **Audit Date:** 2027-01-01 (UTC+05:30)

## 12-Source Verification Matrix

| # | Source | Scope Checked | Result |
|---|--------|---------------|--------|
| 1 | arXiv (`cond-mat.soft`, `nlin.CD`, `math.DS`) | `2510.14725v1` + citing preprints (`2607.01603v1`) | SM §III derives Eqs. (47)–(52) and studies the $k \to \infty$ / $k=1000$ supercritical $\mathbb{Z}_2$-BT regime; no closed-form finite-$k$ $(a_{\mathrm{BT}}(k), b_{\mathrm{BT}}(k))$ normal-form derivation, no $k^* \approx 160.714$ codimension-3 transition, and no CAP/Lean 4 proof. |
| 2 | PNAS / Journal SI (`10.1073/pnas.2531723123`) | Main text + Supplemental Material §III | Numerical phase diagrams (Fig. 3, SM Fig. S4 at $k=1000$) and analytical CEP formulas Eqs. (51)–(52); no interval-arithmetic or formal proof. |
| 3 | zbMATH Open | Odd von Mises truss / non-reciprocal buckling / CEP | No formalization or CAP certificate found. |
| 4 | MathSciNet | $\mathbb{Z}_2$-symmetric Bogdanov–Takens in odd elastic trusses | Classical normal form (Carr 1981; Guckenheimer–Holmes §7.3; Kuznetsov) is standard, but not applied to derive the finite-$k$ rational invariants $(a_{\mathrm{BT}}(k), b_{\mathrm{BT}}(k))$ or $k^*$ for Al-Izzi et al. (2026). |
| 5 | PubMed / bioRxiv | Active filaments / non-reciprocal buckling | Only the primary PNAS paper; no CAP/Lean certification. |
| 6 | GitHub | `2510.14725`, `odd von Mises`, `pnas.2531723123` | No Lean 4, Coq, or Vexil proof repositories. |
| 7 | Zenodo | `10.5281/zenodo.17513595` | Contains experimental and numerical data for Al-Izzi et al. only; zero formal proofs or interval-arithmetic witnesses. |
| 8 | Figshare | Odd von Mises truss / non-reciprocal buckling | No CAP or formal proof artifacts. |
| 9 | MathOverflow / Physics.SE | Odd von Mises truss CEP / $k^* \approx 160.714$ | No discussion or derivation of the finite-$k$ $a_{\mathrm{BT}}(k)$ sign reversal. |
| 10 | Local Graveyard & Staged Solutions | `attempted_science_graveyard.json` + 9 staged domains | Fresh domain (`mechanical_metamaterials`); zero overlap with prior 9 domains. |
| 11 | CAP Libraries (INTLAB, RadiiPolynomial.jl, IntervalArithmetic.jl, CAPD) | Odd elasticity / non-reciprocal buckling ODEs | No published validated-numerics proof for this model. |
| 12 | Formal Proof Libraries (Arb/FLINT, MPFI, CoqInterval, Mathlib) | Odd von Mises truss / $\mathbb{Z}_2$-BT normal form | No prior formalization in Lean 4 or Coq. |

## Verdict
**NOVEL & UNCERTIFIED:** First machine-checked (Vexil `vexil-kernel-1.2` + 65-dps `mpmath.iv` + Pure Lean 4 `v4.33.1`) certification of the finite-$k$ CEP manifold of Al-Izzi et al. (*PNAS* 2026) and first rigorous discovery and global uniqueness proof of the finite-stiffness codimension-3 degenerate $\mathbb{Z}_2$-Bogdanov–Takens transition at $k^* = 160.714173160988048\ldots$.
