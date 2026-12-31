# Continuous-Time Carrasco Conjecture Counterexample (`nonlinear_control/carrasco_conjecture_lure`)

**Author:** Shlok Bendkule ([ORCID 0009-0004-8376-4387](https://orcid.org/0009-0004-8376-4387))  
**Primary Source:** Juho Bae & Navid Azizan (MIT), *A Negative Answer to the Carrasco Conjecture in Continuous Time*, [arXiv:2612.40107v1](https://arxiv.org/abs/2612.40107) (24 Dec 2026)

## Contents

| File | Description |
| --- | --- |
| `carrasco_conjecture_lure.vxl` | Vexil source verifying Table I interpolation, Nyquist limit, and Routh–Hurwitz checks |
| `carrasco_conjecture_lure.witness.v1.json` | 15-rule `vexil.proof_witness.v1` proof witness (exact linear identities, 6 Krawczyk LHP pole enclosures, and all 6 authentic $4\times 4$ `P_int` & `Q_int` Sylvester PSD checks) |
| `independent_verify.py` | Independent Stage-2 oracle using exact `fractions.Fraction` and 65-digit `mpmath.iv` (zero `float64`, zero finite differences) |
| `carrasco_conjecture_lure.lean` | Self-contained Pure Lean 4 `v4.33.1` proof (0 Mathlib, 0 `sorry`, 0 custom axioms) verifying Table I, $\mathbb{Z}[\mathrm{i}]$ interpolation, Eq. (23) identity, Nyquist limit, Routh–Hurwitz, $7\times 7$ Sylvester resultant, and BOTH $P_{\mathrm{int}}$ and $Q_{\mathrm{int}}$ in exact `P A + A^T P + Q = 0` |
| `carrasco_conjecture_lure_paper.md` | Standalone technical writeup with explicit scope and limitations |
| `prior_art_audit.md` | 12-source literature audit |
| `verification_receipt.json` | Canonical 3-stage verification receipt |
| `SHA256SUMS.txt` | Per-file SHA-256 integrity manifest |

## Reproducing All Three Stages

```bash
# Stage 1: Vexil v4.4.2 kernel verification
vexil check carrasco_conjecture_lure.vxl
vexil kernel-check carrasco_conjecture_lure.witness.v1.json --source carrasco_conjecture_lure.vxl

# Stage 2: Independent 65-digit mpmath.iv & exact Fraction oracle
python3 independent_verify.py

# Stage 3: Pure Lean 4 v4.33.1 kernel verification
lean carrasco_conjecture_lure.lean
```

## Verification Scope

This bundle certifies the exact finite-dimensional algebraic, interpolation, harmonic-duality, coprimality, Nyquist-limit, Routh–Hurwitz, spectral, and Lyapunov pillars of Table I ($r = 10^{-6}$) and Theorem 1 in Bae & Azizan (2026). It does **not** mechanize the infinite-dimensional $L^2$ operator-norm absolute stability proof of Sections IV–VI.
