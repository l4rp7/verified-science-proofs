# Finite-Stiffness Critical Exceptional Point and Codimension-3 $\mathbb{Z}_2$-Bogdanov–Takens Transition in the Odd von Mises Truss

**Author:** Shlok Bendkule (ORCID: `0009-0004-8376-4387`)  
**Domain:** Mechanical Metamaterials / Non-Reciprocal Active Matter (`mechanical_metamaterials`)  
**Primary Reference:** S. C. Al-Izzi, Y. Du, J. Veenstra, R. G. Morris, J. Binysh, *et al.*, *"Non-reciprocal buckling makes active filaments polyfunctional"*, *PNAS* **123**(11), e2531723123 (2026), DOI: `10.1073/pnas.2531723123`, `arXiv:2510.14725v1` (Supplemental Material §III, Eqs. 47–52).

---

## Abstract

We provide a fail-closed, triply verified computer-assisted proof (Vexil `v4.4.2` / `vexil-kernel-1.2`, independent 65-digit `mpmath.iv` / exact `Fraction` oracle, and Pure Lean 4 `v4.33.1` with zero `sorry` and zero custom axioms) characterizing the finite-stiffness Critical Exceptional Point (CEP) and $\mathbb{Z}_2$-symmetric Takens–Bogdanov normal form of the odd von Mises truss model of Al-Izzi *et al.* (*PNAS* 2026). First, we formally prove that the published finite-$k$ CEP manifold $\mathrm{d}l_c = \frac{45}{2k - 81}$, $(k_c^{\mathrm{o}})^2 = \frac{(k+162)^2}{5(2k-189)(2k-27)}$ is exact, strictly defective ($J_{\mathrm{CEP}}^2 = 0$, $J_{12} J_{21} \neq 0$), and exists as a real CEP of the truncated cubic ODE if and only if $k > \frac{189}{2} = 94.5$. Second, we derive exact closed-form rational expressions for the $\mathbb{Z}_2$-symmetric Bogdanov–Takens cubic normal-form invariants $(a_{\mathrm{BT}}(k), b_{\mathrm{BT}}(k))$ across all finite $k > \frac{189}{2}$. We prove universally in Lean 4 that $b_{\mathrm{BT}}(k) < 0$ for every $k > \frac{189}{2}$, while $a_{\mathrm{BT}}(k)$ undergoes a **unique codimension-3 degenerate $\mathbb{Z}_2$-Bogdanov–Takens sign reversal** at $k^* = 160.714173160988048\ldots$ (unique root of a quintic $P_5(k)$ on $(\frac{189}{2}, \infty)$, certified via Bernstein negativity on $[\frac{189}{2}, 160]$, strict derivative positivity on $[160, \infty)$, exact rational sign change at width $10^{-12}$, and 1D Krawczyk contraction). Above $k^*$ (including $k=1000$ in Al-Izzi *et al.* SM Fig. S4), $(a_{\mathrm{BT}} < 0, b_{\mathrm{BT}} < 0)$ yields the supercritical $-u^3$ unfolding; below $k^*$ on $(94.5, k^*)$, $(a_{\mathrm{BT}} > 0, b_{\mathrm{BT}} < 0)$ flips the local CEP unfolding into the subcritical $+u^3$ universality class. We further certify concrete supercritical ($k=1000$) and subcritical ($k=120$) equilibria via 2D Krawczyk contractions and three authentic $2\times 2$ integer Lyapunov pairs $(P, Q) \succ 0$ satisfying $P J + J^\top P + Q = 0$.

---

## 1. Governing Model (Al-Izzi et al., PNAS 2026, SM §III Eqs. 47–48)

In symmetric and antisymmetric bending coordinates $(\theta_S, \theta_A) \in \mathbb{R}^2$, compression $\mathrm{d}l$, spring stiffness $k > 0$, and odd non-reciprocal coupling $k^{\mathrm{o}} \in \mathbb{R}$, the truncated cubic $\mathbb{Z}_2$-equivariant dynamics ($F(-\theta_S, -\theta_A) = -F(\theta_S, \theta_A)$) are:

$$\dot{\theta}_S = \left(\frac{\mathrm{d}l\,k}{18} - 1\right)\theta_S + \left(\frac{5}{4} - 3\,\mathrm{d}l\right)k^{\mathrm{o}}\theta_A + \left(\frac{3}{2} - \frac{k}{72}\right)\theta_A^2\theta_S + \left(-\frac{81}{2k} - \frac{3}{4}\right)k^{\mathrm{o}}\theta_A\theta_S^2 + \left(\frac{1}{8} - \frac{81}{2k}\right)k^{\mathrm{o}}\theta_A^3 - \frac{k}{54}\theta_S^3,$$

$$\dot{\theta}_A = \left(\frac{\mathrm{d}l\,k}{30} - \frac{18\,\mathrm{d}l}{5} - 1\right)\theta_A + \left(-\frac{6\,\mathrm{d}l}{5} - 1\right)k^{\mathrm{o}}\theta_S + \left(\frac{9}{5} - \frac{k}{90}\right)\theta_A\theta_S^2 + \left(\frac{243}{10k} - \frac{9}{10}\right)k^{\mathrm{o}}\theta_A^2\theta_S + \left(-\frac{k}{120} - \frac{3}{4}\right)\theta_A^3 + \frac{k^{\mathrm{o}}}{5}\theta_S^3.$$

