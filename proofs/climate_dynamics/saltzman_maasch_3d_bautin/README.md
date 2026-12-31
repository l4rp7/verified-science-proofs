# Certified Finite-$q$ 3D Hopf–Bautin Bifurcation Surface in the Cubic Saltzman–Maasch Paleoclimate Model

**Author:** Shlok Bendkule (ORCID: `0009-0004-8376-4387`)  
**Domain:** Earth / Paleoclimate Dynamics (`arXiv:2508.15206v2`, DOI: `10.1142/S021812742630034X`)  
**Verification Stack:** Vexil `v4.3.0` (`vexil-kernel-1.2`) · 65-digit `mpmath.iv` · Lean 4 `v4.33.1`

## Quick Reproduction

```bash
# Stage 1: Vexil check, native build, and cryptographic kernel-check (10/10 VALID)
vexil check saltzman_maasch_3d_bautin.vxl
vexil build saltzman_maasch_3d_bautin.vxl -o sm_bin && ./sm_bin
vexil kernel-check saltzman_maasch_3d_bautin.witness.v1.json --source saltzman_maasch_3d_bautin.vxl

# Stage 2: Independent 65-digit mpmath.iv oracle (0 float64, 0 finite differences)
python3 independent_verify.py

# Stage 3: Lean 4 v4.33.1 verification (0 sorry, 0 custom axioms)
lean saltzman_maasch_3d_bautin.lean

# Bundle integrity
sha256sum -c SHA256SUMS.txt
```

## Cryptographic Receipts
- `source_sha256`: `2e6705b29ad432c318d9fb60f703a6b4e5c2ab6e430be521e504ea299d16ca7d`
- `witness_sha256`: `875822eac9deda77829aff915fcf096a7b8a07969606ac04422a7981e2b18100`
- Stage 1: `10/10` rules VALID (`1 ExactLinearConservation`, `5 KrawczykRootWitness` 3D coupled systems, `4 ExactIntegerSylvesterPSD (authentic 3x3 Lyapunov stability pairs P, Q with P*J + J^T*P = -Q)`)
- Stage 2: PASS (`65`-digit `mpmath.iv`, `float64_used: false`, `finite_differences_used: false`)
- Stage 3: PASS (`Lean 4 v4.33.1`, `0 sorry`, `0` custom axioms)
