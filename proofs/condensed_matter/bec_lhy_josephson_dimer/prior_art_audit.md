# 12-Source Prior-Art & Novelty Audit: `bec_lhy_josephson_dimer`

**Target:** Exact fold-of-pitchfork boundary $\kappa_{\max} = \frac{16 q^3}{243 g^2}$, exact codimension-2 tricritical point $\kappa_{\mathrm{TC}} = \frac{64 q^3}{2197 g^2}$, universal $\pi$-phase supercriticality (resolving an internal caption-vs-text contradiction), certified saddle-node correction $N_s = 0.876201628\ldots$ (correcting Fig. 6b's `0.876157` while matching Sec. III.2's `0.8762`), and Hamiltonian Hessian stability for the 2D BEC LHY Josephson dimer (`arXiv:2602.05001v2`, Sec. III).

| # | Source | Search Scope | Result |
|---|---|---|---|
| 1 | arXiv (`cond-mat.quant-gas`, `nlin.CD`) | 2D BEC LHY Josephson dimer pitchfork/tricritical/saddle-node CAP | Only `arXiv:2602.05001v2` (qualitative Fig. 7 strong-$\kappa$ disappearance and numerical thresholds; no closed-form $\kappa_{\max}$ or $\kappa_{\mathrm{TC}}$, no CAP) |
| 2 | zbMATH Open | BEC Josephson dimer LHY formal proof / interval arithmetic | 0 prior formal or CAP results |
| 3 | MathSciNet / AMS | LHY two-mode BEC bifurcation CAP | 0 prior formal or CAP results |
| 4 | Physical Review A / Letters / Optics | Smerzi (1997), Raghavan (1999), Otajonov & Abdullaev (2026) | Classical 2-mode mean-field Josephson only; 0 CAPs or closed-form $\kappa_{\mathrm{TC}} = 64 q^3/(2197 g^2)$ for LHY $n^{3/2}$ dimer |
| 5 | Journal SI (`arXiv:2602.05001v2` HTML) | Full Sec. III (Eqs. 4–5, 12–14, Figs. 6–7) | Verified Fig. 6b `0.876157` vs. Sec. III.2 `0.8762`, Fig. 6c caption (supercritical) vs. text (subcritical) contradiction, and missing closed-form $\kappa_{\max}, \kappa_{\mathrm{TC}}$ |
| 6 | GitHub | `lhy` + `josephson` + `krawczyk` / `lean4` | 0 repositories |
| 7 | Zenodo | BEC LHY Josephson dimer verification witness | 0 records |
| 8 | Figshare | 2D BEC Josephson CAP | 0 records |
| 9 | Physics.SE / MathOverflow | LHY BEC Josephson tricritical point | 0 prior derivations |
| 10 | Local Graveyard (`attempted_science_graveyard.json`) | Prior Vexil runs #1–#13 | Fresh domain (`condensed_matter`, domain #14), 0 overlap |
| 11 | CAP Libraries (INTLAB, RadiiPolynomial.jl, IntervalArithmetic.jl, CAPD, Arb/FLINT, MPFI, CoqInterval) | LHY BEC dimer bifurcation certification | 0 prior entries |
| 12 | Lean 4 / Mathlib | BEC Josephson dimer formalization | 0 prior formalizations |

**Verdict:** Cleared 12/12 prior-art gates. First-ever computer-assisted + Pure Lean 4 proof for the 2D BEC LHY Josephson dimer with two new exact closed-form phase-diagram boundaries, resolution of the $\pi$-phase supercriticality contradiction, and a verified digit-level correction to Fig. 6b's $N_s$.
