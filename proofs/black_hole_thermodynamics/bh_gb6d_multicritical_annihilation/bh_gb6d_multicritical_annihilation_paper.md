# Exact Scale-Invariant Multicritical Annihilation, Global Brouwer Charge Conservation, and Node-to-Spiral Bifurcation in 6D Charged Gauss–Bonnet–AdS Black Holes

**Author:** Shlok Bendkule (ORCID: 0009-0004-8376-4387)  
**Primary Source:** B. Hazarika & P. J. Phukon, *"Brouwer Degree of Thermodynamic Multicritical Points in Black Holes"*, `arXiv:2607.11394v1` (2026), DOI `10.48550/arXiv.2607.11394`, Section 5 (Eqs. 43–57).  
**Verification Stack:** Vexil `v4.4.3` (`vexil-kernel-1.2`, 12 rules checked) + Independent 65-dps `mpmath.iv` / exact `Fraction` oracle + Pure Lean 4 `v4.33.1` (zero imports, zero `sorry`, standard/zero axioms).

## 1. Governing Equations and Problem Statement

In extended black hole thermodynamics for 6D charged Gauss–Bonnet–AdS (GB-AdS) black holes with spherical horizon topology ($D=6$, $k=1$, $\tilde{\alpha}=6\alpha > 0$, $P = \frac{3}{8\pi l^2}$, $\hat{p} := \pi P$), the enthalpy $M$ and Hawking temperature $T$ as functions of horizon radius $r_+ > 0$ and electric charge $q \ge 0$ are given by Section 5 (Eqs. 43–47) of Hazarika & Phukon (`arXiv:2607.11394v1`):

$$M\pi = \frac{36\alpha r_+^4 + 16\hat{p} r_+^8 + q^2 + 6 r_+^6}{32 r_+^3}, \qquad T\pi = \frac{80\hat{p} r_+^8 - 3 q^2 + 18 r_+^4(2\alpha + r_+^2)}{32 r_+^5 (12\alpha + r_+^2)}.$$

The thermodynamic topological vector field $\bm{\phi}(r_+, P) = \bigl(\phi_1, \phi_2\bigr) = \bigl(\frac{1}{C_P}, \frac{\partial}{\partial r_+}(\frac{1}{C_P})\bigr)$ with $C_P = \partial_{r_+} M / \partial_{r_+} T$ vanishes at thermodynamic critical points ($\partial_{r_+} T = \partial_{r_+}^2 T = 0$, provided $\partial_{r_+} M > 0$). Introducing $u := r_+^2 > 0$, $Q := q^2 \ge 0$, and the dimensionless scale-invariant variable $x := u / \alpha > 0$, the critical-point conditions reduce to the exact polynomial system $N_1(u, \hat{p}, Q, \alpha) = 0$, $N_2(u, \hat{p}, Q, \alpha) = 0$, where:

$$N_1 = 180 Q\alpha + 21 Q u - 432\alpha^2 u^2 + 2880\alpha\hat{p} u^4 + 108\alpha u^3 + 80\hat{p} u^5 - 18 u^4,$$
$$N_2 = -3\bigl(1080 Q\alpha^2 + 234 Q\alpha u + 14 Q u^2 - 864\alpha^3 u^2 - 5760\alpha^2\hat{p} u^4 - 216\alpha^2 u^3 + 160\alpha\hat{p} u^5 + 72\alpha u^4 - 3 u^5\bigr).$$

Hazarika & Phukon numerically observed a $3 \to 1$ critical-point annihilation transition in 6D GB-AdS black holes (reporting numerical collision coordinates $(r_c, P_c, q_c) \approx (0.215804, 0.115339, 0.00218216)$ in Eq. 53 alongside $\alpha = 0.00805$ in Table 1 and $\alpha = 0.00815$ in Figs. 5–6), but left the exact closed-form scaling law, global Brouwer charge conservation proof for all $\alpha > 0$, resolution of the $\alpha$ parameter discrepancy, and complete local phase-portrait classification (node vs. spiral) unproved.

## 2. Main Certified Theorems

### Theorem 1 (Universal Critical-Point Parameterization & Positivity)
Eliminating $(\hat{p}, Q)$ linearly from $N_1 = N_2 = 0$ yields the exact universal parameterization for all $\alpha > 0$ and $x = r_+^2 / \alpha > 0$:

$$\hat{p}(x, \alpha) = \frac{27(7x^2 - 32x + 80)}{160\alpha x^2(7x + 180)} > 0, \qquad Q(x, \alpha) = \frac{3\alpha^3 x^2(x - 12)^2}{2(7x + 180)} \ge 0.$$

