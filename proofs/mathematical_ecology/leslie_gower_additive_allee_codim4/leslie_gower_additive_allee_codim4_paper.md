# Modified Leslie–Gower Predator–Prey Model with Additive Allee Effect: Exact Codimension-4 Cusp Invariant Correction, Global Nondegeneracy, and Multi-Limit-Cycle Stability

**Author:** Shlok Bendkule (ORCID: 0009-0004-8376-4387)  
**Target Domain:** Mathematical Ecology (`mathematical_ecology`)  
**Primary Frontier Reference:** X. Wang, K. Wu, L. Zou, *"A Degenerate Bifurcation Perspective on High Sensitivity in a Modified Gower-Leslie Model with Additive Allee Effect"*, `arXiv:2505.09126v3` (09 Apr 2026), published in *Journal of Mathematical Biology* **93**(2):23 (25 Jul 2026), `doi:10.1007/s00285-026-02447-6` (PMID `42501077`).  
**Verification Stack:** Vexil `v4.4.4` (`vexil-kernel-1.2`, 14/14 rules) + Independent 65-dps `mpmath.iv` / exact `Fraction` / `QQ(gamma)` oracle + Pure Lean 4 `v4.33.1` (15/15 theorems, 0 `sorry`, standard/zero axioms only).

---

## 1. Governing System

The modified Leslie–Gower predator–prey system with an additive Allee effect in the prey (Wang, Wu, and Zou, *J. Math. Biol.* 93:23, 2026, Eq. 6) is
$$\dot{x} = x(1 - x) - \gamma x y - \frac{\beta x}{x + \alpha}, \qquad \dot{y} = \delta y \left(1 - \frac{y}{x + \eta}\right), \qquad \alpha, \beta, \gamma, \delta, \eta > 0.$$
Under the positive time rescaling $dt = (x + \alpha)(x + \eta)\,d\tau$, the system becomes the polynomial vector field (Eq. 7) on $\{x > 0, y > 0\}$:
$$\frac{dx}{d\tau} = x(x + \eta)\bigl[(1 - x - \gamma y)(x + \alpha) - \beta\bigr], \qquad \frac{dy}{d\tau} = \delta y(x + \alpha)(x + \eta - y).$$

---

## 2. Main Verified Results

### Theorem A (Exact Codimension-4 Curve & Refutation of Theorem 2(iii) Typo)
Define $D(\gamma) := 4\gamma^3 + 19\gamma^2 + 20\gamma + 4 > 0$ for all $\gamma > 0$. The unique positive codimension-4 nilpotent cusp manifold of Eq. (6) is parameterized for all $\gamma > 0$ by
$$\alpha_0(\gamma) = \frac{(\gamma+2)^2}{D(\gamma)}, \qquad \beta_0(\gamma) = \frac{4(\gamma+1)^3(\gamma+2)^2}{D(\gamma)^2}, \qquad \delta_0(\gamma) = \frac{\gamma^2(\gamma+2)}{D(\gamma)}, \qquad \eta_0(\gamma) = \frac{\gamma^2 + 8\gamma + 8}{D(\gamma)},$$
with $1 - \gamma \eta_0(\gamma) = \frac{(\gamma+1)(\gamma+2)(3\gamma+2)}{D(\gamma)} > 0$, positive interior equilibrium
$$E^*(\gamma) = \left(\frac{\gamma(\gamma+2)}{D(\gamma)},\; \frac{2(\gamma+1)(\gamma+4)}{D(\gamma)}\right),$$
and nilpotent Jacobian ($\operatorname{Tr} J(E^*) = \det J(E^*) = 0$, $J_{11} = -J_{22} = \delta_0$, $J_{12} = -\gamma x^* = -\delta_0$, $J_{21} = \delta_0$).

- **Published Typo Caught:** Theorem 2(iii) of *J. Math. Biol.* 93:23 (2026) prints $\eta_0 = \frac{\gamma^2 + 8\gamma + \beta}{D(\gamma)}$ (`+\beta` instead of `+8`). At $\gamma = 1$, $\beta_0 = 288/2209 \neq 8$, which violates the nilpotent equilibrium condition (formalized in Lean 4 `codim4_thm2iii_typo_refutation`).

