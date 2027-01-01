# Exact Fold-of-Pitchfork Boundary, Codimension-2 Tricritical Point, Saddle-Node Correction, and Hamiltonian Hessian Stability in the 2D BEC LHY Josephson Dimer

**Author:** Shlok Bendkule (ORCID: 0009-0004-8376-4387)  
**Primary Source:** S. R. Otajonov & F. Kh. Abdullaev, *"Josephson Dynamics of 2D Bose-Einstein Condensates in Dual-Core Trap: Homogeneous, Droplet-Droplet, and Vortex-Vortex Regimes"*, `arXiv:2602.05001v2` (2026), Section III (Eqs. 4–5, 12–14, Figs. 6–7).  
**Verification Stack:** Vexil `v4.4.3` (`main` commit `bd366924a55c`, `vexil-kernel-1.2`, 13 rules checked) + Independent 65-dps `mpmath.iv` / exact `Fraction` oracle + Pure Lean 4 `v4.33.1` (zero imports, zero `sorry`, standard/zero axioms).

## 1. Governing Hamiltonian System and Open Questions

For a 2D Bose–Einstein condensate with Lee–Huang–Yang (LHY) quantum fluctuations in a symmetric dual-core trap, the canonical population-imbalance and relative-phase coordinates $(Z, \theta) \in (-1, 1) \times [-\pi, \pi)$ obey the Hamiltonian system (Sec. III, Eqs. 4–5 of `arXiv:2602.05001v2`):

$$H(Z, \theta) = 2\kappa\sqrt{1 - Z^2}\cos\theta + \frac{q N}{2} Z^2 - \frac{2g}{5}\left(\frac{N}{2}\right)^{3/2}\left[(1+Z)^{5/2} + (1-Z)^{5/2}\right],$$
$$\dot{Z} = -\frac{\partial H}{\partial \theta} = 2\kappa\sqrt{1 - Z^2}\sin\theta, \qquad \dot{\theta} = \frac{\partial H}{\partial Z} = -\frac{2\kappa Z\cos\theta}{\sqrt{1-Z^2}} + q N Z - g\left(\frac{N}{2}\right)^{3/2}\left[(1+Z)^{3/2} - (1-Z)^{3/2}\right] \equiv F(Z).$$

Equilibria lie on the zero-phase ($\theta^* = 0$, $\sigma = +1$) and $\pi$-phase ($\theta^* = \pi$, $\sigma = -1$) manifolds with $F(Z^*) = 0$. Expanding $F(Z) = \alpha(N) Z + \beta(N) Z^3 + \gamma(N) Z^5 + \mathcal{O}(Z^7)$ gives Eqs. (12)–(14):

$$\alpha(N) = -\frac{3g N^{3/2}}{2\sqrt{2}} - 2\kappa\sigma + q N, \qquad \beta(N) = \frac{g N^{3/2}}{16\sqrt{2}} - \kappa\sigma, \qquad \gamma(N) = \frac{3}{512}\left(\sqrt{2} g N^{3/2} - 128\kappa\sigma\right).$$

Otajonov & Abdullaev numerically reported benchmark thresholds at $(q=1, g=1, \kappa=0.01)$: $N_{b,1} \simeq 0.0239252$, $N_{b,2} \simeq 0.847427$, $N_s \simeq 0.876157$ in Fig. 6b (also rounded to $0.8762$ later in Sec. III.2), and $N_b \simeq 0.927631$ ($\sigma=-1$). While their Fig. 7 discussion notes qualitatively that zero-phase bifurcations vanish at sufficiently strong tunneling $\kappa$, they did not derive the exact existence boundary $\kappa_{\max}(q, g)$ or codimension-2 tricritical boundary $\kappa_{\mathrm{TC}}(q, g)$, and their Sec. III.2 text contradicts the Fig. 6c caption by calling the $\pi$-phase pitchfork subcritical in the text versus supercritical in the caption.

## 2. Certified Theorems

### Theorem 1 (Exact Fold-of-Pitchfork Existence Boundary, $\sigma = +1$)
Setting $x := \sqrt{N/2} > 0$ transforms $\alpha(N) = 0$ into the exact cubic $P_\sigma(x) = 3g x^3 - 2q x^2 + 2\kappa\sigma = 0$. For $\sigma = +1$, the cleared-denominator polynomial satisfies the exact algebraic identity (Lean 4: `fold_of_pitchfork_factorization`):

$$243 g^2 \left(3g x^3 - 2q x^2 + 2\kappa\right) = (9g x - 4q)^2 (9g x + 2q) + 2\left(243 g^2 \kappa - 16 q^3\right).$$

Consequently, zero-phase symmetry-breaking pitchfork bifurcations exist **if and only if**
$$0 < \kappa \le \kappa_{\max}(q, g) := \frac{16 q^3}{243 g^2}, \qquad N_{\mathrm{double}}(q, g) = \frac{32 q^2}{81 g^2}.$$
For all $\kappa > \kappa_{\max}(q, g)$ (for $q=g=1$: $\kappa > \frac{16}{243} \approx 0.06584362$), $P_{+1}(x) > 0$ strictly for all $x > 0$ (`no_zero_phase_pitchfork_above_kappa_max`), making the qualitative Fig. 7 observation in `arXiv:2602.05001v2` exact across all $(q, g, \kappa) > 0$.

