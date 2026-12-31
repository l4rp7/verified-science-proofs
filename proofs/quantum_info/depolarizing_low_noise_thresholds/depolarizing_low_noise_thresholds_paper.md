# Certified Low-Noise Quantum Capacity Thresholds and Finite-Block Superadditivity Witnesses for the Qubit Depolarizing Channel

**Author:** Shlok Bendkule (ORCID: 0009-0004-8376-4387)  
**Target Reference:** Hassan Khodaiemehr & Chen Feng (15 Dec 2026), *On the Low-Noise Quantum Capacity of the Depolarizing Channel*, `arXiv:2612.27233v1` (DOI: `10.48550/arXiv.2612.27233`)  
**Verification Pipeline:** Triple-Oracle Fail-Closed CAP — Stage 1 Vexil `v4.3.0` (`vexil-kernel-1.2`), Stage 2 Independent 65-Digit `mpmath.iv` Interval Arithmetic (zero `float64`, zero finite differences), Stage 3 Lean 4 `v4.33.1` (zero `sorry`, zero custom axioms).

## 1. Scientific Context and Honest Scope Boundary

The quantum capacity $Q(\mathcal{D}_q)$ of the qubit depolarizing channel
$$\mathcal{D}_q(\rho) = (1 - q)\rho + \frac{q}{3}(X\rho X + Y\rho Y + Z\rho Z), \qquad q \in (0, 3/4),$$
is unknown at every $q \in (0, 1/4)$. The hashing rate is
$$h_{\mathrm{hash}}(q) = 1 - H_4(q) = 1 + q\log_2\!\left(\frac{q}{3}\right) + (1-q)\log_2(1-q),$$
with shrinking factor $\lambda(q) = 1 - \frac{4}{3}q$ and environment curvature base
$$\beta(q) = \frac{2q}{3} + 2\sqrt{(1-q)\frac{q}{3}} = \frac{1}{2}\!\left(1 - \lambda + \sqrt{(1+3\lambda)(1-\lambda)}\right).$$

In `arXiv:2612.27233v1` (15 Dec 2026), Khodaiemehr and Feng derive a local curvature theory and finite-block witnesses for the Low-Noise Hashing Conjecture (Conjecture I.1), explicitly noting that their numerical checks were AI-assisted with no human peer review and no Lean formalization.

**What this bundle rigorously certifies (and what it does NOT claim):**
- **Certified:** (1) All algebraic, transcendental, and radical threshold enclosures ($q_s, q_c, q_b, q_{\mathrm{hash}}$) and their strict ordering $0 < q_s < q_c < q_b < q_{\mathrm{hash}} < 1/4$; (2) exact formal Lean 4 proof of Eq. (12) linking $\beta(\lambda) = \lambda^2$ to the plastic-number cubic $\lambda_b^3 + \lambda_b^2 - 1 = 0$ and $\varrho^3 = \varrho + 1$; (3) global strict monotonicity of the curvature ratio $R(q) = \beta(q)/\lambda(q)^2$ on $[0.01, 0.24]$; (4) both Theorem III.4 finite-block witnesses **plus sharpness** of the minimal even weight ($w=1040$ at $q=0.185$ and $w=234$ at $q=0.188$); and (5) the exact 5-qubit even-weight $Z$ stabilizer code superadditivity witness at $q = 0.1892$ together with its exact crossover threshold $q_5^* \approx 0.1891460254$.
- **Not claimed:** This bundle does **not** resolve the global open Low-Noise Hashing Conjecture (Conjecture I.1: whether $Q(\mathcal{D}_q) = h_{\mathrm{hash}}(q)$ for all $n$-letter inputs at small $q > 0$), nor does it formalize the analytic random-walk / Harris-inequality proofs of Theorems III.2, V.12, or V.13 in Lean 4; those analytic theorems of `arXiv:2612.27233v1` remain the theoretical framework linking the certified curvature and threshold quantities to $n$-letter coherent information.

## 2. Certified Threshold Enclosures (65-Digit `mpmath.iv`)

| Quantity | Defining Relation | Certified 65-Digit Interval Enclosure (truncated display; width $< 10^{-59}$) | Published (`arXiv:2612.27233v1`) |
| :--- | :--- | :--- | :--- |
| Plastic number $\varrho$ | $\varrho^3 - \varrho - 1 = 0$ | `[1.32471795724474602596090885448, 1.32471795724474602596090885448]` | $\varrho$ |
| Critical shrinking $\lambda_b$ | $\lambda_b^3 + \lambda_b^2 - 1 = 0$, $\lambda_b = 1/\varrho$ | `[0.754877666246692760049508896359, 0.754877666246692760049508896359]` | $\lambda_b$ |
| Local-maximality ceiling $q_b$ | $\frac{3}{4}(1 - \lambda_b) = \frac{3}{4}(2 - \varrho^2)$ | `[0.183841750314980429962868327731, 0.183841750314980429962868327731]` | `0.1838418` |
| Hashing threshold $q_{\mathrm{hash}}$ | $1 - H_4(q_{\mathrm{hash}}) = 0$ | `[0.189289624915231762602394693365, 0.189289624915231762602394693365]` | `0.189289624915` |
| Stabilizer converse $q_s$ | $(2 - \sqrt{3})/4$ | `[0.0669872981077806766181384146235, 0.0669872981077806766181384146235]` | `0.0669872` |
| CSS converse $q_c$ | $\frac{3}{4}(1 - \sqrt{2\sqrt{2}-2})$ | `[0.0673652091566589880434633632663, 0.0673652091566589880434633632663]` | `0.0673652` |

