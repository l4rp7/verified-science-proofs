# 12-Source Prior-Art Audit — 3-Parameter FitzHugh–Nagumo Hopf Criticality, Bautin Curve & Codimension-3 DZ Point

- **Primary Source:** Alexandre A. P. Rodrigues & Nasrin Sadri, *"FitzHugh-Nagumo equation: bifurcations, slow-fast system and dynamics near infinity"*, `arXiv:2507.01623v4` (31 May 2026), System (3.1), Theorem 3.4(5), Remark 3.6, Remark 3.13 (`https://arxiv.org/html/2507.01623v4`).
- **Author:** Shlok Bendkule (ORCID: `0009-0004-8376-4387`)
- **Audit Date:** 2027-01-01 (UTC+05:30)

## 12-Source Verification Matrix

| # | Source | Scope Checked | Result |
|---|--------|---------------|--------|
| 1 | arXiv (`math.DS`, `q-bio.NC`, `nlin.CD`) | `2507.01623v4` + citing preprints | Explicitly leaves Case C Hopf criticality open (Remark 3.13), relies on Maple numerical evaluation near $c^\star \approx 1.315$ in Theorem 3.4(5), and leaves the codim-3 $\mathbb{Z}_2$-DZ point at $(0,1,1)$ outside scope (Remark 3.6). |
| 2 | Journal / AIP Chaos | Adjacent FHN bifurcation papers (e.g., *Chaos* 34, 123171, 2024) | No formalization or CAP certification of `arXiv:2507.01623v4` Remarks 3.6 / 3.13 or exact $L_2(b) = -5b^6/(288(1-b)(2b-1)^(5/2))$. |
| 3 | zbMATH Open | 3-parameter FHN Bautin / $\ell_2$ / DZ point | No prior Lean 4 or Vexil proof. |
| 4 | MathSciNet | FitzHugh–Nagumo Bautin / Takens–Bogdanov | Classical planar Hopf/Bautin theory is standard, but no machine-checked proof of the global $L_2(b) < 0$ formula and Case A/C dichotomy for System (3.1) exists. |
| 5 | PubMed / bioRxiv | FitzHugh–Nagumo Hopf criticality / Lean 4 | No formal proof artifacts. |
| 6 | GitHub | `2507.01623`, `FHN Bautin Lean`, `FitzHugh-Nagumo Krawczyk` | No Lean 4, Coq, or Vexil repositories targeting System (3.1) bifurcation classification. |
| 7 | Zenodo | `23856551` (`FHN-ThresholdCert`, Nov 2026) | Certifies firing thresholds/periodic orbits, NOT `arXiv:2507.01623v4` Case C Hopf criticality, Bautin $L_2$, or codim-3 DZ normal form. |
| 8 | Figshare | FitzHugh–Nagumo CAP / Bautin | No prior formalization. |
| 9 | MathOverflow / Physics.SE | FHN $L_2 = -5b^6/(288(1-b)(2b-1)^(5/2))$ | No prior derivation or formal proof. |
| 10 | Local Graveyard & Staged Solutions | `attempted_science_graveyard.json` + 10 staged domains | Fresh domain (`computational_neuroscience`); zero overlap with prior 10 domains. |
| 11 | CAP Libraries (INTLAB, RadiiPolynomial.jl, IntervalArithmetic.jl, CAPD) | FHN periodic orbits (`arXiv:2202.13326v1`) | Covers Hopf bubbles / periodic orbits, not `arXiv:2507.01623v4` Remarks 3.6 / 3.13 or Theorem 3.4(5). |
| 12 | Formal Proof Libraries (Arb/FLINT, MPFI, CoqInterval, Mathlib) | FitzHugh–Nagumo ODE | Zero prior Lean 4 / Coq formalization. |

## Verdict
**NOVEL & UNCERTIFIED:** First machine-checked (Vexil `v4.4.3` / `vexil-kernel-1.2` + 65-dps `mpmath.iv` + Pure Lean 4 `v4.33.1`) complete resolution of Remark 3.13, Theorem 3.4(5), and Remark 3.6 of Rodrigues & Sadri (`arXiv:2507.01623v4`, May 2026).
