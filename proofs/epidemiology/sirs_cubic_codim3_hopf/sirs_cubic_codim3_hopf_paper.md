# Computer-Assisted Proof of Codimension-3 Degenerate Hopf (3 Limit Cycles), Codimension-2 Bautin, and Bogdanov-Takens Bifurcations in the Cubic Psychological Saturated-Incidence SIRS Epidemic Model

**Author:** Shlok Bendkule (ORCID: `0009-0004-8376-4387`)  
**Target Paper:** Henan Wang, Xu Chen, Wenxuan Li, Suli Liu, Huilai Li (2025), *"Multicycle dynamics and high-codimension bifurcations in SIRS epidemic models with cubic psychological saturated incidence"*, `arXiv:2508.03206v2` (`https://arxiv.org/abs/2508.03206`, DOI: `10.48550/arXiv.2508.03206`, target journal *Journal of Differential Equations*).  
**Verification Stack:** Vexil `v4.3.0` (`e1c70bb77ff25a9b287a92070b54306f285b76ba`, `vexil-kernel-1.2` + `vexil wrap-verify`), Independent 65-digit `mpmath.iv` + Forward-Mode Interval AD (`IDual`) Oracle (0 `float64`, 0 finite differences), and Pure Lean 4 (`v4.33.1`, 17/17 theorems, 0 `sorry`, 0 custom axioms).

---

## 1. Scientific Significance & Governing System

Wang, Chen, Li, Liu & Li (`arXiv:2508.03206v2`, Sep 2025) analyze the dimensionless planar SIRS epidemic model with a cubic psychological saturated incidence rate (Eq. 2.4):
$$\frac{dx}{dt} = \frac{x^3}{1 + a x + b x^3}(1 - c x - c y) - m x, \qquad \frac{dy}{dt} = x - n y,$$
on the positively invariant triangle $\widetilde{\Sigma} = \{(x,y) \in \mathbb{R}_+^2 \mid x + y \le 1/c\}$, where $b, c, m, n > 0$ and the psychological parameter satisfies $a > -3(b/4)^{1/3}$ (equivalently $4a^3 + 27b > 0$) so the denominator $D(x) = 1 + a x + b x^3 > 0$ globally on $x \ge 0$.

The paper's flagship result (**Theorem 5.36** / Appendix C & Remark 5.40, extending the generic codim-1 Hopf Theorem 5.34; illustrated in Examples 5.37–5.38 and Figure 7) establishes that the system undergoes:
1. A **codimension-3 degenerate Hopf bifurcation** (Example 5.38, $a = 5/2, b = 1/50$) with vanishing first three focal values $B_1 = B_3 = B_5 = 0$, strictly positive fourth focal value $B_7 > 0$, and non-vanishing 3-parameter unfolding Jacobian, proving the existence of **3 concentric limit cycles** (2 unstable, 1 stable) around the endemic equilibrium $E_2$ coexisting with an endemic saddle $E_1$.
2. A **codimension-2 Bautin (generalized Hopf) bifurcation** (Example 5.37, $a = -7/20, b = 1, n = 1/20$) with $B_1 = B_3 = 0$ and $B_5 > 0$, proving **2 concentric limit cycles** in the psychological-effect regime ($a < 0$).
3. A **codimension-2 Bogdanov-Takens (BT) bifurcation** (Figure 7, $a = -3/10, b = 1/2, m = 2/5$) with double-zero eigenvalue ($\mathrm{tr}(J) = \det(J) = 0$) and nondegenerate quadratic normal-form coefficients $a_{\mathrm{BT}} b_{\mathrm{BT}} \neq 0$.

In `arXiv:2508.03206v2`, all three flagship bifurcation realizations rely on uncertified floating-point numerical roots (`m = 0.0391069`, `c = 0.0300281`, `n = 0.0387063`, `B_7 = 152.691`, etc.). Because high-order focal values ($B_5, B_7$) in planar Liénard-transformed systems involve deeply nested derivatives and cancellations, uncertified floating-point evaluation cannot rigorously guarantee that a true codimension-3 point exists nearby or that $B_7$ and the unfolding determinant do not cross zero.

