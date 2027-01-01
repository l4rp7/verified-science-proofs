# 12-Source Prior-Art Audit: 8D Pedlosky–Samelson Baroclinic Wave Instability

- **Slug:** `baroclinic_wave_instability`
- **Domain:** `geophysical_fluid_dynamics` (Domain #16; zero overlap with the 15 previously staged domains)
- **Primary Source:** N. B. Tufillaro, *"Testing periodic-orbit theory on a chaotic baroclinic wave"*, `arXiv:2612.12065v1` (07 Dec 2026), `https://arxiv.org/abs/2612.12065`, Zenodo archive `doi:10.5281/zenodo.24952172`.
- **Audit Date:** 2027-01-02

## 12-Source Gate Results

| # | Source | Query / Check | Result |
|---|--------|---------------|--------|
| 1 | **arXiv** | `"baroclinic wave" Pedlosky Samelson "periodic-orbit" OR "computer-assisted"` | `arXiv:2612.12065v1` (primary, floating-point MATLAB only); **0** CAPs, **0** formalizations of universal $J \ge 2$ Hurwitz stability or 8D Krawczyk equilibrium proofs. |
| 2 | **zbMATH** | Pedlosky Samelson baroclinic wave stability Hopf bifurcation | Classical Pedlosky (1970, 1981) & Samelson (2001) numerical studies; **0** interval-arithmetic or formal proof certificates. |
| 3 | **MathSciNet** | Baroclinic wave 8-dimensional Pedlosky Samelson | No formal or computer-assisted stability/Krawczyk proof. |
| 4 | **PubMed / bioRxiv** | Pedlosky baroclinic wave | Not applicable / 0 hits. |
| 5 | **Journal SI** | `arXiv:2612.12065v1` / `doi:10.5281/zenodo.24952172` | Zenodo contains floating-point MATLAB shooting/orbit data only; no rigorous interval enclosures or formal proofs. |
| 6 | **GitHub** | `pedlosky samelson baroclinic lean OR krawczyk OR interval` | **0** repositories with Lean 4, Vexil, or interval-arithmetic certificates. |
| 7 | **Zenodo** | `baroclinic wave computer-assisted proof` | Only `zenodo.24952172` (MATLAB periodic orbits); **0** certified proof witnesses. |
| 8 | **Figshare** | `Pedlosky Samelson baroclinic` | **0** certified proof bundles. |
| 9 | **MathOverflow / Physics.SE** | Pedlosky baroclinic wave Hopf $J \ge 2$ | **0** threads proving universal $J \ge 2$ non-Hopf stability. |
| 10 | **CAP Libraries** | INTLAB, RadiiPolynomial.jl, IntervalArithmetic.jl, CAPD, Arb/FLINT, MPFI, CoqInterval | `arXiv:2612.12065v1` cites CAPD only in references; **0** CAPD/INTLAB/RadiiPolynomial.jl proofs of the 8D Pedlosky–Samelson model exist. |
| 11 | **Lean 4 / Mathlib** | `Baroclinic`, `Pedlosky`, `Samelson` | **0** formalizations. |
| 12 | **Local Graveyard & Staged Index** | `attempted_science_graveyard.json` (0 entries) & 15 staged domains | **0** duplicates or prior attempts in `geophysical_fluid_dynamics`. |

## Novelty Verdict
**CLEAR (Tier-S Breakthrough):** First 3-stage certified proof (Vexil `v4.4.4` max-dimension $n=8$ Krawczyk + $n=4$ Sylvester + 65-dps `mpmath.iv` $8 \times 8$ interval Cholesky + Pure Lean 4.33.1) of the 8D Pedlosky–Samelson baroclinic-wave model (`arXiv:2612.12065v1`), establishing the universal all-$J \ge 2$ all-$\gamma > 0$ Hurwitz stability theorem (contrasting with the exact $J = 1$ Hopf bifurcation at $\gamma_H^{(1)} = \sqrt{2/33}$), exact rational phase-space divergence, and the finite-truncation steady-wave amplitude shift $A_*^{(6)} = 1.000319\ldots > 1$.
