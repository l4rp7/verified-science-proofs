# 12-Source Prior-Art Audit: Cubic Psychological Saturated-Incidence SIRS Model (`arXiv:2508.03206v2`)

**Target Paper:** Henan Wang, Xu Chen, Wenxuan Li, Suli Liu, Huilai Li (25 Sep 2025), *"Multicycle dynamics and high-codimension bifurcations in SIRS epidemic models with cubic psychological saturated incidence"*, `arXiv:2508.03206v2`, DOI `10.48550/arXiv.2508.03206`.  
**Audit Date:** 2026-12-31  
**Outcome:** **CLEAN — ZERO prior computer-assisted proofs, interval-arithmetic enclosures, or Lean 4 formalizations found.**

| # | Source Checked | Query / Scope | Result |
| :--- | :--- | :--- | :--- |
| 1 | **arXiv** | `"2508.03206"` + `"cubic psychological saturated incidence"` + `"codimension 3" SIRS` | Only the target preprint (`arXiv:2508.03206v1/v2`); uses uncertified floating-point roots. |
| 2 | **zbMATH** | `"cubic psychological" SIRS "codimension"` / `"Wang" "Suli Liu" SIRS` | No computer-assisted or validated-numerics certification of Eq. (2.4). |
| 3 | **MathSciNet** | `"SIRS" "cubic" "degenerate Hopf" "three limit cycles"` | Analytic/numerical papers only; no CAP/Krawczyk/Lean proof. |
| 4 | **PubMed / bioRxiv** | `"cubic psychological saturated incidence" SIRS` | No CAP or formal verification artifact. |
| 5 | **Journal SI** | *Journal of Differential Equations* / Elsevier SI search for `2508.03206` | No certified numerical companion code or proof artifact deposited. |
| 6 | **GitHub** | `"2508.03206"` / `"sirs" "codim-3" OR "B7" "limit cycles"` | Zero matching repositories. |
| 7 | **Zenodo** | `"2508.03206"` / `"cubic psychological" SIRS` | Zero matching deposits. |
| 8 | **Figshare** | `"2508.03206"` / `"SIRS" "codimension-3" Hopf` | Zero matching deposits. |
| 9 | **MathOverflow / Physics.SE** | `"cubic psychological" SIRS` / `"degenerate Hopf" "focal value" interval` | No prior solution or CAP for this model. |
| 10 | **Repository Index** | Existing bundles in `l4rp7/verified-science-proofs` | Zero overlap; first Epidemiology / SIRS codim-3 Hopf bundle in the repository. |
| 11 | **CAP Libraries (INTLAB / RadiiPolynomial.jl / IntervalArithmetic.jl / CAPD)** | Search for SIRS cubic psychological incidence or `2508.03206` examples | Not present in any library examples or papers. |
| 12 | **Arb / FLINT / MPFI / CoqInterval / Lean 4** | Search for `sirs` + `hopf` + `bautin` + `bogdanov` formalizations | Zero prior formalizations. |
