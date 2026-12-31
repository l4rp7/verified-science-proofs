# Verified Codimension-3 Degenerate Hopf, Bautin, and Bogdanov-Takens Bifurcations in the Cubic Psychological SIRS Epidemic Model

**Author:** Shlok Bendkule (`ORCID: 0009-0004-8376-4387`)  
**Source Paper:** Wang, Chen, Li, Liu & Li (2025), *Multicycle dynamics and high-codimension bifurcations in SIRS epidemic models with cubic psychological saturated incidence*, [arXiv:2508.03206v2](https://arxiv.org/abs/2508.03206)  
**Domain:** Epidemiology / Mathematical Biology (Nonlinear Dynamical Systems)

## What Is Certified

1. **Codimension-3 Degenerate Hopf (Example 5.38, $a=5/2, b=1/50$):** 65-digit interval Krawczyk enclosure ($\|M\|_\infty \le 6.74 \times 10^{-17}$) of $(x_2^*, c^*, m^*, n^*)$ satisfying $F_{\mathrm{eq}} = B_1 = B_3 = B_5 = 0$, with certified fourth focal value $B_7 \in [152.6912688465263296, 152.6912688465263337] > 0$, non-vanishing unfolding determinant $\det \frac{\partial(B_1,B_3,B_5)}{\partial(a,c,n)} \in [7451.349791216442, 7451.349791216457] > 0$, and coexisting endemic saddle $E_1$ ($x_1^* \approx 0.30075652$).
2. **Codimension-2 Bautin (Example 5.37, $a=-7/20, b=1, n=1/20$):** 65-digit interval Krawczyk enclosure ($\|M\|_\infty \le 1.57 \times 10^{-20}$) with $B_5 \in [15668.7259308216287, 15668.7259308216288] > 0$ and $\det \frac{\partial(B_1,B_3)}{\partial(a,n)} > 140653$.
3. **Codimension-2 Bogdanov-Takens (Figure 7, $a=-3/10, b=1/2, m=2/5$):** 65-digit interval Krawczyk enclosure ($\|M\|_\infty \le 1.83 \times 10^{-24}$) with nondegenerate Kuznetsov normal-form coefficients $a_{\mathrm{BT}} \approx -0.09412 < 0$, $b_{\mathrm{BT}} \approx -0.38356 < 0$.
4. **Authentic Exact-Integer Lyapunov Stability & Global Denominator Positivity:** Two authentic $2 \times 2$ integer Lyapunov pairs ($P A + A^\top P + Q = 0$, $P, Q \succ 0$) in both $a > 0$ and $a < 0$ regimes, plus universal sum-of-squares positivity identities for $D(x) = 1 + ax + bx^3 > 0$ verified in Pure Lean 4.

## Reproducibility (3-Stage Fail-Closed Pipeline)

```bash
# Stage 1: Vexil v4.3.0 (vexil-kernel-1.2)
vexil check sirs_cubic_codim3_hopf.vxl
vexil build sirs_cubic_codim3_hopf.vxl -o /tmp/sirs_bin && /tmp/sirs_bin
vexil kernel-check sirs_cubic_codim3_hopf.witness.v1.json --source sirs_cubic_codim3_hopf.vxl

# Stage 2: Independent 65-digit mpmath.iv + Forward-Mode Interval AD (0 float64, 0 FD)
python3 independent_verify.py

# Stage 3: Pure Lean 4 (v4.33.1, 17/17 theorems, 0 sorry, 0 custom axioms)
lean sirs_cubic_codim3_hopf.lean
```

## Files
- `sirs_cubic_codim3_hopf.vxl` — Vexil v4.3.0 native residual & verification source
- `sirs_cubic_codim3_hopf.witness.v1.json` — 11-step `vexil-kernel-1.2` cryptographic witness (authentic steps only)
- `independent_verify.py` — Independent 65-digit `mpmath.iv` + `IDual` oracle
- `sirs_cubic_codim3_hopf.lean` — Pure Lean 4 v4.33.1 formal proofs (17 theorems)
- `sirs_cubic_codim3_hopf_paper.md` — Formal theorem & enclosure write-up
- `prior_art_audit.md` — 12-source prior-art audit
- `verification_receipt.json` — 4-axis cryptographic verification receipt
- `SHA256SUMS.txt` — Integrity manifest
