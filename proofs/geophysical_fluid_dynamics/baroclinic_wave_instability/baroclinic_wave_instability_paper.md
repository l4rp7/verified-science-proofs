# 8D Pedlosky–Samelson Baroclinic Wave Model: Universal All-$J \ge 2$ Linear Stability, Exact $J=1$ Hopf Threshold, Finite-Truncation Amplitude Shift, and 8D Krawczyk Certification

**Author:** Shlok Bendkule (ORCID: 0009-0004-8376-4387)  
**Target Domain:** Geophysical Fluid Dynamics (`geophysical_fluid_dynamics`)  
**Primary Frontier Reference:** N. B. Tufillaro, *"Testing periodic-orbit theory on a chaotic baroclinic wave"*, `arXiv:2612.12065v1` (07 Dec 2026), building on Pedlosky (1970, 1981) and Samelson (2001).  
**Verification Stack:** Vexil `v4.4.4` (commit `fe43f235`, `vexil-kernel-1.2`, 11/11 authentic rules including max-dimension $n=8$ Krawczyk and $n=4$ Sylvester) + Independent 65-dps `mpmath.iv` / exact `Fraction` oracle (with uniform $8 \times 8$ interval Cholesky Lyapunov certification) + Pure Lean 4 `v4.33.1` (15/15 theorems, 0 `sorry`, 0 warnings, standard/zero axioms only).

---

## 1. Governing 8D Rational-Rescaled System

The weakly nonlinear two-layer quasigeostrophic baroclinic-wave model of Pedlosky and Samelson (`arXiv:2612.12065v1`, Eqs. 1–4) for $J$ mean-flow modes is
$$\dot{A} = -\gamma A + B, \qquad \dot{B} = -\frac{1}{2}\gamma B + A\left(1 + \frac{1}{2}\gamma^2 - \sum_{j=1}^J a_j (A^2 + V_j)\right), \qquad \dot{V}_j = -\gamma(b_j V_j - c_j A^2)\;\;(j=1,\dots,J),$$
with $q_j = (2j-1)^2$, $a_j = \frac{32 m^2 q_j}{(q_j - 4m^2)^2 (q_j \pi^2 + K^2)}$, $b_j = \frac{q_j \pi^2}{q_j \pi^2 + K^2}$, and $c_j = 2 - b_j$. At the published parameters $m = 1$, $K^2 = 2\pi^2$, $J = 6$ ($n = 8$):
$$b_j = \frac{q_j}{q_j + 2} \in \mathbb{Q}_{>0}, \qquad c_j = \frac{q_j + 4}{q_j + 2} \in \mathbb{Q}_{>0}, \qquad \tilde{a}_j := \pi^2 a_j = \frac{32 q_j}{(q_j - 4)^2(q_j + 2)} \in \mathbb{Q}_{>0}.$$
Under the exact rescaling $\tilde{A} = A/\pi$, $\tilde{B} = B/\pi$, $\tilde{V}_j = V_j/\pi^2$, $\pi$ cancels identically and the entire 8-dimensional cubic ODE has **exact rational coefficients**.

---

## 2. Main Verified Results