Strict positivity of pressure follows globally from the exact sum-of-squares identity $7(7x^2 - 32x + 80) = (7x - 16)^2 + 304 > 0$ (Lean 4: `critical_pressure_hom_strict_pos`). Along the critical locus, $\partial_{r_+}(M\pi) = \frac{9\alpha(x+12)(3x+8)}{4(7x+180)} > 0$ and $T\pi = \frac{9(3x+8)}{4\sqrt{\alpha x}(7x+180)} > 0$, guaranteeing that every solution of $N_1 = N_2 = 0$ with $x > 0$ is a physically valid positive-temperature, positive-pressure critical point.

### Theorem 2 (Exact Scale-Invariant $3 \to 1$ Annihilation Law & Parameter Discrepancy Resolution)
The exact derivative of $Q(x, \alpha)$ along the critical locus factors completely over $\mathbb{Z}$ (Lean 4: `dQdx_numerator_factorization`):

$$\frac{\mathrm{d}Q}{\mathrm{d}x} = \frac{9\alpha^3 x(x - 12)(x + 36)(7x - 40)}{2(7x + 180)^2}.$$

Hence $Q(x, \alpha)$ achieves its unique strictly positive local maximum on $(0, 12)$ at the universal dimensionless ratio $x_c = \frac{40}{7}$, yielding the exact scale-invariant $3 \to 1$ annihilation law for **all** $\alpha > 0$:

$$r_c(\alpha) = 2\sqrt{\frac{10}{7}\alpha}, \qquad P_c(\alpha) = \frac{189}{64000\pi\alpha}, \qquad q_c(\alpha) = \frac{8\sqrt{330}}{49}\alpha^{3/2}.$$

Evaluating at $\alpha = 0.00815$ yields $(r_c, P_c, q_c) = (0.215804144009\ldots, 0.115338513207\ldots, 0.00218216351381\ldots)$, matching Eq. (53) of `arXiv:2607.11394v1` to every published digit, whereas $\alpha = 0.00805$ gives $(0.214476\ldots, 0.116771\ldots, 0.00214212\ldots)$. This rigorously resolves the Table 1 ($\alpha=0.00805$) vs. Fig. 5–6 / Eq. 53 ($\alpha=0.00815$) discrepancy in the original paper.

### Theorem 3 (Exact Jacobian, Global Topological Classification & Brouwer Charge Conservation)
In physical $(r_+, P)$ coordinates along the critical locus, the Jacobian $J_{(r_+, P)} = \partial(\phi_1, \phi_2)/\partial(r_+, P)$ has exact entries $J_{11} = 0$, $J_{12}^{(P)} = \pi J_{12}^{(\hat{p})} > 0$, $J_{21} = \frac{3(x-12)(7x-40)}{\alpha^3 x^2(x+12)^2(3x+8)}$, $J_{22}^{(P)} = \pi J_{22}^{(\hat{p})}$, with exact determinant:

$$\det J_{(r_+, P)} = -\frac{10\pi(x - 12)(x + 36)(7x - 40)(7x + 180)}{3\alpha^4 x(x + 12)^5(3x + 8)^2}.$$

For every $\alpha > 0$:
- When $0 < q < q_c(\alpha)$, there are **exactly three** critical points $0 < x_1 < \frac{40}{7} < x_2 < 12 < x_3$:
  - **CP1** ($0 < x_1 < \frac{40}{7}$): $\det J < 0 \implies$ saddle, Brouwer index $w_1 = -1$.
  - **CP2** ($\frac{40}{7} < x_2 < 12$): $\det J > 0$ and $\operatorname{Tr} J = J_{22}^{(P)} < 0$ globally (proved in Lean 4 via $49(x^2+48x-144) = (7x-40)(7x+376)+7984 > 0$, `cp2_trace_numerator_strict_pos`) $\implies$ asymptotically stable sink, Brouwer index $w_2 = +1$.
  - **CP3** ($x_3 > 12$): $\det J < 0 \implies$ saddle, Brouwer index $w_3 = -1$.
- When $q > q_c(\alpha)$, CP1 and CP2 annihilate in a saddle-node collision at $x_c = \frac{40}{7}$, leaving **exactly one** surviving saddle CP3 ($x_3 > 12$, $w_3 = -1$).
- Across the entire parameter space, total Brouwer topological charge is strictly conserved: $W_{\mathrm{tot}} = (-1) + (+1) + (-1) = -1$ (Lean 4: `brouwer_charge_conservation`).