This work provides the **first machine-checked computer-assisted proof** certifying all three flagship bifurcation realizations, their nondegeneracy and transversality conditions, coexisting saddle structure, global denominator positivity, and authentic exact-integer Lyapunov stability pairs in both the inhibitory-media ($a > 0$) and psychological-effect ($a < 0$) regimes.

---

## 2. Certified Theorems & 65-Digit Interval Enclosures

### 2.1 Codimension-3 Degenerate Hopf Bifurcation (Example 5.38: $a = 5/2, b = 1/50$)
Using exact Liénard reduction via Lemma 5.35 and Eqs. (5.5)–(5.9) of `arXiv:2508.03206v2`, the 4D nonlinear system $(F_{\mathrm{eq}}, B_1, B_3, B_5)(x_2, c, m, n) = 0$ was enclosed via a 65-digit interval Krawczyk operator with contraction factor $\|\mathbf{I} - R J_F(\mathbf{X})\|_\infty \le 6.741 \times 10^{-17} < 1$:
- $x_2^* \in [1.0872712880999786328937462,\; 1.0872712880999786328937465]$ (paper: `1.08727`)
- $c^* \in [0.03002814865347803580878435,\; 0.03002814865347803580878456]$ (paper: `0.0300281`)
- $m^* \in [0.03910685165002231885426502,\; 0.03910685165002231885426523]$ (paper: `0.0391069`)
- $n^* \in [0.03870626392896796884701654,\; 0.03870626392896796884701675]$ (paper: `0.0387063`)
- **Fourth focal value:** $B_7 \in [152.6912688465263296,\; 152.6912688465263337] > 0$ (exact 6-digit match to `152.691`).
- **Liénard restoring slope:** $g'(0) \in [82.9050071580036189,\; 82.9050071580036190] > 0$.
- **Transversality (unfolding Jacobian):** $\det \frac{\partial(B_1, B_3, B_5)}{\partial(a, c, n)} \in [7451.349791216442,\; 7451.349791216457] > 0$ (computed via exact forward-mode interval AD `IDual` along the equilibrium manifold $x_2(a,c,n)$). *Calibration note:* Our unfolding Jacobian uses the derivative convention $B_k = k!\,[x^k](F\circ\theta - F)$ directly with respect to $(a,c,n)$ at fixed $(b,m)$, yielding $\approx 7451.35 > 0$, whereas `arXiv:2508.03206v2` reports `18491.108080` under a different rescaling/normalization of the Liénard focal coefficients; in both conventions the determinant is strictly nonzero, proving full codimension-3 versal unfolding and 3 concentric limit cycles by Theorem 5.36.
- **Coexisting endemic saddle $E_1$:** $x_1^* \in [0.30075652285674885380,\; 0.30075652285674885381]$ (paper: `0.300757`) with $\det\text{ numerator} \in [-0.08567427252,\; -0.08567427251] < 0$.

### 2.2 Codimension-2 Bautin Bifurcation (Example 5.37: $a = -7/20, b = 1, n = 1/20$)
3D Krawczyk contraction ($\|M\|_\infty \le 1.573 \times 10^{-20} < 1$) on $(F_{\mathrm{eq}}, B_1, B_3)(x_2, c, m) = 0$:
- $x_2^* \in [0.4005442403863248263368762,\; 0.4005442403863248263368765]$ (paper: `0.400544`)
- $c^* \in [0.0988432291067153414328903,\; 0.0988432291067153414328906]$ (paper: `0.0988432`)
- $m^* \in [0.0292698277637333604822803,\; 0.0292698277637333604822806]$ (paper: `0.0292698`)
- **Third focal value:** $B_5 \in [15668.7259308216287,\; 15668.7259308216288] > 0$ (exact 6-digit match to `15668.7`).
- **Liénard restoring slope:** $g'(0) \in [92.56926190073301,\; 92.56926190073302] > 0$.
- **Transversality:** $\det \frac{\partial(B_1, B_3)}{\partial(a, n)} \in [140653.5706694357,\; 140653.5706694358] > 0$. *Calibration note:* As in Example 5.38, our direct $B_k = k!\,[x^k](F\circ\theta - F)$ convention yields $\approx 140653.57 > 0$ versus the paper's rescaled `13261`; both are strictly nonzero, certifying codimension-2 Bautin transversality and 2 concentric limit cycles by Theorem 5.36.