### Theorem A (Universal All-$J \ge 2$, All-$\gamma > 0$ Linear Stability — No Hopf Bifurcation)
At any finite-amplitude equilibrium $E_\pm^* = (\pm A_*, \pm \gamma A_*, (c_1/b_1)A_*^2, \dots, (c_J/b_J)A_*^2)$, the rank-1 coupling structure of the $(J+2) \times (J+2)$ Jacobian yields the exact Sherman–Morrison dispersion relation:
$$\lambda^2 + \frac{3}{2}\gamma\lambda + 2 A_*^2 \sum_{j=1}^J a_j + 2\gamma A_*^2 \sum_{j=1}^J \frac{a_j c_j}{\lambda + \gamma b_j} = 0.$$
- **No steady-state bifurcation:** At $\lambda = 0$, the LHS equals $2 A_*^2 \sum_{j=1}^J a_j(1 + c_j/b_j) = 2 > 0$.
- **No Hopf bifurcation for any $J \ge 2$ and any $\gamma > 0$:** Substituting $\lambda = i\omega$ ($\omega > 0$) gives $\omega^2 > 2 A_*^2 \sum_{j=1}^J a_j$ from the real part, while the imaginary part requires $\sum_{j=1}^J \frac{a_j c_j}{\omega^2 + \gamma^2 b_j^2} = \frac{3}{4 A_*^2}$. Whenever $\sum_{j=1}^J a_j(2b_j - 1) \ge 0$, we have
  $$\sum_{j=1}^J \frac{a_j c_j}{\omega^2 + \gamma^2 b_j^2} < \frac{\sum_{j=1}^J a_j(2 - b_j)}{2 A_*^2 \sum_{j=1}^J a_j} \le \frac{3}{4 A_*^2},$$
  so no eigenvalue can ever cross the imaginary axis. For $J = 2$, $\tilde{a}_1(2b_1 - 1) + \tilde{a}_2(2b_2 - 1) = -\frac{32}{81} + \frac{2016}{3025} = +\frac{66496}{245025} > 0$, and for every $j \ge 2$, $2b_j - 1 = \frac{(2j-1)^2 - 2}{(2j-1)^2 + 2} > 0$ (formalized universally in Lean 4 `higher_mode_2b_minus_1_pos`, `higher_mode_atilde_pos`, and `j2_base_stability_sum_pos`).
