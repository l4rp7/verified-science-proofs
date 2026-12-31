# Certified Low-Noise Quantum Capacity Thresholds for the Qubit Depolarizing Channel

**Author:** Shlok Bendkule (ORCID: 0009-0004-8376-4387)  
**Target Paper:** Hassan Khodaiemehr & Chen Feng (15 Dec 2026), *On the Low-Noise Quantum Capacity of the Depolarizing Channel*, `arXiv:2612.27233v1` (DOI: `10.48550/arXiv.2612.27233`)  
**Domain:** Quantum Information Theory  
**Status:** Triple-Oracle Verified (`vexil 4.3.0` + 65-digit `mpmath.iv` + Lean 4 `v4.33.1`)

## What Is Certified

1. **All 4 Threshold Enclosures (width $< 10^{-59}$)** and strict ordering $0 < q_s < q_c < q_b < q_{\mathrm{hash}} < 1/4$:
   - Stabilizer converse: $q_s = (2-\sqrt{3})/4 \approx 0.0669872981077807$
   - CSS converse: $q_c = \frac{3}{4}(1 - \sqrt{2\sqrt{2}-2}) \approx 0.0673652091566590$
   - Plastic-number local-maximality ceiling: $q_b = \frac{3}{4}(2 - \varrho^2) = \frac{3}{4}(1 - \lambda_b) \approx 0.1838417503149804$
   - Hashing threshold: $q_{\mathrm{hash}} \approx 0.1892896249152318$ ($h_{\mathrm{hash}}(q_{\mathrm{hash}}) = 0$)
2. **Formal Lean 4 Proof of Eq. (12) & Plastic-Number Reciprocal Equivalence** (zero `sorry`, zero custom axioms) plus exact integer radical/cubic bracket proofs and all 3 conservation + 7 Sylvester PSD leading minor theorems.
3. **Global Monotonicity & Sharp Theorem III.4 Witnesses:** $\frac{d}{dq}(\beta/\lambda^2) \ge 4.35847 > 0$ on $[0.01, 0.24]$, certifying both $(\beta/\lambda^2)^{1040} > 2082$ at $q=0.185$ ($w=1038$ fails) and $(\beta/\lambda^2)^{234} > 470$ at $q=0.188$ ($w=232$ fails).
4. **Exact 5-Qubit Even-Weight $Z$ Stabilizer Superadditivity Witness at $q = 0.1892$:** $I_c/\ln 2 \approx 0.0025270515 > 5 h_{\mathrm{hash}}(0.1892) \approx 0.0016508798$ ($\Delta I_5 > 8.7617\times 10^{-4}$ bits), plus exact 5-qubit crossover $q_5^* \approx 0.1891460254$.

## Scope Boundary

This artifact certifies the algebraic identities, threshold enclosures, curvature monotonicity, Theorem III.4 sharpness, and 5-qubit superadditivity witness of `arXiv:2612.27233v1`. It does **not** resolve the open global Low-Noise Hashing Conjecture (Conjecture I.1) or formalize the analytic random-walk / Harris-inequality proofs of Theorems III.2, V.12, and V.13 in Lean 4.

## Reproducing All 3 Verification Stages

```bash
# Stage 1: Vexil v4.3.0 (vexil-kernel-1.2)
vexil check depolarizing_low_noise_thresholds.vxl
vexil kernel-check depolarizing_low_noise_thresholds.witness.v1.json --source depolarizing_low_noise_thresholds.vxl

# Stage 2: Independent 65-digit mpmath.iv oracle (0 float64, 0 finite differences)
python3 independent_verify.py depolarizing_low_noise_thresholds.vxl depolarizing_low_noise_thresholds.witness.v1.json verification_receipt.json

# Stage 3: Lean 4 v4.33.1 formal verification (0 sorry, 0 custom axioms)
lean depolarizing_low_noise_thresholds.lean
```
