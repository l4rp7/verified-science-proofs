# 12-Source Prior-Art Audit — `depolarizing_low_noise_thresholds`

**Target:** Hassan Khodaiemehr & Chen Feng (15 Dec 2026), *On the Low-Noise Quantum Capacity of the Depolarizing Channel*, `arXiv:2612.27233v1` (DOI: `10.48550/arXiv.2612.27233`).  
**Audit Date:** 2026-12-31  
**Verdict:** **CLEAN** — Zero prior Lean 4 formalizations or independent computer-assisted interval-arithmetic proofs (CAP) exist for the thresholds, algebraic identities, sharp even-weight crossings, or 5-qubit witness of `arXiv:2612.27233v1`.

| # | Source Checked | Result | Notes |
| :---: | :--- | :--- | :--- |
| 1 | **arXiv (`quant-ph`, `cs.IT`, `math-ph`)** | Primary preprint only (`arXiv:2612.27233v1`) | Submitted 15 Dec 2026; no companion CAP/Lean proof. Adjacent `arXiv:2608.15870` treats *high-noise* threshold; `arXiv:2612.20408` (Lyu & He, 13 Dec 2026) proves $p^\star \approx 0.14639457$ without Lean/CAP for `2612.27233`. |
| 2 | **zbMATH** | 0 hits | Too recent (15 days old) and no prior CAP of plastic-number ceiling $q_b$. |
| 3 | **MathSciNet** | 0 hits | No indexed review or CAP. |
| 4 | **PubMed / bioRxiv** | 0 hits | Out of domain; checked for completeness. |
| 5 | **Journal SI / Aqora Review** | Explicitly unformalized | Aqora (`https://aqora.io/papers/2612.27233`, 23 Dec 2026) records verbatim: *"All checks of this work were done with AI assistance; there was no human peer review, and no part is formalized in Lean."* |
| 6 | **GitHub** | 0 hits | No Lean 4, Vexil, or interval-arithmetic repo for `2612.27233`. |
| 7 | **Zenodo** | Adjacent only | Jung (22 Dec 2026, `zenodo.org/records/25546798`) bounds classical CSS duality ($q_{\mathrm{CSS}} \approx 0.1328735$), distinct from `2612.27233`. |
| 8 | **Figshare** | 0 hits | No CAP datasets or witnesses. |
| 9 | **MathOverflow / Physics.SE** | 0 hits | No CAP resolution posted. |
| 10 | **Local Graveyard & Staged Bundles** | 0 duplicates | Runs #1–#4 covered Power Grids, Celestial Mechanics, CRNT, and Non-Hermitian Photonics. |
| 11 | **Validated Numerics CAP Libraries** (`INTLAB`, `RadiiPolynomial.jl`, `IntervalArithmetic.jl`, `CAPD`, `Arb`/`FLINT`, `MPFI`, `CoqInterval`) | 0 hits | No existing interval-arithmetic certification of `2612.27233` thresholds or Theorem III.4 sharpness. |
| 12 | **Open Quantum Problems / Lean 4 Ecosystem** | Confirmed open & unformalized | Contrast: `arXiv:2608.28897` (Rényi EoP) was bypassed during Wave 1 scouting specifically because its ancillary files already ship a Lean 4 formalization. |