- **Hurwitz Base Case ($\gamma \to 0^+$):** As $\gamma \to 0^+$, the $J+2$ roots of the dispersion relation asymptote to $J$ strictly negative real roots $\lambda_j = -\gamma b_j + O(\gamma^2) < 0$ ($j = 1,\dots,J$) and one complex-conjugate pair $\lambda_\pm = \pm i\omega_0 + \gamma s_1 + O(\gamma^2)$ with $\omega_0^2 = 2A_*^2\sum_{j=1}^J a_j > 0$ and $s_1 = -\sum_{j=1}^J a_j(2b_j - 1) / (4\sum_{j=1}^J a_j) < 0$ for all $J \ge 2$. Since all $J+2$ eigenvalues lie in the open left half-plane for small $\gamma > 0$ and never cross the imaginary axis for any $\gamma > 0$, continuity of roots gives:
- **Consequence:** For **every truncation $J \ge 2$** (including Samelson's $J = 6$ chaotic model and the $J = \infty$ PDE limit), $E_\pm^*$ is **strictly Hurwitz stable for all $\gamma > 0$** (small-$\gamma$ damping rate $s_1 = \Re(\lambda)/\gamma = -\frac{3006767189748832813}{79839170274057736356} \approx -0.0376603 < 0$ at $J=6$). Hence the chaotic baroclinic attractor at $\gamma = 0.1315$ cannot bifurcate supercritically from $E_\pm^*$; it is a coexisting (hidden) attractor separated from the basins of $E_\pm^*$.

### Theorem B (Sharp Contrast: Exact $J = 1$ Hopf Bifurcation at $\gamma_H^{(1)} = \sqrt{2/33}$)
In contrast to all $J \ge 2$, the 1-mode ($n = 3$) Pedlosky truncation has $2b_1 - 1 = -1/3 < 0$ and characteristic polynomial $\lambda^3 + \frac{11}{6}\gamma\lambda^2 + (\frac{1}{2}\gamma^2 + \frac{1}{3})\lambda + \frac{2}{3}\gamma = 0$. Its Routh–Hurwitz invariant is $c_2 c_1 - c_0 = \frac{\gamma}{36}(33\gamma^2 - 2)$, proving an exact Hopf bifurcation at $\gamma_H^{(1)} = \sqrt{2/33} \approx 0.246182981959$ (Lean 4 `j1_hopf_routh_hurwitz_sign` and `j1_hopf_threshold_exact`). Meanwhile, the trivial state $E_0 = 0$ is a saddle for all $\gamma > 0$ ($\det J_{AB}(0) = -1 < 0$ identically; Lean 4 `origin_saddle_det_identically_minus_one`).

### Theorem C (Exact $J = 6$ Phase-Space Divergence & Finite-Truncation Amplitude Shift $A_*^{(6)} > 1$)
- **Exact Divergence:** $\frac{3}{2} + \sum_{j=1}^6 b_j = \frac{223289477}{34363494}$, giving at $\gamma = 0.1315$:
  $$\nabla \cdot \mathbf{v} = -\frac{58725132451}{68726988000} \approx -0.854469752857 \in (-0.854470, -0.854469),$$
  certifying Eq. (5)'s `-0.854470` in exact rational arithmetic (Lean 4 `div_gamma01315_exact_and_bounds`).
- **Exact Finite-Truncation Amplitude Shift:** While `arXiv:2612.12065v1` cites the $J = \infty$ PDE value $A = 1$ (from $\sum_{j=1}^\infty \frac{64}{\pi^2((2j-1)^2-4)^2} = 1$), the actual $J = 6$ 8D ODE has $S_6 = \frac{20013170048}{2029052025\,\pi^2} < 1$, shifting the steady wave amplitude strictly above $1$:
  $$A_*^{(6)} = \pi \sqrt{\frac{2029052025}{20013170048}} \approx 1.000319007716 > 1 \qquad (+3.19 \times 10^{-4}\text{ shift; Lean 4 }\texttt{j6\_truncation\_amplitude\_gt\_one}).$$

### Theorem D (8D Krawczyk Enclosures, Uniform $8 \times 8$ Box-Lyapunov & Authentic $3\times 3 / 4\times 4$ Integer Certificates)
1. **3 Full 8-Dimensional `KrawczykRootWitness`es** (maximum Vexil dimension $n = 8$, $\|M\|_\infty = 2.01 \times 10^{-5}$) certifying $E_+^*$ and $E_-^*$ at $\gamma = 0.1315$ (chaotic regime) and $E_+^*$ at $\gamma = 0.1280$ (stable limit-cycle entry point), each backed by a **65-dps uniform $8 \times 8$ interval Cholesky Lyapunov stability proof** across the entire 8D Krawczyk box ($P_8 \succ 3.69\,I$, $Q_8 \succ 0.9999\,I$).
2. **2 Authentic Exact-Integer Lyapunov Pairs** ($P J_{\mathrm{int}} + J_{\mathrm{int}}^\top P + Q_{\mathrm{int}} = 0$, $P \succ 0, Q \succ 0$) verified in both `vexil-kernel-1.2` (`ExactIntegerSylvesterPSD`) and Lean 4:
   - **$3 \times 3$ Pair ($J = 1, \gamma = 1/2 > \sqrt{2/33}$):** $24 D^{-1} J_3 D = \begin{pmatrix} -12 & 24 & 0 \\ -5 & -6 & -4 \\ 40 & 0 & -4 \end{pmatrix}$, $Q_3 = 38400\,I_3$.
   - **$4 \times 4$ Pair ($J = 2, \gamma = 1$, max Vexil Sylvester dim $n = 4$):** $2244 D^{-1} J_4 D$, $P_4 \succ 0$ ($\Delta_4 = 277090$), $Q_4 \succ 0$ ($\Delta_4 = 3.07 \times 10^{17}$).

---

## 3. Scope & Honest Limitations

- **Certified:** Exact rational-rescaled 8D governing equations, exact phase-space divergence, finite-truncation amplitude shift $A_*^{(6)} > 1$, universal all-$J \ge 2$ all-$\gamma > 0$ Hurwitz stability theorem (no Hopf bifurcation), exact $J = 1$ Hopf threshold $\gamma_H^{(1)} = \sqrt{2/33}$, three full 8D Krawczyk equilibrium enclosures with uniform $8 \times 8$ interval Lyapunov stability, and authentic $3 \times 3$ ($J=1$) and $4 \times 4$ ($J=2$) exact-integer Lyapunov certificates.
- **Not Certified Here:** Rigorous computer-assisted periodic-orbit continuation, Floquet multiplier enclosures, or global chaotic-attractor / kneading-sequence proofs (e.g., $p_1$ at $T_1 = 24.4793$) require an ODE flow-map / boundary-value integrator (e.g., CAPD/Taylor-model) beyond Vexil's algebraic/interval kernel and remain open for future work.