### Theorem B (Correction of Appendix B Codimension-4 Invariant & Global Nondegeneracy / No Codimension-5 Cusp)
Reducing Eq. (6) around $E^*(\gamma)$ to the canonical orbital nilpotent cusp normal form $\dot{u} = v$, $\dot{v} = m_{20} u^2 + u^2 v(w_{21} + w_{31} u + w_{41} u^2 + \cdots)$ over the exact rational function field $\mathbb{Q}(\gamma)$ through cusp weight 11 (verified gauge-invariant across three independent orbital rescaling gauges `fv = 0, 1, -2/5` and 8 rational $\gamma$ values) proves that for **all $\gamma > 0$**:
$$m_{20}(\gamma) = -\frac{\gamma^3(\gamma+2)}{2 D(\gamma)} < 0, \qquad w_{31}(\gamma) \equiv 0, \qquad w_{41}(\gamma) = -\frac{D(\gamma)^3}{8(\gamma+1)^3(\gamma+2)^2(\gamma+4)} < 0.$$
Consequently, the exact dimensionless codimension-4 Bogdanov–Takens cusp invariant is
$$N_{\mathrm{exact}}(\gamma) = \frac{w_{41}(\gamma)}{\sqrt{-m_{20}(\gamma)}} = -\frac{\sqrt{2}\,D(\gamma)^{7/2}}{8\,\gamma^{3/2}(\gamma+1)^3(\gamma+2)^{5/2}(\gamma+4)} < 0 \qquad (\forall\,\gamma > 0).$$

- **Published Appendix B Formula Error Caught (11.5% Discrepancy):** Evaluating Appendix B's published $\varrho_2$ formula at $\gamma = 1$ ($D=47$, $\eta_0 = 17/47$) yields $N_{\mathrm{paper}}(1) = -\frac{2222746607\sqrt{282}}{165888000} \approx -225.0088183565$, whereas the true invariant is $N_{\mathrm{exact}}(1) = -\frac{103823\sqrt{282}}{8640} \approx -201.7922047945$. Their exact rational ratio is $N_{\mathrm{exact}}(1)/N_{\mathrm{paper}}(1) = 19200 / 21409 \neq 1$ (a 10.32% shortfall relative to $N_{\mathrm{paper}}$, or 11.51% overestimate by Appendix B; verified in Lean 4 `codim4_appendixB_discrepancy_gamma1`).
- **Global Nondegeneracy Closed:** Because $D(\gamma) > 0$, $m_{20}(\gamma) < 0$, and $w_{41}(\gamma) < 0$ for every $\gamma > 0$ (proved for all rational $\gamma = p/q > 0$ in Lean 4 `codim4_w41_strictly_negative` and `codim4_m20_strictly_negative`, and algebraically over $\mathbb{Q}(\gamma)$ for all $\gamma > 0$), $N_{\mathrm{exact}}(\gamma)$ never vanishes on $\gamma > 0$. This closes the unproved nondegeneracy gap ($N \neq 0$) in *J. Math. Biol.* 93:23 (2026) and rules out any codimension-5 nilpotent cusp anywhere on the positive branch.

### Theorem C (Codimension-3 $\alpha = \beta$ Manifold Global Nondegeneracy)
Along the Theorem 3 / Lemma 7 codimension-3 branch ($\alpha = \beta$), both $\bar{M}(\gamma)$ (positive factor $8 + 7\gamma > 0$) and $d_{20}^*(\gamma) = -\frac{\gamma^3(\gamma+2)}{8(\gamma+1)^3} < 0$ are strictly nonzero for all $\gamma > 0$ (formalized in Lean 4 `codim3_alpha_eq_beta_nondegenerate`).

