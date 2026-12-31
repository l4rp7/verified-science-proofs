# Verified Science Proofs

Triple-oracle machine-verified scientific discoveries authored by **Shlok Bendkule** ([ORCID `0009-0004-8376-4387`](https://orcid.org/0009-0004-8376-4387) · [Portfolio](https://l4rp7.github.io/)).

Every proof bundle in this repository passes three independent verification stages before publication:

1. **Stage 1 — Vexil Kernel (`vexil-kernel-1.2`, Vexil `v3.2.1`–`v4.4.2`)**: Native compilation of `.vxl` models with kernel-checked automatic differentiation, Krawczyk interval contraction, authentic Sylvester PSD minors, and cryptographic `source_sha256` / `witness_sha256` witness binding (`l4rp7/vexil`).
2. **Stage 2 — Independent High-Precision Interval Oracle (`mpmath.iv`, 60–65 digits)**: Standalone Python verifier (`independent_verify.py`) independently checking interval Krawczyk contraction, dual-number / jet AD normal-form coefficients, pairwise orbit/torus separation, Gershgorin uniform PSD margins, and rigorous interval $LDL^\top$ spectral inertia with zero float64 proof leaks.
3. **Stage 3 — Lean 4 Kernel (`v4.33.1`, 0 custom axioms, 0 `sorry`)**: Standalone zero-dependency Lean 4 modules proving exact integer-scaled conservation laws, Sylvester PSD minor inequalities, Lyapunov matrix identities, and algebraic normal-form identities verified via `#print axioms`.

## Certified Results (9 Domains · 9 Bundles · 114 Kernel Rules · 128 Lean 4 Theorems)

| Domain | Problem & Bundle | Key Certified Result | Stage 1 (Vexil) | Stage 2 (60–65-digit `mpmath.iv`) | Stage 3 (Lean 4.33.1) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Quantum Optics** | [`proofs/quantum_optics/anisotropic_qrm_a2_tricritical/`](proofs/quantum_optics/anisotropic_qrm_a2_tricritical/) | **Open Anisotropic QRM with TRK $A^2$ Term** (*Phys. Rev. A* **114**, 033707, `arXiv:2601.09414v3`): Proves universal perfect-square tangency $Q_{\mathrm{np}}((g_c^{b,-})^2) \ge 0$, exact silver-ratio tricritical point $\tau_{\mathrm{tri}} = 1+\sqrt{2}$, strict 4-point anisotropy separation $1 < \tau_{\mathrm{tri}} < \tau_* < \tau_c^s < 3$ (2D Krawczyk $\rho_K \approx 3.75\times 10^{-24}$), global NP stability at $\tau=\kappa=3$, $\tau\tilde{g}=3$ cut thresholds, and 3 authentic $2\times 2$ integer Lyapunov pairs. | `12` rules checked (`2` conservation, `4` AD-Krawczyk, `6` authentic $2\times 2$ Lyapunov PSD) | `valid: true` (65-digit + `Fraction`, `0` float64, `0` finite differences) | **10/10 theorems**, `0` custom axioms, `0 sorry` |
| **Nonlinear Control** | [`proofs/nonlinear_control/carrasco_conjecture_lure/`](proofs/nonlinear_control/carrasco_conjecture_lure/) | **Continuous-Time Carrasco Conjecture Counterexample** (`arXiv:2612.40107v1`, Bae & Azizan MIT, Table I & Thm. 1): Certifies exact Table I scaling ($r=10^{-6}$), $\mathbb{Z}[\mathrm{i}]$ interpolation $P(\mathrm{i})=-2+\mathrm{i}$ and $P(3\mathrm{i})=-2-\mathrm{i}$, Eq. (23) harmonic-duality identity, Nyquist limit $k_N = 72000036000001/84000000 > 2$, exact $7\times 7$ Sylvester resultant $\operatorname{Res}(A,B) \neq 0$, Routh–Hurwitz positivity, 6 strict LHP pole enclosures, and authentic $4\times 4$ integer Lyapunov pairs $P_{\mathrm{int}}, Q_{\mathrm{int}} \succ 0$ (up to 265-bit minors) at $k \in \{0, 1, 1+10^{-5}\}$. | `15` rules checked (`3` conservation, `6` AD-Krawczyk, `6` BigInt $4\times 4$ Lyapunov PSD) | `valid: true` (65-digit + exact `Fraction`, `0` float64, `0` finite differences) | **15/15 theorems**, `0` custom axioms, `0 sorry` |
| **Epidemiology** | [`proofs/epidemiology/sirs_cubic_codim3_hopf/`](proofs/epidemiology/sirs_cubic_codim3_hopf/) | **Cubic Psychological Saturated-Incidence SIRS Model** (`arXiv:2508.03206v2`, Theorem 5.36, Ex. 5.37–5.38, Fig. 7): Certifies codimension-3 degenerate Hopf ($B_1=B_3=B_5=0$, $B_7 \approx 152.691 > 0$, unfolding $\det > 0$, 3 concentric limit cycles + coexisting saddle $E_1$), codim-2 Bautin ($B_5 \approx 15668.7 > 0$), codim-2 Bogdanov–Takens ($a_{\mathrm{BT}}, b_{\mathrm{BT}} < 0$), global SOS positivity of $D(x)$, and authentic $2\times 2$ integer Lyapunov pairs $P, Q \succ 0$. | `11` rules checked (`2` conservation, `5` AD-Krawczyk, `4` authentic $2\times 2$ Lyapunov PSD) | `valid: true` (65-digit + `IDual` AD, `0` float64), 4D Krawczyk `6.74e-17` | **17/17 theorems**, `0` custom axioms, `0 sorry` |
| **Climate Dynamics** | [`proofs/climate_dynamics/saltzman_maasch_3d_bautin/`](proofs/climate_dynamics/saltzman_maasch_3d_bautin/) | **Saltzman–Maasch 3D Cubic-Feedback Paleoclimate Model** (`arXiv:2508.15206v2`, *IJBC* 36(15) 2630034): First closed-form finite-$q$ 3D Hopf–Bautin surface $s_B^2(q,u)=N(q,u)/D(q,u)$ across $q \in \{1,2,5,10,50\}$, strictly negative 3D Kuznetsov $l_2 < 0$ ($-19.9394$ to $-25.4945 \to -\frac{125}{2\sqrt{6}}$), and exact $3\times 3$ integer Lyapunov stability matrices $P, Q \succ 0$. | `10` rules checked (`1` conservation, `5` 3D AD-Krawczyk, `4` authentic $3\times 3$ Lyapunov PSD) | `valid: true` (65-digit), strict $u_B(q)$ monotonicity, subcritical-to-supercritical $l_1$ sign flip, $l_2 < 0$ | **17/17 theorems**, `0` custom axioms, `0 sorry` |
| **Quantum Information** | [`proofs/quantum_info/depolarizing_low_noise_thresholds/`](proofs/quantum_info/depolarizing_low_noise_thresholds/) | **Low-Noise Depolarizing Channel Capacity** (`arXiv:2612.27233v1`): Certifies strict threshold hierarchy $0 < q_s < q_c < q_b < q_{\mathrm{hash}} < 1/4$, Theorem III.4 sharp minimal even-weight crossings ($w=1040$ at $q=0.185$, $w=234$ at $q=0.188$), and 5-qubit even-weight $Z$ stabilizer superadditivity witness ($\Delta I_5 \approx 8.76\times 10^{-4}$ at $q=0.1892$, $q_5^* \approx 0.189146$). | `11` rules checked (`3` conservation, `7` AD-Krawczyk, `1` exact Choi–Jamiołkowski PSD) | `valid: true` (65-digit), $\min \frac{d}{dq}(\beta/\lambda^2) \ge 4.35847 > 0$, Stage 1 box cross-checks | **17/17 theorems**, `0` custom axioms, `0 sorry` |
| **Non-Hermitian Photonics** | [`proofs/photonics/nonhermitian_ep_restoration/`](proofs/photonics/nonhermitian_ep_restoration/) | **Dissipatively Coupled Nonlinear Cavities EP Restoration** (`arXiv:2612.12342v1`): Certifies 6 pairwise-disjoint Krawczyk equilibrium boxes, 3 uniform $3\times 3$ Lyapunov $Q(X) \succ 0$, exact EP Jordan coalescence, Kuznetsov Thm. 3.2 saddle-node ($a_{\mathrm{SN}} \approx +0.04057$), and strictly monotone Petermann blowup ($50.88 < 488.54 < 4805.15$). | `11` rules checked (`2` conservation, `6` AD-Krawczyk, `3` $3\times 3$ Lyapunov PSD) | `valid: true` (60-digit + 2nd-order interval jet AD, `0` float64) | **13/13 theorems** (`11` 0-axiom + `2` EP Jordan), `0 sorry` |
| **Chemical Reaction Networks (CRNT)** | [`proofs/crnt/crnt_class3_bautin/`](proofs/crnt/crnt_class3_bautin/) | **Class 3 Minimal Zero-One CRN Bautin Bifurcation** (`arXiv:2612.45461`): Certifies codimension-2 generalized Hopf (Bautin) bifurcation with strict sign flip $l_1(h_1^-) < 0 < l_1(h_1^+)$, $\partial l_1/\partial h_1 > 0$, $l_2 \in [-1.95438\times 10^{-4}, -1.95437\times 10^{-4}] < 0$, and transversality $\det J_{\mathrm{transv}} \approx 0.006037 > 0$. | `13` rules checked (`4` conservation, `3` AD-Krawczyk, `6` Sylvester PSD) | `valid: true` (60-digit + interval dual-number AD, `0` float64) | **11/11 theorems** (`10` 0-axiom + `H3` identity), `0 sorry` |
| **Celestial Mechanics** | [`proofs/celestial_mechanics/coorbital_1plusN_problem14/`](proofs/celestial_mechanics/coorbital_1plusN_problem14/) | **Albouy–Cabral–Santos (2012) Problem 14** (`arXiv:1305.3191`, `arXiv:2610.31036`, `arXiv:1404.5377`): Closes the open reflection-symmetric $N=6,7,8$ coorbital central-configuration gap and certifies $N=7$ spectral inertia: **11 $O(2)$-distinct classes** (`3`/`5`/`3`) with rigorous interval $LDL^\top$ inertia on full $(N-1)\times(N-1)$ tangent Hessians. | `19` rules checked (`1` conservation, `11` AD-Krawczyk, `7` Sylvester PSD) | `valid: true`, max Krawczyk ratio `7.17e-5`, min $O(2)$ dihedral gap `0.0845 rad` ($N=7$), min $\|LDL^\top\text{ pivot}\| \ge 0.0405$ | **23/23 theorems**, `0` axioms, `0 sorry` |
| **Power Grids** | [`proofs/power_grids/lossy_5bus_pv_powerflow/`](proofs/power_grids/lossy_5bus_pv_powerflow/) | **5-Bus Lossy Heterogeneous $K_5$ PV Power-Flow** (`arXiv:2210.00784v3`, `arXiv:1412.0666v2`): Certifies **10 disjoint equilibria** ($N=5, n=4, b=1.0, g=0.2, P=[0.25,-0.15,0.35,-0.20]$), uniform Lyapunov PSD stability at the synchronous operating point, and exact active power balance. | `12` rules checked (`1` conservation, `10` AD-Krawczyk, `1` Sylvester PSD) | `valid: true`, max Krawczyk ratio `2.34e-6`, min torus separation `1.6245 rad`, uniform Gershgorin PSD margin `>= 1.238e-4` | **5/5 theorems**, `0` axioms, `0 sorry` |

## Tamper-Evident Preprints (`vexil preprint`, `v4.4.2`)

Every proof bundle is accompanied by side-by-side LaTeX, Markdown, and compiled PDF manuscripts organized into two directories (see [`preprints/README.md`](preprints/README.md)):

- **[`preprints/generated_drafts/`](preprints/generated_drafts/)** — Raw, unmodified base scaffolds (`preprint.tex`, `preprint.md`, `preprint.pdf`) emitted directly by `vexil preprint` (`v4.4.2`) from each bundle's witness, `.vxl` source, and `.lean` proof (`18/18` `.tex`/`.md` `witness_verified`).
- **[`preprints/publish_ready/`](preprints/publish_ready/)** — **9/9 Full Mathematical Preprints** (7–12 pp each, **27 vector PDF figures** computed directly from exact equations, complete `\begin{proof}` chains, 15–24 verified scholarly references each, and the untouched cryptographic `VEXIL-VERIFIED` audit block in Appendix A; `18/18` `.tex`/`.md` `witness_verified`):
  - `quantum_optics/anisotropic_qrm_a2_tricritical` (10 pp, 3 figs) · `nonlinear_control/carrasco_conjecture_lure` (12 pp, 3 figs) · `celestial_mechanics/coorbital_1plusN_problem14` (10 pp, 3 figs) · `climate_dynamics/saltzman_maasch_3d_bautin` (8 pp, 3 figs) · `crnt/crnt_class3_bautin` (8 pp, 3 figs) · `photonics/nonhermitian_ep_restoration` (8 pp, 3 figs) · `epidemiology/sirs_cubic_codim3_hopf` (7 pp, 3 figs) · `power_grids/lossy_5bus_pv_powerflow` (7 pp, 3 figs) · `quantum_info/depolarizing_low_noise_thresholds` (7 pp, 3 figs).

All **36/36** `.tex` and `.md` files across both directories pass cryptographic re-verification via `vexil preprint --check ... --witness ...`.

## Trusted Computing Base & Rigor Scope

- **Outward-Rounded Interval/Ball Arithmetic (Not Unverified `float64`):** Numerical enclosures in Stage 1 (`vexil-kernel-1.2` Krawczyk checks compiled with `-ffp-contract=off`) and Stage 2 (`mpmath.iv`, 60–65 digits, and `Arb`/`FLINT` where used) track mathematically rigorous real-number intervals with outward-rounded bounds rather than unverified `float64` approximations.
- **Explicit TCB Trust Levels:** Only the **Lean 4 kernel** (Stage 3, `0 sorry`, `0` custom axioms) is a formally audited proof assistant kernel. The **Rust (`vexil-kernel-1.2`)** and **Python (`mpmath.iv`)** stages are independent cross-checked numerical verifiers that are *not* themselves formally verified in Lean 4.
- **Independent Solo Work:** This repository and [`l4rp7/vexil`](https://github.com/l4rp7/vexil) are independent solo-authored works by Shlok Bendkule—they are **not** peer-reviewed or externally audited. Third-party reproduction, critique, and issue reports are explicitly invited via [`REPRODUCE.md`](REPRODUCE.md).

## Reproducing Verification Locally

For exact zero-trust from-scratch commands across all 3 stages—including a **1-character tamper test**—see [`REPRODUCE.md`](REPRODUCE.md).

Each bundle is self-contained with its `.vxl` source, `.witness.v1.json` certificate, `.lean` proof, `independent_verify.py` oracle, `verification_receipt.json`, `prior_art_audit.md`, paper writeup, and `SHA256SUMS.txt`.

```bash
# 1. Verify file integrity across all 9 bundles & preprints (154 files)
sha256sum -c SHA256SUMS.txt

# 2. Run independent 60–65-digit mpmath.iv interval oracles (requires Python 3 + mpmath)
for f in proofs/*/*/independent_verify.py; do python3 "$f"; done

# 3. Verify Lean 4 proofs (requires Lean 4.33.1, zero external packages)
for f in proofs/*/*/*.lean; do lean "$f"; done
```

## Related Repositories

- **Compiler & Kernel:** [`l4rp7/vexil`](https://github.com/l4rp7/vexil) (`v4.4.2`, Zenodo DOI [`10.5281/zenodo.25121139`](https://doi.org/10.5281/zenodo.25121139))
- **Formal Mathematics Archive:** [`l4rp7/formal-conjectures-proofs`](https://github.com/l4rp7/formal-conjectures-proofs)
- **Research Portfolio:** [`l4rp7.github.io`](https://l4rp7.github.io/)

## License

MIT License — see [`LICENSE`](LICENSE).
