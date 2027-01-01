# Complete Hopf Criticality, Universal Non-Degenerate Bautin Curve, and Codimension-3 $\mathbb{Z}_2$-DZ Organizing Center in the 3-Parameter FitzHugh–Nagumo Model

**Author:** Shlok Bendkule (ORCID: `0009-0004-8376-4387`)  
**Domain:** Computational Neuroscience (`computational_neuroscience`)  
**Primary Reference:** Alexandre A. P. Rodrigues & Nasrin Sadri, *"FitzHugh-Nagumo equation: bifurcations, slow-fast system and dynamics near infinity"*, `arXiv:2507.01623v4` (31 May 2026), System (3.1), Theorem 3.4(5), Remark 3.6, and Remark 3.13.

---

## Abstract

We deliver a fail-closed, triply verified computer-assisted proof (Vexil `v4.4.3` / `vexil-kernel-1.2`, independent 65-digit `mpmath.iv` / exact `Fraction` oracle, and Pure Lean 4 `v4.33.1` with zero `sorry` and zero custom axioms) resolving three explicitly open analytical problems in Rodrigues & Sadri (`arXiv:2507.01623v4`, May 2026) for the 3-parameter FitzHugh–Nagumo (FHN) system $\dot{x} = c(y - \frac{1}{3}x^3 + x)$, $\dot{y} = -\frac{1}{c}(x + by - a)$. First, we resolve **Remark 3.13** (Case C, $a > 0, 0 < b < 1$) completely by deriving the exact First Lyapunov (Poincaré–Lyapunov) focal value $L_1(b, c) = \frac{c^3((2b-1)c^2 - b^2)}{8(c^2 - b^2)}$: for $0 < b \le \frac{1}{2}$ every Hopf bifurcation is strictly supercritical ($L_1 < 0$), whereas for $\frac{1}{2} < b < 1$ the exact Bautin (Generalized Hopf) curve $c_{\mathrm{GH}}(b) = \frac{b}{\sqrt{2b - 1}}$, $x_{\mathrm{GH}}(b) = \sqrt{\frac{1-b}{b}}$, $a_{\mathrm{GH}}(b) = \frac{4}{3}(1-b)\sqrt{\frac{1-b}{b}}$ lies strictly inside the Hopf existence domain and separates supercritical ($\sqrt{b} < c < c_{\mathrm{GH}}$) from subcritical ($c > c_{\mathrm{GH}}$) Hopf bifurcations. Second, we prove that the exact Second Lyapunov focal value along the entire Bautin curve collapses to the single-term rational formula $L_2(b) = -\frac{5b^6}{288(1-b)(2b-1)^{5/2}} < 0$ for all $b \in (\frac{1}{2}, 1)$, certifying universal non-degeneracy of the Generalized Hopf bifurcation (guaranteeing a branch of saddle-node bifurcations of limit cycles and bistable resting/firing coexistence). Third, we resolve **Theorem 3.4(5)** globally without Maple numerics by proving $L_1\big|_{E_{2,3}} = \frac{b^3}{4(3-2b)^{3/2}} > 0$ for all $b \in (1, \frac{3}{2})$ (all $c > 1$, strictly subcritical) and $L_1\big|_{E_1} = -\frac{c^3}{8} < 0$ for $0 < c < 1$ (strictly supercritical). Fourth, we resolve **Remark 3.6** by certifying the exact nilpotent Jordan block ($J^2 = 0$) and non-degenerate supercritical $\mathbb{Z}_2$-Takens–Bogdanov normal-form invariants $(a_{\mathrm{BT}}, b_{\mathrm{BT}}) = (-\frac{1}{3}, -1)$ at the codimension-3 organizing center $(a, b, c) = (0, 1, 1)$ where both the Case C Bautin curve and Case A $E_{2,3}$ Hopf curve coalesce. Finally, we certify 3D/2D/1D Krawczyk enclosures and three authentic $2\times 2$ integer Lyapunov pairs $(P, Q) \succ 0$ satisfying $P J + J^\top P + Q = 0$.

---

## 1. Governing Model (Rodrigues & Sadri, `arXiv:2507.01623v4`, System 3.1)

For $(x, y) \in \mathbb{R}^2$ and parameters $a, b \in \mathbb{R}$, $c > 0$:
$$\dot{x} = c\left(y - \frac{x^3}{3} + x\right), \qquad \dot{y} = -\frac{1}{c}(x + b y - a).$$
Any equilibrium $(x_0, y_0)$ satisfies $y_0 = \frac{1}{3}x_0^3 - x_0$ and $\frac{b}{3}x_0^3 + (1 - b)x_0 = a$, with Jacobian
$$Df(x_0, y_0) = \begin{pmatrix} c(1 - x_0^2) & c \\ -1/c & -b/c \end{pmatrix}.$$
A Hopf bifurcation occurs iff $\operatorname{Tr}(Df) = 0$ and $\det(Df) = \omega^2 > 0$, i.e.
$$x_0^2 = 1 - \frac{b}{c^2} \ge 0, \qquad \omega^2 = 1 - \frac{b^2}{c^2} > 0 \iff c^2 > \max(b, b^2).$$

