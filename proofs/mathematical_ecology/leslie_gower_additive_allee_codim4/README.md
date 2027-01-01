# Modified Leslie–Gower Additive Allee Codimension-4 Proof Bundle

**Author:** Shlok Bendkule (ORCID: 0009-0004-8376-4387)  
**Domain:** Mathematical Ecology (`mathematical_ecology`)  
**Primary Reference:** X. Wang, K. Wu, L. Zou, *J. Math. Biol.* **93**(2):23 (2026), `arXiv:2505.09126v3`, `doi:10.1007/s00285-026-02447-6`.

## Summary of Certified Results
1. **Corrected Codimension-4 Curve & Theorem 2(iii) Typo Refutation:** Proves $\eta_0(\gamma) = (\gamma^2 + 8\gamma + 8)/D(\gamma)$ (refuting the published `+\beta` typo at $\gamma = 1$, where $\beta_0 = 288/2209 \neq 8$).
2. **Corrected Appendix B Codimension-4 Invariant & Global Nondegeneracy ($\forall \gamma > 0$):** Proves over $\mathbb{Q}(\gamma)$ that $w_{31} \equiv 0$, $m_{20} < 0$, and $w_{41} = -D^3 / [8(\gamma+1)^3(\gamma+2)^2(\gamma+4)] < 0$, yielding $N_{\mathrm{exact}}(1)/N_{\mathrm{paper}}(1) = 19200/21409$ (11.5% Appendix B error) and ruling out any codimension-5 nilpotent cusp on $\gamma > 0$.
3. **$\alpha = \beta$ Codimension-3 Global Nondegeneracy:** Proves $\bar{M}(\gamma) > 0$ and $d_{20}^*(\gamma) < 0$ for all $\gamma > 0$.
4. **Multi-Limit-Cycle Equilibria & Authentic Lyapunov Stability:** 5 Krawczyk 2D enclosures across Fig. 6, Remark 1a (exact weak focus $E_2^* = (1/10, 3/25)$), and Fig. 8, plus 3 authentic exact-integer Lyapunov pairs ($P J_{\mathrm{int}} + J_{\mathrm{int}}^\top P + Q_{\mathrm{int}} = 0$, $P \succ 0, Q \succ 0$).

## Reproducibility (3-Stage Fail-Closed Pipeline)
```bash
# Stage 1: Vexil v4.4.4 (vexil-kernel-1.2, 14/14 rules)
vexil check leslie_gower_additive_allee_codim4.vxl
vexil kernel-check leslie_gower_additive_allee_codim4.witness.v1.json --source leslie_gower_additive_allee_codim4.vxl

# Stage 2: Independent 65-dps mpmath.iv + Fraction + QQ(gamma) oracle
python3 independent_verify.py

# Stage 3: Pure Lean 4 v4.33.1 (15/15 theorems, 0 sorry)
lean leslie_gower_additive_allee_codim4.lean

# Bundle integrity
sha256sum -c SHA256SUMS.txt
```
