# Exact Closed-Form Tricritical Turing Parametrization, Codimension-2 Organizing Centers, and Verified Bistability in the Nonreciprocal Swift–Hohenberg $O(2)$ System

**Author:** Shlok Bendkule (ORCID: `0009-0004-8376-4387`)  
**Primary Source:** Y. Tateyama, D. Greve, H. Ito, S. Komura, H. Kitahata, and U. Thiele, *"Higher-codimension points as organizing centers in nonreciprocal pattern-forming systems with $O(2)$-symmetry"*, *Chaos* **36**, 073149 (July 2026), DOI `10.1063/5.0326119`, `arXiv:2602.04325v1` (Eqs. 2a–2b, 3a–3c, 4–6, 16–17, 23–32, Table 2).  
**Verification Stack:** Vexil `v4.4.3` (`vexil-kernel-1.2`, 13/13 rules), Independent 65-dps `mpmath.iv` + `Fraction` forward-mode interval AD oracle, Pure Lean 4 `v4.33.1` (13/13 theorems, 0 `sorry`, 0 custom axioms).

---

## 1. Governing Equations (NRSH One-Mode Galerkin Reduction)

Tateyama et al. (*Chaos* **36**, 073149, 2026) reduce the two-field nonreciprocal Swift–Hohenberg (NRSH) PDE (Eqs. 1a–1b) via a critical-wavenumber one-mode Galerkin ansatz to the 4D real (2-complex) cubic ODE (Eqs. 2a–2b):
$$\dot{\phi}_1 = (\varepsilon + \delta)\phi_1 - (\chi + \alpha)\psi_1 - 3|\phi_1|^2\phi_1, \qquad \dot{\psi}_1 = (\varepsilon - \delta)\psi_1 - (\chi - \alpha)\phi_1 - 3|\psi_1|^2\psi_1.$$
In polar coordinates $\phi_1 = \rho_\phi e^{i\theta_\phi}$, $\psi_1 = \rho_\psi e^{i\theta_\psi}$, $\eta = \theta_\psi - \theta_\phi$, the $O(2)$-reduced 3D autonomous system is (Eqs. 3a–3c):
$$\dot{\rho}_\phi = (\varepsilon + \delta - 3\rho_\phi^2)\rho_\phi - (\chi + \alpha)\rho_\psi\cos\eta,$$
$$\dot{\rho}_\psi = (\varepsilon - \delta - 3\rho_\psi^2)\rho_\psi - (\chi - \alpha)\rho_\phi\cos\eta,$$
$$\dot{\eta} = \left[(\alpha + \chi)\frac{\rho_\psi}{\rho_\phi} - (\alpha - \chi)\frac{\rho_\phi}{\rho_\psi}\right]\sin\eta.$$
Stationary states (SS) satisfy $\sin\eta = 0$ ($\cos\eta = \pm 1$), while traveling waves (TW) satisfy $\sin\eta \neq 0$ and $(\alpha+\chi)\rho_\psi^2 = (\alpha-\chi)\rho_\phi^2$. The published Fig. 2 benchmark parameters are $\chi = 1$, $\delta \in \{-\tfrac{1}{2}, 0, +\tfrac{1}{2}\}$.

---

## 2. Main Results & Formal Theorems

