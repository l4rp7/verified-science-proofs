# 12-Source Prior-Art Audit — `saltzman_maasch_3d_bautin`

**Target:** Marco Polo García-Rivera, Martha Alvarez-Ramírez & Hildeberto Jardón-Kojakhmetov (2026), *Hopf-Bautin and homoclinic bifurcations in a Saltzman-Maasch model with cubic feedback*, `arXiv:2508.15206v2` / *Int. J. Bifurcation Chaos* 36(15) 2630034 (DOI: `10.1142/S021812742630034X`).  
**Audit Date:** 2026-12-31  
**Verdict:** **CLEAN** — Zero prior closed-form finite-$q$ 3D Bautin certification, interval-arithmetic CAP, or Lean 4 formalization exists for the cubic Saltzman–Maasch model (Eq. 2 of `arXiv:2508.15206v2`).

| # | Source Checked | Result | Notes |
| :---: | :--- | :--- | :--- |
| 1 | **arXiv (`math.DS`, `nlin.CD`, `physics.ao-ph`)** | Primary preprint only (`arXiv:2508.15206v2`) | Analyzes singular limit $q \to \infty$ (2D Eq. 6); finite-$q$ 3D Bautin locus and $l_2$ uncertified. |
| 2 | **zbMATH** | 0 CAP hits | No prior interval-arithmetic or Lean formalization of cubic Saltzman–Maasch Bautin. |
| 3 | **MathSciNet** | 0 CAP hits | Prior works (Engler et al., Nolet, Quinn) use singular perturbation or numerical continuation only. |
| 4 | **PubMed / bioRxiv** | 0 hits | Out of domain; checked for completeness. |
| 5 | **Journal SI (IJBC `10.1142/S021812742630034X`)** | No formal/CAP SI | Analytical singular-limit proofs + numerical phase portraits only. |
| 6 | **GitHub** | 0 hits | No Vexil, Lean 4, or validated-numerics repo for `2508.15206` or 3D Saltzman–Maasch Bautin. |
| 7 | **Zenodo** | 0 hits | No CAP datasets or witnesses. |
| 8 | **Figshare** | 0 hits | No CAP datasets or witnesses. |
| 9 | **MathOverflow / Physics.SE** | 0 hits | No prior resolution posted. |
| 10 | **Local Graveyard & Staged Bundles** | 0 duplicates | Runs #1–#5 covered Power Grids, Celestial Mechanics, CRNT, Non-Hermitian Photonics, and Quantum Information. |
| 11 | **Validated Numerics CAP Libraries** (`INTLAB`, `RadiiPolynomial.jl`, `IntervalArithmetic.jl`, `CAPD`, `Arb`/`FLINT`, `MPFI`, `CoqInterval`) | 0 hits | No existing interval-arithmetic CAP of cubic Saltzman–Maasch 3D Bautin locus. |
| 12 | **Lean 4 / Mathlib Ecosystem** | 0 hits | First Lean 4 formalization of the 3D Saltzman–Maasch Hopf factorization and Bautin brackets. |
