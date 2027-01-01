# 6D Gauss–Bonnet–AdS Black Hole Multicritical Point Annihilation

**Author:** Shlok Bendkule (ORCID: `0009-0004-8376-4387`)  
**Domain:** `black_hole_thermodynamics` (Astrophysics & General Relativity)  
**Primary Source:** B. Hazarika & P. J. Phukon, *"Brouwer Degree of Thermodynamic Multicritical Points in Black Holes"*, `arXiv:2607.11394v1` (2026), DOI `10.48550/arXiv.2607.11394`, Sec. 5 (Eqs. 43–57).

## Verified Results

1. **Universal Scale-Invariant $3 \to 1$ Annihilation Law:** For all $\alpha > 0$, CP1 and CP2 collide at the exact dimensionless horizon ratio $x_c = r_c^2 / \alpha = \frac{40}{7}$ with $r_c(\alpha) = 2\sqrt{\frac{10}{7}\alpha}$, $P_c(\alpha) = \frac{189}{64000\pi\alpha}$, $q_c(\alpha) = \frac{8\sqrt{330}}{49}\alpha^{3/2}$. Resolves the published $\alpha=0.00805$ (Table 1) vs. $\alpha=0.00815$ (Eq. 53 / Figs. 5–6) discrepancy.
2. **Global Brouwer Charge Conservation:** For all $\alpha > 0$, $0 < q < q_c(\alpha)$ has exactly 3 defects (CP1 saddle $w_1=-1$, CP2 asymptotically stable sink $w_2=+1$, CP3 saddle $w_3=-1$), and $q > q_c(\alpha)$ has exactly 1 defect (CP3 saddle $w_3=-1$), preserving $W_{\mathrm{tot}} = -1$.
3. **Sharp Node-to-Spiral Bifurcation Threshold:** Discovered and certified $\alpha_{\mathrm{spiral}} \in [0.00781620201862, 0.00781620205135]$ (from $P_7(x_{\mathrm{sp}})=0$). For $0 < \alpha < \alpha_{\mathrm{spiral}}$, CP2 exhibits a previously unreported stable spiral (focus) regime ($\Delta < 0$), certified via an exact rational Lyapunov pair at $(\alpha = \frac{7}{1024}, x = 7)$.

## 3-Stage Fail-Closed Reproduction

```bash
# Stage 1: Vexil v4.4.3 compiler, native binary, and vexil-kernel-1.2 witness verification
vexil check bh_gb6d_multicritical_annihilation.vxl
vexil build bh_gb6d_multicritical_annihilation.vxl -o bh_gb6d_bin && ./bh_gb6d_bin
vexil kernel-check bh_gb6d_multicritical_annihilation.witness.v1.json --source bh_gb6d_multicritical_annihilation.vxl

# Stage 2: Independent 65-dps mpmath.iv + exact Fraction oracle
python3 independent_verify.py

# Stage 3: Pure Lean 4 v4.33.1 formal verification (0 sorry, standard/zero axioms)
lean bh_gb6d_multicritical_annihilation.lean

# Integrity check
sha256sum -c SHA256SUMS.txt
```