### Theorem A — Exact Closed-Form Parametrization of the Tricritical Turing Manifold (Closing the Table 2 Gap)
Table 2 of Tateyama et al. (2026) leaves the Tricritical Turing (TT) bifurcation (Eqs. 17a–17b) in implicit form:
$$(\chi + \alpha)^2(\varepsilon - \delta) + (\varepsilon + \delta)^3 = 0, \qquad \delta^2 - \varepsilon^2 + \chi^2 - \alpha^2 = 0.$$
Eliminating $\alpha$ via the exact polynomial resultant yields:
$$\operatorname{Res}_\alpha\bigl(\text{Eq. 17a},\ \text{Eq. 17b}\bigr) = -4(\delta + \varepsilon)^2\bigl(\chi^2\delta^2 - (\chi^2 + 4\delta^2)\varepsilon^2\bigr) = 0.$$
For all $\chi > 0$ and $\delta < 0$, the non-degenerate Tricritical Turing manifold admits the **exact elementary closed-form parametrization** (proved universally in Pure Lean 4: `tt_turing_curve_universal`, `tt_cubic_coeff_vanishes_universal`, `tt_resultant_necessity`):
$$\varepsilon_{\mathrm{TT}}(\chi, \delta) = \frac{\chi\delta}{\sqrt{\chi^2 + 4\delta^2}}, \qquad \alpha_{\mathrm{TT}}(\chi, \delta) = \frac{\chi^2 + 2\delta^2}{\sqrt{\chi^2 + 4\delta^2}}.$$
Direct algebraic corollaries (Lean 4 `tt_universal_bounds`, `tt_impossible_for_nonneg_delta`, `tt_benchmark_exact`):
1. **Universal Nonreciprocal Dominance:** $\alpha_{\mathrm{TT}}^2 - \chi^2 = \frac{4\delta^4}{\chi^2 + 4\delta^2} > 0$, hence $\alpha_{\mathrm{TT}} > \chi$ universally.
2. **Exact Horizontal Asymptote:** $-\frac{\chi}{2} < \varepsilon_{\mathrm{TT}}(\chi, \delta) < 0$ for all $\delta < 0$, with sharp limit $\lim_{\delta\to -\infty}\varepsilon_{\mathrm{TT}}(\chi, \delta) = -\frac{\chi}{2}$.
3. **Global Impossibility for $\delta \ge 0$:** For all $\chi > 0, \delta \ge 0, \varepsilon < 0, \alpha > 0$ on the Turing manifold $\alpha^2 = \chi^2 + \delta^2 - \varepsilon^2$, $(\chi+\alpha)^2(\varepsilon-\delta) + (\varepsilon+\delta)^3 < 0$ strictly; hence Turing onset is universally supercritical for $\delta \ge 0$ and subcritical hysteresis is impossible.
4. **Published Benchmark ($\chi = 1, \delta = -\frac{1}{2}$):** $(\varepsilon_{\mathrm{TT}}, \alpha_{\mathrm{TT}}) = \bigl(-\frac{\sqrt{2}}{4},\ \frac{3\sqrt{2}}{4}\bigr) \approx (-0.3535533906,\ 1.0606601718)$, independently enclosed by 2D Krawczyk (`krawczyk_tt_point_2d`, $\rho_K \le 2.52\times 10^{-9}$).

### Theorem B — Global Algebraic Certificates for Codimension-2 Organizing Centers
Proved universally over $\mathbb{Z}$ in Pure Lean 4 `v4.33.1`:
1. **$O(2)$-Takens–Bogdanov Structural Lock (`o2_tb_structural_lock`, Eqs. 4–6):** At $\varepsilon = 0$, $\alpha = \sqrt{\chi^2 + \delta^2}$ ($\chi > 0$), $\alpha + \delta > 0$ universally, $D = C = -\frac{3\alpha}{\alpha+\delta} < 0$, $M = 3D < 0$ (exact $D/M = 1/3$), and $A = -\frac{3\chi\delta}{\alpha+\delta}$ locks $\operatorname{sgn}(A) = -\operatorname{sgn}(\delta)$ (Dangelmayr–Knobloch Type $\mathrm{II}^-$ for $\delta < 0$, Type $\mathrm{III}^-$ for $\delta > 0$, codimension-3 degeneracy iff $\delta = 0$).
2. **Triple-Coincidence Identity (`dp_sniper_hopf_triple_coincidence`, Table 2, Eqs. 24, 29, 30):** Every point on the Table 2 DP+SNIPer locus ($\varepsilon^2 + \alpha^2 = 4\chi^2 + \delta^2$, $\varepsilon^2 - \alpha^2 = \delta R$, $\varepsilon\alpha = \chi R$, $R^2 = 4\chi^2 + \delta^2$) identically annihilates Drift-Pitchfork Eq. (29), TW Hopf Eq. (30), AND the degree-6 SS Saddle-Node discriminant Eq. (24) ($\operatorname{Disc}_\xi(\text{Eq. 23}) = 4\cdot\text{Eq. (24)}$).
3. **Double-SNIPer Exact Quartic Perfect Square (`double_sniper_quartic_perfect_square`, Table 2, Eqs. 23 & 32):** On the Double-SNIPer locus ($T^2 = 2(2\chi^2 - \delta^2)$, $T\varepsilon = 2\delta\chi$, $2T\alpha = 4\chi^2 - \delta^2$), the SS quartic Eq. (23) satisfies:
   $$4T^2(\chi+\alpha)\bigl[(\chi+\alpha)\xi^4 - (\varepsilon+\delta)\xi^3 + (\varepsilon-\delta)\xi - (\chi-\alpha)\bigr] = \bigl[2T(\chi+\alpha)\xi^2 - T(\varepsilon+\delta)\xi - \delta^2\bigr]^2.$$