Exact interval subdivision across 230 subintervals of $[0.01, 0.24]$ certifies $\frac{d}{dq}\!\left(\beta(q)/\lambda(q)^2\right) \ge 4.35847 > 0$ uniformly, establishing $\beta(q) < \lambda(q)^2$ for $q \in [0.01, q_b)$ and $\beta(q) > \lambda(q)^2$ for $q \in (q_b, 0.24]$.

## 3. Certified Sharpness of Theorem III.4 Finite-Block Witnesses

Theorem III.4 guarantees positive second-order curvature (beating hashing on a finite block of even weight $w$) whenever $R(q)^w = (\beta(q)/\lambda(q)^2)^w > 2(w+1)$.
- **At $q = 0.185 = 37/200$:**
  - Continuous crossing enclosed by Stage 1 Krawczyk: $w^*(0.185) \approx 1038.674099346$.
  - $R(0.185)^{1040} = 2099.72616727991668\ldots > 2082 = 2(1040+1)$ (65-digit enclosure in `verification_receipt.json`; matches published `2099.73... > 2082`).
  - $R(0.185)^{1038} = 2069.0638179564703\ldots < 2078 = 2(1038+1)$, proving $w = 1040$ is the **exact sharp minimal even weight** for Theorem III.4 at $q = 0.185$.
- **At $q = 0.188 = 47/250$:**
  - Continuous crossing enclosed by Stage 1 Krawczyk: $w^*(0.188) \approx 233.472657402$.
  - $R(0.188)^{234} = 475.505386517903989\ldots > 470 = 2(234+1)$ (matches published `475.51... > 470`).
  - $R(0.188)^{232} = 451.100979958134765\ldots < 466 = 2(232+1)$, proving $w = 234$ is the **exact sharp minimal even weight** for Theorem III.4 at $q = 0.188$.

## 4. Certified 5-Qubit Even-Weight $Z$ Stabilizer Code Superadditivity Witness

For the 5-qubit even-weight $Z$ stabilizer code (5-qubit repetition code) under $\mathcal{D}_q^{\otimes 5}$ with $p_{\mathrm{nf}} = 1 - \frac{2q}{3}$, $p_{\mathrm{f}} = \frac{2q}{3}$, and $\lambda = 1 - \frac{4q}{3}$, the exact 32-eigenvalue output spectrum $\rho_B$ and 64-eigenvalue joint spectrum $\rho_{RB}$ satisfy $\mathrm{Tr}(\rho_B) = \mathrm{Tr}(\rho_{RB}) = 1$ with all eigenvalues strictly positive. At $q = 0.1892 = 473/2500$:
- $I_c(\mathcal{D}_{0.1892}^{\otimes 5}) / \ln 2 = 0.0025270514782031246922\ldots\text{ bits}$ (matches published `0.0025270...`).
- $5\,h_{\mathrm{hash}}(0.1892) = 0.0016508797844153724919\ldots\text{ bits}$ (matches published `0.0016509...`).
- Strictly positive superadditivity gap: $\Delta I_5 = 0.0008761716937877522\ldots\text{ bits} > 0$.
- Certified exact 5-qubit crossover threshold: $q_5^* = 0.18914602543440330928746\ldots$ (bracketed to $\pm 10^{-25}$ in `verification_receipt.json`).

## 5. Triple-Oracle Verification Summary

1. **Stage 1 (`vexil 4.3.0`, `vexil-kernel-1.2`):** 11/11 proof steps VALID (`3 ExactLinearConservation`, `7 KrawczykRootWitness` with exact integer DAG coefficients, `1 ExactIntegerSylvesterPSD (exact Choi-Jamiolkowski state block)`), cryptographically bound to `source_sha256` and `module_sha256`.
2. **Stage 2 (`independent_verify.py`, 65-digit `mpmath.iv`):** PASS (`float64_used: false`, `finite_differences_used: false`).
3. **Stage 3 (`depolarizing_low_noise_thresholds.lean`, Lean 4 `v4.33.1`):** PASS with 0 `sorry` and 0 custom axioms (`depol_pauli_trace_conservation`, `choi_block_psd_m2`, `qs_exact_bracket`, `qc_exact_bracket`, `lambda_b_cubic_sign_change`, `qb_from_lambda_b_bracket`, `strict_threshold_ordering_chain` depend on 0 axioms; `eq12_curvature_cubic_identity`, `plastic_reciprocal_homogenized`, `plastic_closed_form_homogenized` depend only on standard Lean 4 core axioms `[propext, Classical.choice, Quot.sound]`).