### Theorem D (Certified Multi-Limit-Cycle Equilibria & Authentic Exact-Integer Lyapunov Certificates)
1. **5 Certified 2D Krawczyk Equilibrium Enclosures** (radius $r = 10^{-8}$, contraction $\|M\|_\infty < 9 \times 10^{-8}$) across the three published multi-limit-cycle regimes of Wang–Wu–Zou (2026):
   - **Fig. 6** ($\alpha = 49/361$, $\beta = 12250/130321$, $\gamma = 3/2$, $\delta = 63/722$, $\eta = 886029/3610000$): hyperbolic saddle $E_1^* \approx (0.0471842039, 0.2926216001)$ ($\det \le -1.2737\times 10^{-3}$) and stable hyperbolic focus $E_2^* \approx (0.0698192864, 0.3152566825)$ (uniform box-Lyapunov PD, $\operatorname{Tr} \le -1.750\times 10^{-3}$).
   - **Remark 1a** ($\alpha = 8/625$, $\beta = 19881/781250$, $\gamma = 281/50$, $\delta = 1/10$, $\eta = 1/50$): exact rational weak focus $E_2^* = (1/10, 3/25)$ ($\operatorname{Tr} J = 0$, $\det J = 231/5000 > 0$, Lean 4 `rem1a_exact_weak_focus`) coexisting with certified saddle $E_1^* \approx (0.0212785498, 0.0412785498)$ ($\det \le -3.2540\times 10^{-2}$).
   - **Fig. 8** ($\alpha = 19/1000$, $\beta = 21/1000$, $\gamma = 73/10$, $\delta = 1/10$, $\eta = 1/50$): certified saddle $E_1^* \approx (0.0075325880, 0.0275325880)$ ($\det \le -1.6218\times 10^{-2}$) coexisting with weakly attracting focus $E_2^* \approx (0.0763589783, 0.0963589783)$ (uniform box-Lyapunov PD, $\operatorname{Tr} \le -1.679\times 10^{-5}$, $\det \ge 4.5744\times 10^{-2}$).
2. **3 Authentic Exact-Integer Lyapunov Pairs** satisfying $P J_{\mathrm{int}} + J_{\mathrm{int}}^\top P + Q_{\mathrm{int}} = 0$ with $P \succ 0$, $Q \succ 0$ (verified in both `vexil-kernel-1.2` via `ExactIntegerSylvesterPSD` and Lean 4 `lyap_A/B/C_*`):
   - **Pair A (Post-Hopf near Remark 1a, $\delta = 11/100$, $E^* = (1/10, 3/25)$):** $500 J = \begin{pmatrix} 50 & -281 \\ 55 & -55 \end{pmatrix}$, $P = \begin{pmatrix} 18755 & -18205 \\ -18205 & 94166 \end{pmatrix}$, $Q = 127050\,I_2$.
   - **Pair B (Codim-4 unfolding at $\gamma = 1$, $\alpha = 9/47$, $\beta = 14111/110450$, $\delta = 1/10$, $\eta = 17/47$, $E^* = (1/10, 217/470)$):** $1370 J = \begin{pmatrix} 69 & -137 \\ 137 & -137 \end{pmatrix}$, $P = \begin{pmatrix} 23427 & -14111 \\ -14111 & 16423 \end{pmatrix}$, $Q = 633488\,I_2$.
   - **Pair C ($\alpha = \beta = 3/20$ manifold, $\gamma = 1$, $\delta = 1/4$, $\eta = 1/8$, $E^* = (1/4, 3/8)$):** $64 J = \begin{pmatrix} -1 & -16 \\ 16 & -16 \end{pmatrix}$, $P = \begin{pmatrix} 784 & -240 \\ -240 & 529 \end{pmatrix}$, $Q = 9248\,I_2$.

---

## 3. Scope & Honest Limitations

- **Certified:** Exact codimension-4 parameter curve and Theorem 2(iii) typo refutation, exact $\mathbb{Q}(\gamma)$ codimension-4 orbital normal form through cusp weight 11, correction of the Appendix B $\varrho_2$ invariant (11.5% error at $\gamma = 1$), global nondegeneracy ($N_{\mathrm{exact}}(\gamma) < 0$ for all $\gamma > 0$, ruling out codimension-5 cusps), $\alpha = \beta$ codimension-3 global nondegeneracy, 5 Krawczyk 2D equilibrium enclosures with uniform box-Lyapunov/saddle certification, and 3 authentic integer Lyapunov pairs.
- **Not Certified Here:** Rigorous computer-assisted periodic-orbit continuation (e.g., radii-polynomial / Chebyshev Fourier enclosure of the 3 coexisting limit cycles in Fig. 6/8) requires an ODE flow-map/BVP solver beyond Vexil's current algebraic/interval kernel and is left for future work.