### Theorem 4 (Sharp Node-to-Spiral Transition Threshold $\alpha_{\mathrm{spiral}}$ on CP2)
The eigenvalue discriminant $\Delta_{(r_+, P)}(x, \alpha) = (\operatorname{Tr} J)^2 - 4\det J$ on CP2 vanishes along the curve:

$$\pi\alpha_{\mathrm{spiral}}(x) = \frac{-6(x - 12)(x + 12)^3(x + 36)(7x - 40)}{5 x^2 (7x + 180)(x^2 + 48x - 144)^2}.$$

Its unique maximum on $(\frac{40}{7}, 12)$ occurs at the unique root $x_{\mathrm{sp}} \in [6.87123710439, 6.87123710639]$ of the degree-7 polynomial
$$P_7(x) = 49x^7 + 1792x^6 - 4848x^5 - 1039104x^4 - 43068672x^3 - 627720192x^2 + 8226385920x - 10749542400 = 0,$$
yielding the sharp node-to-spiral threshold certified by 1D Krawczyk (`||M|| = 4.689e-10`) and 65-dps `mpmath.iv`:

$$\alpha_{\mathrm{spiral}} \in [0.00781620201862, \; 0.00781620205135].$$

For $\alpha > \alpha_{\mathrm{spiral}}$ (including both published values $\alpha = 0.00805$ and $\alpha = 0.00815$), CP2 is always a pure stable node ($\Delta > 0$). For every $0 < \alpha < \alpha_{\mathrm{spiral}}$, however, CP2 transitions into a **stable spiral (focus)** ($\Delta < 0$) across an open interval of charges around $x_{\mathrm{sp}}$—a local phase-portrait regime of the physical $(r_+, P)$ vector field $\bm{\phi}(r_+, P)$ (Eq. 47) previously unreported in `arXiv:2607.11394v1` (while preserving the coordinate-invariant Brouwer index $w_2 = +1$ and asymptotic sink stability).

### Theorem 5 (Certified Krawczyk Enclosures & Authentic Exact-Integer Lyapunov Pairs)
1. **Benchmark ($\alpha = 0.00815$):** 2D Krawczyk contractions (`||I - YJ||_inf <= 1.754e-5`) certify three pairwise-disjoint defects at $q = 0.00205$ (CP1 saddle, CP2 stable node with uniform box Lyapunov $\det Q \ge 2.96 \times 10^6 > 0$, CP3 saddle) and one surviving saddle CP3 at $q = 0.0023 > q_c$.
2. **Exact Rational Lyapunov Certificates (`ExactIntegerSylvesterPSD`):**
   - **Stable Spiral CP2** at $(\alpha = \frac{7}{1024} < \alpha_{\mathrm{spiral}}, x = 7, r_+ = \frac{7}{32})$: $\Delta_{(r_+, P)} \approx -70672.33 < 0$, certified by exact integer Lyapunov pair $P_{\mathrm{sp}} = \bigl(\begin{smallmatrix}15 & 1\\1 & 1\end{smallmatrix}\bigr) \succ 0$ and exact cleared-denominator $D_{\mathrm{sp}} Q_{\mathrm{sp}} \succ 0$ ($D_{\mathrm{sp}} = 571669617267$).
   - **Stable Node CP2** at $(\alpha = \frac{7}{841} > \alpha_{\mathrm{spiral}}, x = 7, r_+ = \frac{7}{29})$: $\Delta_{(r_+, P)} \approx +18577.94 > 0$, certified by exact integer Lyapunov pair $P_{\mathrm{nd}} = \bigl(\begin{smallmatrix}10 & 1\\1 & 1\end{smallmatrix}\bigr) \succ 0$ and exact cleared-denominator $D_{\mathrm{nd}} Q_{\mathrm{nd}} \succ 0$ ($D_{\mathrm{nd}} = 19712745423$).

## 3. Verification Summary

| Stage | Verifier | Result |
|---|---|---|
| Stage 1 | `vexil check`, `vexil build`, `vexil kernel-check --source` (`vexil 4.4.3`, `vexil-kernel-1.2`) | `valid: true`, `rules_checked: 12`, native exit `0` |
| Stage 2 | `independent_verify.py` (65-dps `mpmath.iv` + `IDual` AD + exact `Fraction`) | All Krawczyk, disjointness, box-Lyapunov, spiral/node checks PASS |
| Stage 3 | `lean bh_gb6d_multicritical_annihilation.lean` (Lean 4 `v4.33.1`, zero imports) | 12/12 theorems proved, 0 `sorry`, standard/zero axioms only |