### Theorem C — Certified Hysteretic Bistability (Null + AP-SS) and Traveling Wave Stability
At the published benchmark slice $\chi = 1, \delta = -\frac{1}{2}$:
1. **Hysteretic Bistable Wedge ($\varepsilon = -\frac{1}{5}, \alpha = \frac{111}{100}$, strictly between $\alpha_{\mathrm{Turing}} = \frac{11}{10}$ and $\alpha_{\mathrm{SN}} \approx 1.112480$):**
   - **Null State $N$:** Exact 2×2 integer Jacobian $100 J_N = \bigl(\begin{smallmatrix}-70 & -211\\11 & 30\end{smallmatrix}\bigr)$ satisfies $P_N(100 J_N) + (100 J_N)^\top P_N + Q_N = 0$ with $P_N = \bigl(\begin{smallmatrix}10 & 57\\57 & 400\end{smallmatrix}\bigr) \succ 0$ and $Q_N = \bigl(\begin{smallmatrix}146 & -10\\-10 & 54\end{smallmatrix}\bigr) \succ 0$ (exact integer Lyapunov certificate).
   - **Coexisting Stable AP-SS ($\cos\eta = -1$):** 2D Krawczyk enclosure $(\rho_\phi^*, \rho_\psi^*) \approx (0.3183091889, 0.1514551657)$ ($\rho_K \le 7.74\times 10^{-8}$) + authentic 3×3 integer Lyapunov matrix $P_{\mathrm{SS}} = \mathrm{diag}\bigl(\bigl(\begin{smallmatrix}10 & -37\\-37 & 698\end{smallmatrix}\bigr), 16\bigr) \succ 0$ with $Q_{\mathrm{SS}}(x) = -(P_{\mathrm{SS}}J_{\mathrm{SS}}(x) + J_{\mathrm{SS}}(x)^\top P_{\mathrm{SS}}) \succ 0$ verified uniformly across the entire Krawczyk box at 65-dps `mpmath.iv` ($\min\Delta_3 \ge 15214.25 > 0$).
   - **Coexisting Saddle AP-SS Separatrix ($\cos\eta = -1$):** Strictly disjoint 2D Krawczyk enclosure $(\rho_\phi^{\mathrm{sad}}, \rho_\psi^{\mathrm{sad}}) \approx (0.2067057943, 0.0811326959)$ ($\rho_K \le 1.38\times 10^{-7}$) with certified uniform hyperbolicity $\det(J_{2\times 2}) \in [-0.029012342, -0.029012337] < 0$.
2. **Traveling Wave Hopf Threshold & Stable TW ($\varepsilon = \frac{1}{2}$):**
   - **TW Hopf Threshold:** 1D Krawczyk enclosure $\alpha_H \approx 1.4337300123$ solving Eq. (30): $4\alpha^4 - 3\alpha^2 - 4\alpha - 5 = 0$ ($\rho_K \le 3.03\times 10^{-9}$).
   - **Stable TW at $\alpha = 2$:** 3D transcendental Krawczyk enclosure $(\rho_\phi, \rho_\psi, \eta) = \bigl(\frac{1}{2}, \frac{\sqrt{3}}{6}, \arccos(-\frac{\sqrt{3}}{4})\bigr)$ ($\rho_K \le 1.90\times 10^{-8}$) + authentic 3×3 coupled integer Lyapunov matrix $P_{\mathrm{TW}} = \bigl(\begin{smallmatrix}32 & -53 & -7\\-53 & 131 & 3\\-7 & 3 & 10\end{smallmatrix}\bigr) \succ 0$ with $Q_{\mathrm{TW}}(x) \succ 0$ verified uniformly across the entire 3D Krawczyk box ($\min\Delta_3 \ge 871.38 > 0$).

---

## 3. Scope & Claim Calibration
- All algebraic theorems in Pure Lean 4 `v4.33.1` are proved over $\mathbb{Z}$ (cleared-denominator polynomial identities, which transfer identically to $\mathbb{R}$ by field embedding for nonzero denominators $S > 0, T > 0, \alpha+\delta > 0$).
- All local asymptotic stability proofs apply to the one-mode Galerkin ODE reduction (Eqs. 2a–2b / 3a–3c) of Tateyama et al. (2026), not to the full infinite-dimensional NRSH PDE (Eqs. 1a–1b) or global saddle-loop heteroclinic trajectories.
- `vexil-kernel-1.2` verifies `ExactIntegerSylvesterPSD` positivity of each integer matrix individually; exact Lyapunov coupling $PJ + J^\top P + Q = 0$ and uniform box-Lyapunov PD across each Krawczyk box are independently certified by Stage 2 (`independent_verify.py`, 65-dps `mpmath.iv`) and Stage 3 (`nrsh_o2_tricritical_bistability.lean`).