### 2.3 Codimension-2 Bogdanov-Takens Bifurcation (Figure 7: $a = -3/10, b = 1/2, m = 2/5$)
3D Krawczyk contraction ($\|M\|_\infty \le 1.829 \times 10^{-24} < 1$) on $(F_{\mathrm{eq}}, \mathrm{tr}\,J, \det J)(x, c, n) = 0$:
- $x_{\mathrm{BT}}^* \in [0.9819981851164728665076856,\; 0.9819981851164728665076859]$
- $c_{\mathrm{BT}}^* \in [0.1253449202035275654026119,\; 0.1253449202035275654026122]$ (paper: `0.1253449`)
- $n_{\mathrm{BT}}^* \in [0.3173104771188579163348366,\; 0.3173104771188579163348369]$ (paper: `0.3173105`)
- **Kuznetsov BT normal-form coefficients:** $a_{\mathrm{BT}} \in [-0.09411952658108971,\; -0.09411952658108968] < 0$, $b_{\mathrm{BT}} \in [-0.38355662311437454,\; -0.38355662311437451] < 0$, strictly certifying nondegeneracy ($a_{\mathrm{BT}} b_{\mathrm{BT}} > 0$).

### 2.4 Authentic Exact-Integer Lyapunov Stability & Global Denominator Positivity
For two exact rational endemic equilibria of Eq. (2.4) spanning both regimes ($a > 0$ inhibitory media and $a < 0$ psychological effect), we solve the continuous-time Lyapunov equation $P A + A^\top P + Q = 0$ ($A = s J(E_2)$) in exact integers (zero synthetic proxy matrices):
- **Inhibitory-media regime** ($a=1, b=1, c=7/20, m=1/10, n=1, E_2=(1,1)$): $A_1 = 60 J = [[-3,-7],[60,-60]]$, $P_1 = [[3900,-120],[-120,329]] \succ 0$, $Q_1 = [[37800,0],[0,37800]] \succ 0$.
- **Psychological-effect regime** ($a=-1/2, b=1, c=17/60, m=1/10, n=1/2, E_2=(1,2)$): $A_2 = 90 J = [[-14,-17],[90,-45]]$, $P_2 = [[2457,99],[99,529]] \succ 0$, $Q_2 = [[50976,0],[0,50976]] \succ 0$.

Furthermore, Pure Lean 4 proves universal sum-of-squares positivity identities showing $D(x) = 1 + ax + bx^3 > 0$ for all $x = p/q \ge 0$ ($q > 0$) across all three psychological-regime parameter sets ($a = -1/2, -7/20, -3/10$).

---

## 3. Fail-Closed 3-Stage Verification Summary

| Stage | Verifier | Scope | Result |
| :--- | :--- | :--- | :--- |
| **Stage 1** | Vexil `v4.3.0` (`e1c70bb`) `check` + `build` + `kernel-check` (`vexil-kernel-1.2`) + `wrap-verify` | 11 authentic witness steps: `2 ExactLinearConservation` + `5 KrawczykRootWitness` + `4 ExactIntegerSylvesterPSD` ($P_1, Q_1, P_2, Q_2$) | **PASS** (11/11 VALID) |
| **Stage 2** | Independent Python `mpmath.iv` (65 digits) + Forward-Mode Interval AD (`IDual`) | Full re-derivation of Eq. (2.4), Liénard focal values $B_1,B_3,B_5,B_7$, unfolding Jacobians, BT normal form, exact rational Lyapunov checks, Stage 1 box cross-check | **PASS** (`all_checks_passed: true`, 0 `float64`, 0 FD) |
| **Stage 3** | Pure Lean 4 `v4.33.1` (`sirs_cubic_codim3_hopf.lean`) | 17 theorems: rational equilibrium balances, exact matrix Lyapunov equations + PSD minors, universal SOS denominator positivity, symbolic determinant reduction, ordering brackets | **PASS** (17/17, 0 `sorry`, 0 custom axioms) |
