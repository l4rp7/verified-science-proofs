# Preprints & Verification Notes (`v0.4.0`)

This directory separates raw machine-generated scaffolds from edited human-readable manuscripts across all 8 verified scientific domains:

- **`generated_drafts/`** — Unmodified scaffolds generated directly by `vexil preprint` (`vexil 4.4.2`). Every `.tex` and `.md` file passes `vexil preprint --check --witness` (`16/16 witness_verified`).
- **`publish_ready/`** — Edited manuscripts with mathematical derivations in the main body and the untouched cryptographic `VEXIL-VERIFIED` audit block placed in **Appendix A** (`16/16 witness_verified`):
  - **2 Full arXiv-Grade Preprints (10–12 pp, 3 vector PDF figures each, complete `\begin{proof}` chains, 15–24 scholarly references):**
    - `publish_ready/nonlinear_control/carrasco_conjecture_lure/preprint.pdf` (12 pp)
    - `publish_ready/celestial_mechanics/coorbital_1plusN_problem14/preprint.pdf` (10 pp)
  - **6 Companion Verification Notes (4–5 pp, derivation-first summaries + Appendix A audit):**
    - `climate_dynamics/saltzman_maasch_3d_bautin`
    - `crnt/crnt_class3_bautin`
    - `epidemiology/sirs_cubic_codim3_hopf`
    - `photonics/nonhermitian_ep_restoration`
    - `power_grids/lossy_5bus_pv_powerflow`
    - `quantum_info/depolarizing_low_noise_thresholds`