---

## 2. Exact Finite-$k$ CEP Manifold and Sharp Threshold $k > 94.5$

Evaluating the origin Jacobian $J_0 = DF(0, 0)$:
- $\operatorname{Tr}(J_0) = \frac{2(2\,\mathrm{d}l\,k - 81\,\mathrm{d}l - 45)}{45} = 0 \iff \mathrm{d}l_c(k) = \frac{45}{2k - 81}$ (Lean theorem `cep_trace_zero_universal`).
- Substituting $\mathrm{d}l_c(k)$ into $\det(J_0) = 0$ yields (Lean theorems `cep_det_numerator_universal`, `cep_denominator_factorization`):
  $$(k_c^{\mathrm{o}})^2 = \frac{(k + 162)^2}{20k^2 - 2160k + 25515} = \frac{(k + 162)^2}{5(2k - 189)(2k - 27)}.$$
- For physical compression $\mathrm{d}l_c > 0$ ($k > \frac{81}{2} = 40.5$), a real non-reciprocal coupling $k_c^{\mathrm{o}} \in \mathbb{R}$ exists **if and only if $k > \frac{189}{2} = 94.5$**.
- At $(\mathrm{d}l_c(k), k_c^{\mathrm{o}}(k))$, $J_{\mathrm{CEP}}^2 = 0$ identically (`cep_nilpotent_jordan_square`), while both off-diagonal factors $5(2k-189) > 0$ and $-(2k-27) < 0$ are strictly nonzero for all $k > \frac{189}{2}$ (`cep_offdiag_nonzero_above_threshold`), proving a genuine defective $2\times 2$ Jordan block $T^{-1} J_{\mathrm{CEP}} T = \bigl(\begin{smallmatrix} 0 & 1 \\ 0 & 0 \end{smallmatrix}\bigr)$.

---

## 3. Exact $\mathbb{Z}_2$-Takens–Bogdanov Normal Form and Codimension-3 Transition at $k^*$

Transforming to the generalized eigenvector basis $\theta_S = u$, $\theta_A = \frac{-a u + v}{b k_c^{\mathrm{o}}}$ (with $a = \frac{k+162}{2(2k-81)}$, $b = \frac{5(2k-189)}{4(2k-81)}$) and applying the standard cubic near-identity reduction to $\dot{u} = v$, $\dot{v} = a_{\mathrm{BT}}(k) u^3 + b_{\mathrm{BT}}(k) u^2 v + O(5)$ yields exact closed-form rational invariants:

$$a_{\mathrm{BT}}(k) = -\frac{(k + 162)\,P_5(k)}{1350\,k\,(2k - 189)^2(2k - 81)(2k - 27)}, \qquad b_{\mathrm{BT}}(k) = -\frac{P_3(k)}{225\,k\,(2k - 189)},$$

where
$$P_5(k) = 64k^5 - 11016k^4 - 336798k^3 + 74067129k^2 - 76527504k - 15496819560,$$
$$P_3(k) = 44k^3 - 3861k^2 + 21870k - 472392.$$

### Main Structural Theorem (Verified in Pure Lean 4 `v4.33.1` + `vexil-kernel-1.2` + 65-dps `mpmath.iv`)

1. **Universal Negative Nonlinear Damping ($b_{\mathrm{BT}} < 0$):** Setting $2k = 189 + s$ ($s \ge 0$), $8 P_3(k) = 44 s^3 + 17226 s^2 + 1883736 s + 33972858 > 0$ (`bt_damping_shift_identity`, `bt_damping_strictly_positive_num`), so $b_{\mathrm{BT}}(k) < 0$ for every $k > \frac{189}{2}$.
2. **Global Negativity of $P_5$ on $[\frac{189}{2}, 160]$:** Writing $k = \frac{189 u + 320 v}{2(u+v)}$ ($u, v \ge 0, u+v > 0$), all six homogeneous Bernstein coefficients of $32(u+v)^5 P_5(k)$ are strictly negative (`p5_bernstein_identity_on_subcritical_band`, `p5_strictly_negative_on_subcritical_band`), proving $a_{\mathrm{BT}}(k) > 0$ strictly for all $k \in (\frac{189}{2}, 160]$.
3. **Global Strict Monotonicity on $[160, \infty)$:** Shifting $k = 160 + s$ ($s \ge 0$), $P_5'(160+s) = 320 s^4 + 160736 s^3 + 26990886 s^2 + 1683572978 s + 26987923376 > 0$ (`p5_derivative_shift_identity`, `p5_derivative_strictly_positive_ge_160`), and $P_5(161+s) > 0$ (`p5_shift_161_identity`, `p5_strictly_positive_ge_161`).
4. **Unique Codimension-3 Transition $k^*$:** Exact rational evaluation proves $P_5(\frac{160714173160988}{10^{12}}) < 0 < P_5(\frac{160714173160989}{10^{12}})$ (`codim3_k_star_tight_bracket`), and 1D Krawczyk contraction (`codim3_k_star_1d_krawczyk`) certifies:
   $$k^* = 160.714173160988048137042742044317465348502138 \pm 10^{-35}, \quad \mathrm{d}l_c(k^*) \approx 0.187166, \quad k_c^{\mathrm{o}}(k^*) \approx 0.730891.$$

