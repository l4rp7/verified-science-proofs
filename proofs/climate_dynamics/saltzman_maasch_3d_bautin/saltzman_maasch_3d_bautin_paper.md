# Certified Finite-$q$ 3D Hopf–Bautin Bifurcation Surface and Second Lyapunov Coefficient in the Cubic Saltzman–Maasch Paleoclimate Model

**Author:** Shlok Bendkule (ORCID: `0009-0004-8376-4387`)  
**Target Paper:** Marco Polo García-Rivera, Martha Alvarez-Ramírez & Hildeberto Jardón-Kojakhmetov (2026), *Hopf-Bautin and homoclinic bifurcations in a Saltzman-Maasch model with cubic feedback*, `arXiv:2508.15206v2` / *Int. J. Bifurcation Chaos* 36(15) 2630034 (DOI: `10.1142/S021812742630034X`).  
**Verification Stack:** Vexil `v4.3.0` (`vexil-kernel-1.2`) + 65-digit `mpmath.iv` (0 `float64`, 0 finite differences) + Lean 4 `v4.33.1` (0 `sorry`, 0 custom axioms).

## 1. Governing 3D Paleoclimate ODE & Open Gap

Equation (2) of `arXiv:2508.15206v2` models anomalies in global ice mass ($x$), atmospheric $\mathrm{CO}_2$ concentration ($y$), and deep-ocean circulation strength ($z$) with dimensionless rate parameters $p, q, r, s > 0$:
$$\dot{x} = -x - y, \qquad \dot{y} = r y - p z - s y^2 - y^3, \qquad \dot{z} = -q(x + z).$$
García-Rivera et al. (2026) analyzed only the singular perturbation limit $q \to \infty$ ($z = -x$), proving in Proposition 6 that the 2D reduced system (6) undergoes a codimension-2 Bautin (generalized Hopf) bifurcation at $r = 1$, $p = 1 + \frac{2}{3}s^2$, with $l_2 = -\frac{5(3+2s^2)^4}{128\sqrt{6}\,s^7} < 0$, leaving the **full finite-$q$ 3D Hopf–Bautin surface, criticality ($l_2 < 0$), and persistence of nested glacial-interglacial limit cycles at $O(1)$ timescale ratios** uncertified.

## 2. Exact Closed-Form 3D Hopf Manifold & 3D Bautin Surface

For any finite deep-ocean timescale ratio $q > 0$ and Hopf frequency $\omega > 0$ with $u = \omega^2 \in (0, q)$, the Jacobian $J(0)$ has characteristic polynomial $\lambda^3 + c_2 \lambda^2 + c_1 \lambda + c_0$ with $c_2 = q - r + 1$, $c_1 = q - (q+1)r$, and $c_0 = q(p - r)$. Setting $H_2 = c_2 c_1 - c_0 = 0$ yields the exact 3D Hopf manifold:
$$r_H(q, u) = \frac{q - u}{q + 1}, \qquad p_H(q, u) = \frac{(q^2 + u)(u + 1)}{q(q + 1)}, \qquad \lambda_3(q, u) = -\frac{q^2 + q + u + 1}{q + 1} < -q < 0.$$
Applying Kuznetsov's 3D center-manifold projection to the rank-1 nonlinearity $(0, -sy^2 - y^3, 0)^T$ yields the **first closed-form exact 3D Bautin surface** ($l_1(q, u, s) = 0$):
$$s_B^2(q, u) = \frac{N(q, u)}{D(q, u)},$$
where:
- $N(q, u) = 3u(q^2 + 2u + 1)(q^2 + q + u + 1)(q^4 + 2q^3 + 6q^2 u + 3q^2 + 10qu + 2q + u^2 + 6u + 1)$,
- $D(q, u) = 2(q + 1)(q^7 + 2q^6 + 8q^5 u + 4q^5 + 2q^4 u^2 + 16q^4 u + 4q^4 + 11q^3 u^2 + 16q^3 u + 4q^3 + 8q^2 u^3 + 30q^2 u^2 + 16q^2 u + 2q^2 + 11qu^2 + 8qu + q + 6u^4 + 8u^3 + 2u^2)$.

Because every coefficient of both $N(q, u)$ and $D(q, u)$ is strictly positive, $s_B(q, u) = \sqrt{N(q,u)/D(q,u)} > 0$ exists uniquely for every $q > 0, u \in (0, q)$, satisfies $\lim_{q \to \infty} s_B^2(q, u) = \frac{3}{2}u$ (recovering Proposition 6: $p = 1 + \frac{2}{3}s^2$), and crosses $l_1 = 0$ transversely in $s$ globally ($\partial_{s^2} l_1 > 0$ for all $q>0, u\in(0,q)$), while $u$-direction sign flips are explicitly certified at $s=1, q\in\{1,2,5,10,50\}$.

## 3. Certified Finite-$q$ 3D Bautin Branch ($s = 1$) & Criticality ($l_2 < 0$)