### Theorem 2 (Exact Codimension-2 Tricritical Point & Local Subcriticality Boundary, $\sigma = +1$)
The simultaneous degeneracy $\alpha(N) = \beta(N) = 0$ on the zero-phase manifold admits a unique positive solution for all $q, g > 0$ (Lean 4: `tricritical_alpha_zero`, `tricritical_beta_zero`, `tricritical_gamma_negative`):

$$\kappa_{\mathrm{TC}}(q, g) = \frac{64 q^3}{2197 g^2}, \qquad N_{\mathrm{TC}}(q, g) = \frac{128 q^2}{169 g^2}, \qquad \gamma(N_{\mathrm{TC}}) = -\frac{9}{16}\kappa_{\mathrm{TC}} = -\frac{36 q^3}{2197 g^2} < 0.$$

Because $\gamma(N_{\mathrm{TC}}) < 0$ strictly, this is a nondegenerate codimension-2 tricritical point ($q=g=1$: $\kappa_{\mathrm{TC}} = \frac{64}{2197} \approx 0.02913063$, $N_{\mathrm{TC}} = \frac{128}{169} \approx 0.75739645$). For $0 < \kappa < \kappa_{\mathrm{TC}}$, the upper pitchfork $N_{b,2}$ is locally subcritical ($\beta(N_{b,2}) > 0$); for $\kappa_{\mathrm{TC}} < \kappa < \kappa_{\max}$, both $N_{b,1}$ and $N_{b,2}$ are locally supercritical ($\beta < 0$), terminating the local subcritical pitchfork at $Z = 0$. (This is a local normal-form certificate at $Z=0$; it does not claim a global nonexistence proof for distant off-axis saddle-node folds on $Z \in (0, 1)$ at $\kappa > \kappa_{\mathrm{TC}}$.)

### Theorem 3 (Universal $\pi$-Phase Supercriticality, $\sigma = -1$)
For $\sigma = -1$ and all $q, g, \kappa > 0$, $P_{-1}(x) = 3g x^3 - 2q x^2 - 2\kappa = 0$ has a unique positive root $x_b > \frac{2q}{3g}$ and $\beta(N) = \frac{g x^3}{8} + \kappa > 0$ globally (`pi_phase_beta_strict_pos`). Because $\partial_\theta^2 H(Z^*, \pi) = 2\kappa\sqrt{1-(Z^*)^2} > 0$, the symmetric equilibrium $(0, \pi)$ is a strict local minimum of $H$ (Dirichlet-stable center) for $N < N_b$ and bifurcates supercritically into two Dirichlet-stable symmetry-broken centers $(\pm Z^*, \pi)$ for $N > N_b$. This resolves the internal contradiction in `arXiv:2602.05001v2` (where the Fig. 6c caption states supercritical while the Sec. III.2 text calls it subcritical) in favor of universal supercriticality.

### Theorem 4 (Certified Krawczyk Enclosures & Digit-Level Correction to Published Fig. 6b $N_s$)
At $(q=1, g=1, \kappa=0.01)$, 1D/2D Krawczyk contractions in `vexil-kernel-1.2` and 65-dps `mpmath.iv` certify:
- $N_{b,1} \in [0.02392517362, 0.02392517450]$ ($\beta < 0$, supercritical; matches published `0.0239252`),
- $N_{b,2} \in [0.84742692210, 0.84742692731]$ ($\beta > 0$, subcritical; matches published `0.847427`),
- $N_b^{(\pi)} \in [0.92763147976, 0.92763148520]$ ($\beta > 0$, supercritical; matches published `0.927631`),
- **Exact Saddle-Node Fold ($F = \partial_Z F = 0$, 2D Krawczyk `||M||_inf = 3.17e-7`):**
  $$N_s \in [0.87620162563, \; 0.87620163092], \qquad Z_s \in [0.81582085334, \; 0.81582085534].$$
  This sharpens and corrects the 5th significant digit of the Fig. 6b numerical estimate $N_s \simeq 0.876157$ by $+4.46 \times 10^{-5}$ (and agrees with the 4-digit value $0.8762$ quoted later in Sec. III.2).

### Theorem 5 (Authentic Hamiltonian Hessian Dirichlet Stability in the 2D Dimer)
By Dirichlet's theorem for conservative 2D Hamiltonian systems, strict positive definiteness of $\nabla^2(\pm H)$ certifies nonlinear Lyapunov stability of equilibrium centers of the 2D dimer ODE (Eqs. 4–5). We certify three exact rational-cleared integer Hessians via `ExactIntegerSylvesterPSD` (zero approximation):
- Zero-phase pre-pitchfork center $(0, 0)$ at $N = \frac{1}{50}$: $1000\,\nabla^2(-H) = \mathrm{diag}(3, 20) \succ 0$,
- Zero-phase post-hysteresis center $(0, 0)$ at $N = \frac{8}{9}$: $50\,\nabla^2(-H) = \mathrm{diag}(1, 1) \succ 0$,
- $\pi$-phase pre-pitchfork center $(0, \pi)$ at $N = \frac{1}{2}$: $200\,\nabla^2(H) = \mathrm{diag}(29, 4) \succ 0$,
together with uniform interval-box Hessian PD for the symmetry-broken hysteresis center $Z_c \approx 0.922544$ at $N = 0.86$ (coexisting with the inner saddle $Z_u \approx 0.488714$) and the $\pi$-phase symmetry-broken center $Z^* \approx 0.764999$ at $N = 1.0$. (Stability is certified specifically at these 3 exact rational dimer equilibria and 2 certified interval boxes in the 2D two-mode Hamiltonian model, not across full $N$-families or the full extended 2D GPE.)