**Physical & Dynamical Consequence:** In Carr's classification of the $\mathbb{Z}_2$-symmetric Bogdanov–Takens bifurcation, the large-$k$ regime studied by Al-Izzi *et al.* ($k > k^*$, e.g. $k=1000$) has $(a_{\mathrm{BT}} < 0, b_{\mathrm{BT}} < 0)$ (supercritical pitchfork and supercritical Hopf bifurcation of the origin for $b_{\mathrm{BT}} < 0$, alongside global snapping cycles), whereas moderate-stiffness trusses with $94.5 < k < k^*$ lie in the opposite $(a_{\mathrm{BT}} > 0, b_{\mathrm{BT}} < 0)$ universality class where the pitchfork of the unbuckled state at the CEP becomes **subcritical** (unstable buckled saddles coexist with the locally stable flat state).

---

## 4. Dual-Regime Krawczyk and Authentic Integer Lyapunov Certificates

| Regime | Parameters $(k, \mathrm{d}l, k^{\mathrm{o}})$ | Certified Equilibrium | Krawczyk Contraction | Stability Certificate |
|--------|----------------------------------------------|-----------------------|----------------------|-----------------------|
| Pre-buckled origin ($k > k^*$) | $(1000, \frac{1}{100}, \frac{1}{5})$ | $(0, 0)$ (exact) | Exact origin | Authentic $2\times 2$ integer Lyapunov $(P_0, Q_0) \succ 0$ (`lyapunov_origin_k1000_exact`) |
| Supercritical buckled ($k > k^*$) | $(1000, \frac{1}{25}, \frac{1}{5})$ | $(0.225567592081603, -0.116280463344364) \pm 10^{-25}$ | $4.56\times 10^{-24}$ | Authentic $P_{\mathrm{buck}} = \bigl(\begin{smallmatrix}32 & 25\\25 & 111\end{smallmatrix}\bigr)$, uniform $Q(X) \succ 0$ ($q_{11,\min} \ge 98.747$, $\det Q_{\min} \ge 9821.5$) |
| Subcritical coexisting ($k < k^*$) | $(120, \frac{283}{1000}, \frac{121}{100})$ | Origin $(0,0)$ **and** saddle $(0.006419158041858, -0.011730940426494) \pm 10^{-25}$ | $1.25\times 10^{-22}$ | Origin: authentic $(P_{120}, Q_{120}) \succ 0$ (`lyapunov_origin_k120_exact`); Saddle: uniform $\det J^*(X) \in [-3.77281\times 10^{-4}, -3.77280\times 10^{-4}] < 0$ |

---

## 5. Scope & Limitations

- All theorems apply rigorously to the truncated cubic $\mathbb{Z}_2$-equivariant odd von Mises truss ODE of Al-Izzi *et al.* (*PNAS* 2026, SM §III Eqs. 47–48). At moderate stiffness $k \in (94.5, k^*)$, $\mathrm{d}l_c(k) \in (0.187, \frac{5}{12}) \approx (0.187, 0.417)$ becomes larger than in the $k \gg 1$ asymptotic limit, so verifying whether quintic/full-trigonometric geometric nonlinearities shift the physical value of $k^*$ in the un-truncated truss is an explicit open follow-up problem.
- Local stability certificates hold in a neighborhood of the certified equilibria; global limit-cycle / heteroclinic-loop enclosures are outside the present 2D algebraic/Lyapunov scope.

---

## 6. Verification Summary

- **Stage 1 (`vexil 4.4.2` / `vexil-kernel-1.2`):** `vexil check` OK (`11.18 ms`), native binary `ODD_VON_MISES_CEP_OK`, `vexil kernel-check --source` passed (`valid: true`, `rules_checked: 12`, payload `witness_sha256: 481c6a5f208cc4975c7c27a6e423d22f8910aa78e5e53e089f34b169f32543c2`, kernel envelope hash `19a401fa1e438ab84b759ccfb592fec26b9e55878b468e5954840ae0262c9947`, file SHA-256 `8ccdca95a49e98c876db033175795e1671c236444c7c9f858613a30b4ef25b50`).
- **Stage 2 (`independent_verify.py`):** 65-dps `mpmath.iv` + exact `Fraction` oracle passed all algebraic, Krawczyk, uniform box-Lyapunov, and uniform saddle checks (`ALL_CHECKS_PASSED`).
- **Stage 3 (`Lean 4 v4.33.1`):** All 17 theorems in `odd_von_mises_cep.lean` compiled with exit code 0, zero `sorry`, zero custom axioms.