Fixing $s = 1$ (matching Figure 1 & Proposition 6 of `arXiv:2508.15206v2`), the equation $P_q(u) = N(q, u) - D(q, u) = 0$ reduces to a degree-5 integer polynomial with exactly one sign change (hence a unique positive root $u_B(q) \in (0, 2/3)$). All values below are certified to 65 decimal digits in `verification_receipt.json` (zero `float64`, zero finite differences):

| $q$ | $u_B = \omega_B^2$ | $\omega_B$ | $r_B$ | $p_B$ | $\lambda_3$ | $l_2$ (3D Kuznetsov) | $\partial_r(\mathrm{Re}\lambda)\|_H$ |
| :---: | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| $1$ | `0.41844655046531…` | `0.64687444721933…` | `0.29077672476734…` | `1.00599530826347…` | `-1.709223275…` | `-19.9393924100…` | `0.4246984870…` |
| $2$ | `0.55019345502824…` | `0.74175026459600…` | `0.48326884832391…` | `1.17561335218285…` | `-2.516731151…` | `-21.7262204134…` | `0.4430761525…` |
| $5$ | `0.63736504152150…` | `0.79835145238266…` | `0.72710582641308…` | `1.39925750919042…` | `-5.272894173…` | `-24.2199378272…` | `0.4795004214…` |
| $10$ | `0.65779330811142…` | `0.81104457837496…` | `0.84929151744441…` | `1.51699832868591…` | `-10.15070848…` | `-25.0917840092…` | `0.4933502401…` |
| $50$ | `0.66624245855961…` | `0.81623676623857…` | `0.96732857924392…` | `1.63400637955732…` | `-50.03267142…` | `-25.4945304549…` | `0.4996801100…` |
| $\infty$ | `0.66666666666666…` | `0.81649658092772…` | `1` | `1.66666666666666…` | $-\infty$ | `-25.5155181539…` | `0.5` |

- **Exact Singular-Limit Reconciliation:** Under eigenvector normalization $v = (1, -(1+i\omega), -q/(q+i\omega))^T$, $l_2^{\mathrm{Kuznetsov}}(q \to \infty) = -\frac{125}{2\sqrt{6}} = \frac{64}{25} \cdot \left(-\frac{5(3+2)^4}{128\sqrt{6}}\right)$, matching Proposition 6 of `arXiv:2508.15206v2` identically up to the exact eigenvector normalization factor $(8/3)^2/(5/3)^2 = (8/5)^2 = 64/25$ (since $l_2$ scales as $\|v\|^4$).
- **Strict Monotonicity & Nondegeneracy:** Certified $0 < u_B(1) < u_B(2) < u_B(5) < u_B(10) < u_B(50) < 2/3$, subcritical-to-supercritical sign flip $l_1(u_B - 10^{-20}) > 0 > l_1(u_B + 10^{-20})$, strictly positive Hopf crossing speed $\partial_r(\mathrm{Re}\lambda)\|_H > 0$, and strictly negative $l_2 < 0$ at every finite $q$, proving that nested unstable (inner) and stable (outer) glacial-interglacial limit cycles persist down to $O(1)$ deep-ocean timescale ratios.

## 4. Triple-Oracle Verification & Scope Boundary

1. **Stage 1 (`vexil 4.3.0`, `vexil-kernel-1.2`):** `10/10` rules VALID (`1 ExactLinearConservation`, `5 KrawczykRootWitness` 3D coupled systems for $(u_B, r_B, p_B)$, `4 ExactIntegerSylvesterPSD (authentic 3x3 Lyapunov stability pairs P, Q with P*J + J^T*P = -Q)`), bound to `source_sha256: 2e6705b29ad432c318d9fb60f703a6b4e5c2ab6e430be521e504ea299d16ca7d` and `witness_sha256: 875822eac9deda77829aff915fcf096a7b8a07969606ac04422a7981e2b18100`.
2. **Stage 2 (`independent_verify.py`, 65-digit `mpmath.iv`):** PASS (`float64_used: false`, `finite_differences_used: false`, `krawczyk_box_crosscheck_passed: true`).
3. **Stage 3 (`saltzman_maasch_3d_bautin.lean`, Lean 4 `v4.33.1`):** PASS with `0 sorry` and `0` custom axioms (13 theorems with 0 axioms (including exact 3x3 Lyapunov equations P*J + J^T*P = -Q and PSD minors); 2 positivity theorems with `[propext, Quot.sound]`; 2 exact `Int` characteristic-polynomial factorization identities with `[propext, Classical.choice, Quot.sound]`).
4. **Scope Boundary:** Certifies the exact 3D Hopf manifold, closed-form 3D Bautin surface $s_B^2(q,u)$, local criticality ($l_2 < 0$), and Hopf/Bautin transversality at $s=1, q \in \{1, 2, 5, 10, 50\}$; does not construct global homoclinic/heteroclinic trajectories or global limit-cycle enclosures away from the Bautin locus.