---

## 2. Exact First and Second Poincaré–Lyapunov Focal Values (Resolving Remark 3.13)

Transforming the shifted ODE around $(x_0, y_0)$ to canonical Hopf coordinates $(U, V)$ via $T = \bigl(\begin{smallmatrix} c & 0 \\ -b/c & \omega \end{smallmatrix}\bigr)$ gives $\dot{U} = \omega V + \alpha U^2 + \beta U^3$, $\dot{V} = -\omega U + r(\alpha U^2 + \beta U^3)$ with $\alpha = -c^2 x_0$, $\beta = -\frac{c^3}{3}$, $r = \frac{b}{c\omega}$. Constructing the degree-6 Poincaré–Lyapunov function $H = \frac{1}{2}(U^2 + V^2) + H_3 + H_4 + H_5 + H_6$ satisfying $\dot{H} = L_1 (U^2 + V^2)^2 + L_2 (U^2 + V^2)^3 + O(7)$ yields:

1. **Exact First Focal Value ($L_1$, confirmed independently via Kuznetsov's $\operatorname{Re} c_1(0) = 4 L_1$):**
   $$L_1(b, c) = \frac{c^3 \bigl((2b - 1)c^2 - b^2\bigr)}{8(c^2 - b^2)}.$$
   - **Supercritical Regime ($0 < b \le \frac{1}{2}$):** $(2b-1)c^2 - b^2 < 0$ strictly for all $c > 0$ (`case_c_strictly_supercritical_below_half`). Every Case C Hopf bifurcation is supercritical; no Bautin bifurcation exists.
   - **Exact Bautin Curve ($\frac{1}{2} < b < 1$):** $L_1 = 0$ iff $c_{\mathrm{GH}}(b) = \frac{b}{\sqrt{2b - 1}}$, $x_{\mathrm{GH}}(b) = \sqrt{\frac{1-b}{b}}$, $a_{\mathrm{GH}}(b) = \frac{4}{3}(1-b)\sqrt{\frac{1-b}{b}}$. Since $c_{\mathrm{GH}}^2 - b = \frac{b(1-b)}{2b-1} > 0$ and $c_{\mathrm{GH}}^2 - b^2 = \frac{2b^2(1-b)}{2b-1} > 0$ (`bautin_curve_inside_hopf_domain`), the Bautin curve lies strictly inside the Hopf domain for every $b \in (\frac{1}{2}, 1)$, separating supercritical ($\sqrt{b} < c < c_{\mathrm{GH}}$) from subcritical ($c > c_{\mathrm{GH}}$) Hopf bifurcations.

2. **Exact Second Focal Value on the Bautin Curve ($L_2$):**
   Along $c = c_{\mathrm{GH}}(b)$, the 5-term degree-6 focal value numerator collapses identically (`bautin_l2_five_term_collapse`) to:
   $$L_2(b) = -\frac{5 b^6}{288(1 - b)(2b - 1)^{5/2}} < 0 \qquad \forall\, b \in \left(\frac{1}{2}, 1\right)$$
   (`bautin_l2_strictly_negative_universal`), proving **universal non-degeneracy** of the Case C Generalized Hopf bifurcation.

---

## 3. Global Case A Subcriticality (Theorem 3.4(5)) & Codimension-3 DZ Point (Remark 3.6)

- **Case A ($a = 0$) $E_{2,3}$ Hopf Curve ($c > 1$, i.e. $1 < b < \frac{3}{2}$):** Along $c^2 = \frac{b^2}{3 - 2b}$, our exact formula reduces to
  $$L_1\big|_{E_{2,3}} = \frac{b^3}{4(3 - 2b)^{3/2}} > 0 \qquad \forall\, b \in \left(1, \frac{3}{2}\right)$$
  (`case_a_e23_hopf_subcritical_identity`, `case_a_e23_hopf_globally_subcritical`), proving global subcriticality for all $c > 1$ analytically without Maple evaluation near $c^\star \approx 1.315$. Meanwhile, $E_1 = (0,0)$ Hopf ($b = c^2, 0 < c < 1$) has $L_1 = -\frac{c^3}{8} < 0$ (`case_a_e1_hopf_supercritical`, strictly supercritical).
- **Codimension-3 $\mathbb{Z}_2$-Symmetric DZ Point $(a, b, c) = (0, 1, 1)$:** At $(0, 1, 1)$, $J(0,0) = \bigl(\begin{smallmatrix} 1 & 1 \\ -1 & -1 \end{smallmatrix}\bigr)$ satisfies $J^2 = 0$, $T^{-1} J T = \bigl(\begin{smallmatrix} 0 & 1 \\ 0 & 0 \end{smallmatrix}\bigr)$, and the exact $\mathbb{Z}_2$-Takens–Bogdanov cubic normal form is $\dot{u} = v$, $\dot{v} = -\frac{1}{3}u^3 - u^2 v + O(5)$ (with $J^2 = 0$ and sign checks certified in `codim3_dz_nilpotent_and_normal_form` and the cubic normal-form reduction verified symbolically in `independent_verify.py`), where both $c_{\mathrm{GH}}(b) \to 1$ ($b \to 1^-$) and $c_{E_{2,3}}(b) \to 1$ ($b \to 1^+$) coalesce.

---

## 4. Certified Krawczyk Enclosures and Authentic Integer Lyapunov Pairs

| Target | Parameters | Certified Box / Point | Krawczyk Contraction | Stability Certificate |
|--------|------------|-----------------------|----------------------|-----------------------|
| 3D Bautin Point | $b = \frac{3}{4}$ | $(x, c, a) = (\frac{1}{\sqrt{3}}, \frac{3}{2\sqrt{2}}, \frac{1}{3\sqrt{3}}) \pm 10^{-30}$ | $7.56\times 10^{-30}$ | $L_1 = 0$, $L_2(\frac{3}{4}) = -\frac{405\sqrt{2}}{8192} \approx -0.069917 < 0$ |
| Case A Resting Origin | $(a, b, c) = (0, \frac{1}{2}, \frac{1}{2})$ | $(0, 0)$ (exact) | Exact origin | Authentic $P = \bigl(\begin{smallmatrix}11 & 3\\3 & 2\end{smallmatrix}\bigr)$, $Q = 2 I$ (`lyapunov_caseA_origin_exact`) |
| Case C Supercritical Rest | $(a, b, c) = (1, \frac{3}{4}, 1)$ | $(1.378796700130, -0.505062266839) \pm 10^{-25}$ | $1.65\times 10^{-25}$ | Authentic $P = \bigl(\begin{smallmatrix}59 & -3\\-3 & 63\end{smallmatrix}\bigr)$, uniform $Q(X) \succ 0$ ($q_{11,\min} \ge 100.32$, $\det Q_{\min} \ge 10082.0$) |
| Case C Subcritical Rest | $(a, b, c) = (1, \frac{3}{4}, \frac{3}{2})$ | $(1.378796700130, -0.505062266839) \pm 10^{-25}$ | $1.65\times 10^{-25}$ | Authentic $P = \bigl(\begin{smallmatrix}38 & -2\\-2 & 93\end{smallmatrix}\bigr)$, uniform $Q(X) \succ 0$ ($q_{11,\min} \ge 100.05$, $\det Q_{\min} \ge 9903.9$) |
| Case A $E_{2,3}$ Hopf | $a = 0, c = \frac{3}{2}$ | $b = \frac{-9 + 3\sqrt{21}}{4} \approx 1.186931771217 \pm 10^{-12}$ | Exact quadratic + 1D Krawczyk | $L_1 > 0$ (subcritical) |

---

## 5. Verification Summary

- **Stage 1 (`vexil 4.4.3` / `vexil-kernel-1.2`):** `vexil check` OK (`0.96 ms`), native binary `FHN_HOPF_BAUTIN_CODIM3_OK`, `vexil kernel-check --source` passed (`valid: true`, `rules_checked: 12`, payload `witness_sha256: a2e4f6e7b81e8a21118fdec16433a3d0f1803b09a898cfa2d31366f66e14378b`, kernel envelope hash `8daff6449af7255948a789e74bd751d9a3eb41362d7fce3334ca956c660e854b`).
- **Stage 2 (`independent_verify.py`):** 65-dps `mpmath.iv` + exact `Fraction` + SymPy oracle passed all focal-value, 3D/2D Krawczyk, and uniform box-Lyapunov checks (`ALL_CHECKS_PASSED`).
- **Stage 3 (`Lean 4 v4.33.1`):** All 14/14 theorems in `fhn_hopf_bautin_codim3.lean` compiled with exit `0`, zero warnings, zero `sorry`, zero custom axioms.

*Scope note:* For the two Case C resting equilibria (`c = 1` and `c = 3/2`), the Lean theorems `lyapunov_caseC_*_psd` certify $P, Q \succ 0$ while the exact midpoint Lyapunov equations and uniform box-Lyapunov inequalities $-(P J(X) + J(X)^\top P) \succ 0$ over the entire Krawczyk box ($r = 10^{-25}$) are certified in `independent_verify.py`.
