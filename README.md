# Verified Science Proofs

Triple-oracle machine-verified scientific discoveries authored by **Shlok Bendkule** ([ORCID `0009-0004-8376-4387`](https://orcid.org/0009-0004-8376-4387) · [Portfolio](https://l4rp7.github.io/)).

Every proof bundle in this repository passes three independent verification stages before publication:

1. **Stage 1 — Vexil Kernel (`vexil-kernel-1.2`, Vexil `v3.2.1`)**: Native compilation of `.vxl` models with kernel-checked automatic differentiation, Krawczyk interval contraction, Sylvester PSD minors, and cryptographic `source_sha256` / `witness_sha256` witness binding (`l4rp7/vexil`).
2. **Stage 2 — Independent High-Precision Interval Oracle (`mpmath.iv`, 60 digits)**: Standalone Python verifier (`independent_verify.py`) independently checking interval Krawczyk contraction, pairwise orbit/torus separation, Gershgorin uniform PSD margins, and rigorous interval $LDL^\top$ spectral inertia with zero float64 proof leaks.
3. **Stage 3 — Lean 4 Kernel (`v4.33.1`, 0 axioms, 0 `sorry`)**: Standalone zero-dependency Lean 4 modules proving the exact integer-scaled conservation laws and Sylvester leading principal minor inequalities using `#print axioms` with zero axioms.

## Certified Results

| Domain | Problem & Bundle | Key Certified Result | Stage 1 (Vexil) | Stage 2 (60-digit `mpmath.iv`) | Stage 3 (Lean 4.33.1) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Celestial Mechanics** | [`proofs/celestial_mechanics/coorbital_1plusN_problem14/`](proofs/celestial_mechanics/coorbital_1plusN_problem14/) | **Albouy–Cabral–Santos (2012) Problem 14** (`arXiv:1305.3191`): Closes the open reflection-symmetric $N=6,7,8$ coorbital central-configuration gap left by Huangfu & Meng (`arXiv:2610.31036`) and certifies Dobrovolskis (`arXiv:1404.5377`) $N=7$ spectral inertia: **11 $O(2)$-distinct classes** (`3` for $N=6$, `5` for $N=7$, `3` for $N=8$) with rigorous interval $LDL^\top$ inertia on full $(N-1)\times(N-1)$ tangent Hessians. | `19` rules checked (`1` conservation, `11` AD-Krawczyk, `7` Sylvester PSD) | `valid: true`, max Krawczyk ratio `7.17e-5`, min $O(2)$ dihedral gap `0.0845 rad` ($N=7$), min $\|LDL^\top\text{ pivot}\| \ge 0.0405$ | **23/23 theorems**, `0` axioms, `0 sorry` |
| **Power Grids** | [`proofs/power_grids/lossy_5bus_pv_powerflow/`](proofs/power_grids/lossy_5bus_pv_powerflow/) | **5-Bus Lossy Heterogeneous $K_5$ PV Power-Flow** (`arXiv:2210.00784v3`, `arXiv:1412.0666v2`): Certifies **10 disjoint equilibria** ($N=5, n=4, b=1.0, g=0.2, P=[0.25,-0.15,0.35,-0.20]$), uniform Lyapunov PSD stability at the synchronous operating point, and exact active power balance. | `12` rules checked (`1` conservation, `10` AD-Krawczyk, `1` Sylvester PSD) | `valid: true`, max Krawczyk ratio `2.34e-6`, min torus separation `1.6245 rad`, uniform Gershgorin PSD margin `>= 1.238e-4` | **5/5 theorems**, `0` axioms, `0 sorry` |

## Reproducing Verification Locally

Each bundle is self-contained with its `.vxl` source, `.witness.v1.json` certificate, `.lean` proof, `independent_verify.py` oracle, `verification_receipt.json`, `prior_art_audit.md`, paper writeup, and `SHA256SUMS.txt`.

```bash
# 1. Verify file integrity
(cd proofs/celestial_mechanics/coorbital_1plusN_problem14 && sha256sum -c SHA256SUMS.txt)
(cd proofs/power_grids/lossy_5bus_pv_powerflow && sha256sum -c SHA256SUMS.txt)

# 2. Run independent 60-digit mpmath.iv interval oracle (requires Python 3 + mpmath)
python3 proofs/celestial_mechanics/coorbital_1plusN_problem14/independent_verify.py
python3 proofs/power_grids/lossy_5bus_pv_powerflow/independent_verify.py

# 3. Verify Lean 4 proofs (requires Lean 4.33.1, zero external packages)
lean proofs/celestial_mechanics/coorbital_1plusN_problem14/coorbital_1plusN_problem14.lean
lean proofs/power_grids/lossy_5bus_pv_powerflow/lossy_5bus_pv_powerflow.lean
```

## Related Repositories

- **Compiler & Kernel:** [`l4rp7/vexil`](https://github.com/l4rp7/vexil) (Zenodo DOI [`10.5281/zenodo.25121139`](https://doi.org/10.5281/zenodo.25121139))
- **Formal Mathematics Archive:** [`l4rp7/formal-conjectures-proofs`](https://github.com/l4rp7/formal-conjectures-proofs)
- **Research Portfolio:** [`l4rp7.github.io`](https://l4rp7.github.io/)

## License

MIT License — see [`LICENSE`](LICENSE).
