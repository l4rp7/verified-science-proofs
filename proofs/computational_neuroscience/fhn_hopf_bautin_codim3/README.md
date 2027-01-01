# 3-Parameter FitzHugh–Nagumo Model — Hopf Criticality, Bautin Curve & Codimension-3 DZ Point

- **Domain:** `computational_neuroscience`
- **Primary Reference:** Alexandre A. P. Rodrigues & Nasrin Sadri, *"FitzHugh-Nagumo equation: bifurcations, slow-fast system and dynamics near infinity"*, `arXiv:2507.01623v4` (31 May 2026), System (3.1), Theorem 3.4(5), Remark 3.6, Remark 3.13
- **Author:** Shlok Bendkule (ORCID: `0009-0004-8376-4387`)

## Key Certified Findings
1. **Remark 3.13 Resolved:** Exact First Lyapunov focal value $L_1(b,c) = \frac{c^3((2b-1)c^2 - b^2)}{8(c^2 - b^2)}$ proves global supercriticality for $0 < b \le \frac{1}{2}$ and exact Bautin curve $c_{\mathrm{GH}}(b) = \frac{b}{\sqrt{2b-1}}$ for $\frac{1}{2} < b < 1$.
2. **Universal Bautin Non-Degeneracy:** Exact Second Lyapunov focal value $L_2(b) = -\frac{5b^6}{288(1-b)(2b-1)^{5/2}} < 0$ for all $b \in (\frac{1}{2}, 1)$.
3. **Theorem 3.4(5) & Remark 3.6 Resolved:** Global Case A $E_{2,3}$ subcriticality $L_1 = \frac{b^3}{4(3-2b)^{3/2}} > 0$ for all $c > 1$ (no Maple reliance) and exact codim-3 $\mathbb{Z}_2$-DZ normal form $(a_{\mathrm{BT}}, b_{\mathrm{BT}}) = (-\frac{1}{3}, -1)$ at $(0, 1, 1)$.

## Reproduction
```bash
vexil check fhn_hopf_bautin_codim3.vxl
vexil build fhn_hopf_bautin_codim3.vxl -o /tmp/fhn_bin && /tmp/fhn_bin
vexil kernel-check fhn_hopf_bautin_codim3.witness.v1.json --source fhn_hopf_bautin_codim3.vxl
python3 independent_verify.py
lean fhn_hopf_bautin_codim3.lean
```
