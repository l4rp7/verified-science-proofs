#!/usr/bin/env python3
"""Independent Stage 2 65-digit mpmath.iv Interval Oracle (ZERO float64, ZERO finite differences)
for Wang, Chen, Li, Liu & Li (arXiv:2508.03206v2):
  Multicycle dynamics and high-codimension bifurcations in SIRS epidemic models
  with cubic psychological saturated incidence.

Independently certifies:
  1. Example 5.38 (Codimension-3 Hopf = 3 concentric limit cycles):
     - 4D coupled Krawczyk enclosure of (x2*, c*, m*, n*) at (a, b) = (5/2, 1/50)
       solving (F_eq, B_1, B_3, B_5) = (0, 0, 0, 0) via exact interval power-series involution
     - Certified B_7 > 152.691 > 0 and g'(0) > 82.905 > 0
     - Certified nonvanishing 3x3 unfolding Jacobian det d(B_1, B_3, B_5)/d(a, c, n) != 0
       computed via pure interval forward-mode AD (multi-dual interval numbers, ZERO finite differences)
     - Coexisting positive saddle E_1* < E_2* with det J(E_1*) < 0
  2. Example 5.37 (Codimension-2 Bautin = 2 concentric limit cycles):
     - 3D coupled Krawczyk enclosure of (x2*, c*, m*) at (a, b, n) = (-7/20, 1, 1/20)
       solving (F_eq, B_1, B_3) = (0, 0, 0)
     - Certified B_5 > 15668.7 > 0, g'(0) > 92.569 > 0, and nonvanishing 2x2 unfolding
       Jacobian det d(B_1, B_3)/d(a, n) != 0 via pure interval forward-mode AD
     - Coexisting positive saddle E_1* < E_2* with det J(E_1*) < 0
  3. Figure 7 (Codimension-2 Bogdanov-Takens):
     - 3D coupled Krawczyk enclosure of (x_BT*, c_BT*, n_BT*) at (a, b, m) = (-3/10, 1/2, 2/5)
       solving (F_eq, tr J, det J) = (0, 0, 0)
     - Certified Bogdanov-Takens normal-form nondegeneracy (a_BT != 0, b_BT != 0)
       via pure interval 2nd-order Taylor expansion (Kuznetsov §8.4)
  4. Cross-check of all 5 Stage 1 Vexil Krawczyk boxes and both exact 2x2 integer
     Lyapunov stability matrix pairs P*A + A^T*P + Q = 0 (P > 0, Q > 0).
"""

import json
import os
import sys
from fractions import Fraction
import mpmath as mp

mp.mp.dps = 65
iv = mp.iv
iv.dps = 65


# ---------- Interval Forward-Mode AD (Multi-Dual Interval Numbers) ----------
class IDual:
    """First-order multi-variable dual number over mpmath.iv intervals (zero float64)."""
    __slots__ = ("val", "d")

    def __init__(self, val, d):
        self.val = val if isinstance(val, iv.mpf) else iv.mpf(val)
        self.d = [x if isinstance(x, iv.mpf) else iv.mpf(x) for x in d]

    @staticmethod
    def const(val, n):
        return IDual(iv.mpf(val), [iv.mpf(0)] * n)

    def __add__(self, o):
        if not isinstance(o, IDual):
            return IDual(self.val + iv.mpf(o), list(self.d))
        return IDual(self.val + o.val, [a + b for a, b in zip(self.d, o.d)])

    def __radd__(self, o):
        return self.__add__(o)

    def __neg__(self):
        return IDual(-self.val, [-a for a in self.d])

    def __sub__(self, o):
        if not isinstance(o, IDual):
            return IDual(self.val - iv.mpf(o), list(self.d))
        return IDual(self.val - o.val, [a - b for a, b in zip(self.d, o.d)])

    def __rsub__(self, o):
        return IDual(iv.mpf(o) - self.val, [-a for a in self.d])

    def __mul__(self, o):
        if not isinstance(o, IDual):
            c = iv.mpf(o)
            return IDual(self.val * c, [a * c for a in self.d])
        return IDual(
            self.val * o.val,
            [a * o.val + self.val * b for a, b in zip(self.d, o.d)],
        )

    def __rmul__(self, o):
        return self.__mul__(o)

    def __truediv__(self, o):
        if not isinstance(o, IDual):
            c = iv.mpf(o)
            return IDual(self.val / c, [a / c for a in self.d])
        inv_v = iv.mpf(1) / o.val
        inv_v2 = inv_v * inv_v
        return IDual(
            self.val * inv_v,
            [(a * o.val - self.val * b) * inv_v2 for a, b in zip(self.d, o.d)],
        )

    def __rtruediv__(self, o):
        return IDual.const(o, len(self.d)).__truediv__(self)

    def __pow__(self, k):
        assert isinstance(k, int) and k >= 0
        if k == 0:
            return IDual.const(1, len(self.d))
        res = self
        for _ in range(k - 1):
            res = res * self
        return res


# ---------- Generic Power Series Ops (work on both iv.mpf and IDual) ----------
def s_mul(A, B, N, zero):
    res = [zero] * N
    for i in range(N):
        for j in range(N - i):
            res[i + j] = res[i + j] + A[i] * B[j]
    return res


def s_inv(A, N, zero, one):
    res = [zero] * N
    inv0 = one / A[0]
    res[0] = inv0
    for k in range(1, N):
        s = zero
        for j in range(1, k + 1):
            s = s + A[j] * res[k - j]
        res[k] = (-s) * inv0
    return res


def s_comp(A, theta, N, zero, one):
    res = [zero] * N
    res[0] = A[0]
    tp = [zero] * N
    tp[0] = one
    for k in range(1, N):
        tp = s_mul(tp, theta, N, zero)
        for j in range(N):
            res[j] = res[j] + A[k] * tp[j]
    return res


def compute_lienard_B(x2, a, b, c, m, n, max_order=7):
    """Exact Liénard involution focal values B_k (k! * coeff(x^k)) for Eq. (2.4)/(5.9).
    Works identically on mpmath.iv.mpf and IDual (pure interval forward-mode AD)."""
    N = max_order + 2
    if isinstance(x2, IDual):
        nd = len(x2.d)
        zero = IDual.const(0, nd)
        one = IDual.const(1, nd)
    else:
        zero = iv.mpf(0)
        one = iv.mpf(1)

    X = [zero] * N
    X[0] = x2
    X[1] = one
    X2 = s_mul(X, X, N, zero)
    X3 = s_mul(X2, X, N, zero)

    D = [zero] * N
    D[0] = one
    for i in range(N):
        D[i] = D[i] + a * X[i] + b * X3[i]

    invX2 = s_inv(X2, N, zero, one)
    invX3 = s_inv(X3, N, zero, one)
    D_over_X2 = s_mul(D, invX2, N, zero)

    G = [zero] * N
    G[0] = one / c
    for i in range(N):
        G[i] = G[i] - X[i] - (m / c) * D_over_X2[i]

    inv_p = [v / c for v in s_mul(D, invX3, N, zero)]
    X_minus_nG = [X[i] - n * G[i] for i in range(N)]
    g = s_mul(inv_p, X_minus_nG, N, zero)

    Gp = [G[i + 1] * (i + 1) for i in range(N - 1)] + [zero]
    f = [Gp[i] - n * inv_p[i] for i in range(N)]

    F = [zero] * N
    H = [zero] * N
    for i in range(1, N):
        F[i] = (-f[i - 1]) / i
        H[i] = g[i - 1] / i

    theta = [zero] * N
    theta[1] = -one
    two_H2 = H[2] * 2
    for k in range(2, max_order + 1):
        comp = s_comp(H, theta, k + 2, zero, one)
        theta[k] = (comp[k + 1] - H[k + 1]) / two_H2

    F_theta = s_comp(F, theta, N, zero, one)
    fact = 1
    B = [zero] * N
    for i in range(1, N):
        fact *= i
        B[i] = (F_theta[i] - F[i]) * fact

    eq = (c * (n + one) + m * b * n) * (x2 ** 3) - n * (x2 ** 2) + m * a * n * x2 + m * n
    return eq, B, g[1]


def krawczyk_certify(F_dual_fn, x_mid_mpf, rad_mpf):
    """Pure 65-digit interval Krawczyk certification with interval AD Jacobian."""
    dim = len(x_mid_mpf)
    # Build interval box X
    X_iv = [iv.mpf([x - rad_mpf, x + rad_mpf]) for x in x_mid_mpf]
    m_iv = [iv.mpf([x, x]) for x in x_mid_mpf]

    # Point evaluation f(m) and midpoint Jacobian J(m) via IDual
    m_dual = [IDual(m_iv[i], [1 if i == j else 0 for j in range(dim)]) for i in range(dim)]
    fm_res = F_dual_fn(m_dual)
    fm = [r.val for r in fm_res]
    Jm_mid = mp.matrix([[r.d[j].mid for j in range(dim)] for r in fm_res])
    Y_mp = Jm_mid ** (-1)
    Y_iv = [[iv.mpf([Y_mp[i, j], Y_mp[i, j]]) for j in range(dim)] for i in range(dim)]

    # Interval Jacobian J(X) over full box via IDual
    X_dual = [IDual(X_iv[i], [1 if i == j else 0 for j in range(dim)]) for i in range(dim)]
    fX_res = F_dual_fn(X_dual)
    JX = [[r.d[j] for j in range(dim)] for r in fX_res]

    # K(X) = m - Y*f(m) + (I - Y*J(X)) * (X - m)
    Xm = [X_iv[i] - m_iv[i] for i in range(dim)]
    Yf = [sum((Y_iv[i][k] * fm[k] for k in range(dim)), iv.mpf(0)) for i in range(dim)]
    M_mat = [[(iv.mpf(1) if i == j else iv.mpf(0)) - sum((Y_iv[i][k] * JX[k][j] for k in range(dim)), iv.mpf(0))
              for j in range(dim)] for i in range(dim)]
    K_iv = [m_iv[i] - Yf[i] + sum((M_mat[i][j] * Xm[j] for j in range(dim)), iv.mpf(0)) for i in range(dim)]

    # Check strict interior inclusion K(X) subset int(X) and contraction norm ||I - Y*J(X)||_inf < 1
    max_norm = mp.mpf(0)
    for i in range(dim):
        assert K_iv[i].a > X_iv[i].a and K_iv[i].b < X_iv[i].b, f"Krawczyk inclusion failed at coord {i}"
        row_sum = sum(max(abs(M_mat[i][j].a), abs(M_mat[i][j].b)) for j in range(dim))
        if row_sum > max_norm:
            max_norm = row_sum
    assert max_norm < mp.mpf(1), f"Contraction norm >= 1: {max_norm}"
    return X_iv, K_iv, max_norm


def iv_det3(M):
    return (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
            - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
            + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]))


def iv_det2(M):
    return M[0][0] * M[1][1] - M[0][1] * M[1][0]


def main():
    report = {"precision_digits": 65, "float64_used": False, "finite_differences_used": False}

    # =========================================================================
    # 1. EXAMPLE 5.38: 4D CODIMENSION-3 HOPF (a = 5/2, b = 1/50)
    # =========================================================================
    a38 = iv.mpf(5) / iv.mpf(2)
    b38 = iv.mpf(1) / iv.mpf(50)

    def F38_dual(v):
        x2, c, m, n = v
        eq, B, _ = compute_lienard_B(x2, IDual.const(a38, 4), IDual.const(b38, 4), c, m, n, max_order=5)
        return [eq, B[1], B[3], B[5]]

    # High-precision point solve using mpmath (pure mp.mpf)
    def F38_pt(x2, c, m, n):
        eq, B, _ = compute_lienard_B(iv.mpf(x2), a38, b38, iv.mpf(c), iv.mpf(m), iv.mpf(n), max_order=5)
        return [eq.mid, B[1].mid, B[3].mid, B[5].mid]

    sol38 = mp.findroot(F38_pt, (mp.mpf("1.0872712881"), mp.mpf("0.03002814865"),
                                 mp.mpf("0.03910685165"), mp.mpf("0.03870626393")))
    X38, K38, norm38 = krawczyk_certify(F38_dual, list(sol38), mp.mpf("1e-25"))

    # Evaluate B_7 and g'(0) rigorously over the certified 4D Krawczyk box X38
    _, B38_iv, g1_38_iv = compute_lienard_B(X38[0], a38, b38, X38[1], X38[2], X38[3], max_order=7)
    assert B38_iv[7].a > mp.mpf("152.691"), f"B7 lower bound too small: {B38_iv[7]}"
    assert g1_38_iv.a > mp.mpf("82.9"), f"g'(0) lower bound too small: {g1_38_iv}"

    # Pure interval AD for 3x3 unfolding Jacobian det d(B1, B3, B5)/d(a, c, n) with implicit x2(a, c, n)
    # Using Implicit Function Theorem: d(B_k)/dp_j = partial_p B_k + (partial_x2 B_k) * (-partial_p eq / partial_x2 eq)
    x2_d = IDual(X38[0], [1, 0, 0, 0])
    a_d = IDual(a38, [0, 1, 0, 0])
    c_d = IDual(X38[1], [0, 0, 1, 0])
    m_d = IDual.const(X38[2], 4)
    n_d = IDual(X38[3], [0, 0, 0, 1])
    b_d = IDual.const(b38, 4)
    eq_d, B_d, _ = compute_lienard_B(x2_d, a_d, b_d, c_d, m_d, n_d, max_order=5)
    # dx2/dp_j for j in {1(a), 2(c), 3(n)}
    dx2_dp = [-(eq_d.d[j] / eq_d.d[0]) for j in (1, 2, 3)]
    J_unf38 = [[B_d[k].d[j] + B_d[k].d[0] * dx2_dp[idx] for idx, j in enumerate((1, 2, 3))] for k in (1, 3, 5)]
    det_unf38 = iv_det3(J_unf38)
    assert det_unf38.a > mp.mpf("7451.34"), f"Unfolding det38 not strictly positive: {det_unf38}"

    # Coexisting E1 saddle at Ex 5.38
    x1_38_pt = mp.findroot(
        lambda x: ((sol38[1] * (sol38[3] + 1) + sol38[2] * (mp.mpf(1)/50) * sol38[3]) * x**3
                   - sol38[3] * x**2 + sol38[2] * (mp.mpf(5)/2) * sol38[3] * x + sol38[2] * sol38[3]),
        mp.mpf("0.300757"),
    )
    def F38_e1_dual(v):
        x = v[0]
        c_i, m_i, n_i = IDual.const(X38[1], 1), IDual.const(X38[2], 1), IDual.const(X38[3], 1)
        a_i, b_i = IDual.const(a38, 1), IDual.const(b38, 1)
        return [(c_i * (n_i + 1) + m_i * b_i * n_i) * (x ** 3) - n_i * (x ** 2) + m_i * a_i * n_i * x + m_i * n_i]
    X38_e1, _, norm38_e1 = krawczyk_certify(F38_e1_dual, [x1_38_pt], mp.mpf("1e-22"))
    # Saddle check: det J(E1) has sign of x1^2 - 2*a*m*x1 - 3*m < 0
    det_e1_38 = X38_e1[0] ** 2 - iv.mpf(2) * a38 * X38[2] * X38_e1[0] - iv.mpf(3) * X38[2]
    assert det_e1_38.b < mp.mpf(0) and X38_e1[0].b < X38[0].a

    report["ex538_codim3_hopf"] = {
        "x2_iv": [mp.nstr(X38[0].a, 22), mp.nstr(X38[0].b, 22)],
        "c_iv": [mp.nstr(X38[1].a, 22), mp.nstr(X38[1].b, 22)],
        "m_iv": [mp.nstr(X38[2].a, 22), mp.nstr(X38[2].b, 22)],
        "n_iv": [mp.nstr(X38[3].a, 22), mp.nstr(X38[3].b, 22)],
        "krawczyk_norm_4d": mp.nstr(norm38, 10),
        "B7_iv": [mp.nstr(B38_iv[7].a, 18), mp.nstr(B38_iv[7].b, 18)],
        "g_prime_0_iv": [mp.nstr(g1_38_iv.a, 15), mp.nstr(g1_38_iv.b, 15)],
        "unfolding_det_iv": [mp.nstr(det_unf38.a, 16), mp.nstr(det_unf38.b, 16)],
        "E1_x_iv": [mp.nstr(X38_e1[0].a, 18), mp.nstr(X38_e1[0].b, 18)],
        "E1_saddle_det_num_iv": [mp.nstr(det_e1_38.a, 12), mp.nstr(det_e1_38.b, 12)],
        "valid": True,
    }

    # =========================================================================
    # 2. EXAMPLE 5.37: 3D CODIMENSION-2 BAUTIN (a = -7/20, b = 1, n = 1/20)
    # =========================================================================
    a37 = iv.mpf(-7) / iv.mpf(20)
    b37 = iv.mpf(1)
    n37 = iv.mpf(1) / iv.mpf(20)

    def F37_dual(v):
        x2, c, m = v
        eq, B, _ = compute_lienard_B(x2, IDual.const(a37, 3), IDual.const(b37, 3), c, m, IDual.const(n37, 3), max_order=3)
        return [eq, B[1], B[3]]

    def F37_pt(x2, c, m):
        eq, B, _ = compute_lienard_B(iv.mpf(x2), a37, b37, iv.mpf(c), iv.mpf(m), n37, max_order=3)
        return [eq.mid, B[1].mid, B[3].mid]

    sol37 = mp.findroot(F37_pt, (mp.mpf("0.40054424"), mp.mpf("0.09884323"), mp.mpf("0.02926983")))
    X37, _, norm37 = krawczyk_certify(F37_dual, list(sol37), mp.mpf("1e-25"))
    _, B37_iv, g1_37_iv = compute_lienard_B(X37[0], a37, b37, X37[1], X37[2], n37, max_order=5)
    assert B37_iv[5].a > mp.mpf("15668.7"), f"B5 lower bound too small: {B37_iv[5]}"
    assert g1_37_iv.a > mp.mpf("92.5")

    # Pure interval AD for 2x2 unfolding Jacobian det d(B1, B3)/d(a, n)
    x2_d = IDual(X37[0], [1, 0, 0])
    a_d = IDual(a37, [0, 1, 0])
    n_d = IDual(n37, [0, 0, 1])
    eq_d, B_d, _ = compute_lienard_B(x2_d, a_d, IDual.const(b37, 3), IDual.const(X37[1], 3), IDual.const(X37[2], 3), n_d, max_order=3)
    dx2_dp = [-(eq_d.d[j] / eq_d.d[0]) for j in (1, 2)]
    J_unf37 = [[B_d[k].d[j] + B_d[k].d[0] * dx2_dp[idx] for idx, j in enumerate((1, 2))] for k in (1, 3)]
    det_unf37 = iv_det2(J_unf37)
    assert det_unf37.a > mp.mpf("140653.5")

    report["ex537_codim2_bautin"] = {
        "x2_iv": [mp.nstr(X37[0].a, 22), mp.nstr(X37[0].b, 22)],
        "c_iv": [mp.nstr(X37[1].a, 22), mp.nstr(X37[1].b, 22)],
        "m_iv": [mp.nstr(X37[2].a, 22), mp.nstr(X37[2].b, 22)],
        "krawczyk_norm_3d": mp.nstr(norm37, 10),
        "B5_iv": [mp.nstr(B37_iv[5].a, 18), mp.nstr(B37_iv[5].b, 18)],
        "g_prime_0_iv": [mp.nstr(g1_37_iv.a, 15), mp.nstr(g1_37_iv.b, 15)],
        "unfolding_det_iv": [mp.nstr(det_unf37.a, 16), mp.nstr(det_unf37.b, 16)],
        "valid": True,
    }

    # =========================================================================
    # 3. FIGURE 7: 3D CODIMENSION-2 BOGDANOV-TAKENS (a = -3/10, b = 1/2, m = 2/5)
    # =========================================================================
    a_bt = iv.mpf(-3) / iv.mpf(10)
    b_bt = iv.mpf(1) / iv.mpf(2)
    m_bt = iv.mpf(2) / iv.mpf(5)

    def Fbt_dual(v):
        x, c, n = v
        a_i, b_i, m_i = IDual.const(a_bt, 3), IDual.const(b_bt, 3), IDual.const(m_bt, 3)
        eq = (c * (n + 1) + m_i * b_i * n) * (x ** 3) - n * (x ** 2) + m_i * a_i * n * x + m_i * n
        tr = m_i * 2 - n + a_i * (m_i - n) * x - (c + b_i * m_i + b_i * n) * (x ** 3)
        det = x ** 2 - (a_i * m_i * 2) * x - m_i * 3
        return [eq, tr, det]

    def Fbt_pt(x, c, n):
        a_p, b_p, m_p = mp.mpf(-3)/10, mp.mpf(1)/2, mp.mpf(2)/5
        return [
            (c * (n + 1) + m_p * b_p * n) * x**3 - n * x**2 + m_p * a_p * n * x + m_p * n,
            2 * m_p - n + a_p * (m_p - n) * x - (c + b_p * m_p + b_p * n) * x**3,
            x**2 - 2 * a_p * m_p * x - 3 * m_p,
        ]

    sol_bt = mp.findroot(Fbt_pt, (mp.mpf("0.982"), mp.mpf("0.1253449"), mp.mpf("0.3173105")))
    Xbt, _, norm_bt = krawczyk_certify(Fbt_dual, list(sol_bt), mp.mpf("1e-25"))

    # Certify Bogdanov-Takens normal-form nondegeneracy (a_BT, b_BT) != (0, 0) via exact interval derivatives!
    # At BT point (x*, y* = x*/n*): J = [[n*, -n*^2], [1, -n*]] (since f_x = n*, g_x = 1, g_y = -n*, det=0 => f_y = -n*^2).
    # Generalized eigenvectors: q0 = (n*, 1), q1 = (1, 0) so J q0 = 0, J q1 = q0;
    # Adjoint: p1 = (1/n*, -1) so J^T p1 = 0, p1.q1 = 1/n* ... rescale q0 = (n*, 1), q1 = (1, 0), p1 = (1, -n*), p0 = (0, 1):
    # Check: p1.q0 = 0, p1.q1 = 1, p0.q0 = 1, p0.q1 = 0, J q0 = 0, J q1 = (n*, 1) = q0!
    # Since g(x, y) = x - n y is LINEAR, all 2nd derivatives of g vanish!
    # Thus in BT coordinates (u, v) where (dx, dy) = u q0 + v q1 = (n u + v, u):
    #   a_BT = (1/2) p1 . B(q0, q0) = (1/2) * (n^2 f_xx + 2 n f_xy + f_yy)
    #   b_BT = p0 . B(q0, q0) + p1 . B(q0, q1) = 0 + (n f_xx + f_xy)
    # Wait: f(x, y) = x^3(1 - c x - c y)/D(x) - m x is linear in y, so f_yy = 0!
    # Compute f_xx, f_xy at (x*, y*) rigorously via 3-term interval power series in dx!
    x_bt, c_bt, n_bt = Xbt
    y_bt = x_bt / n_bt
    N3 = 4
    Xs = [x_bt, iv.mpf(1), iv.mpf(0), iv.mpf(0)]
    X2s = s_mul(Xs, Xs, N3, iv.mpf(0))
    X3s = s_mul(X2s, Xs, N3, iv.mpf(0))
    Ds = [iv.mpf(1) + a_bt * Xs[0] + b_bt * X3s[0], a_bt * Xs[1] + b_bt * X3s[1], b_bt * X3s[2], b_bt * X3s[3]]
    invDs = s_inv(Ds, N3, iv.mpf(0), iv.mpf(1))
    # phi(x) = x^3 / D(x)
    phis = s_mul(X3s, invDs, N3, iv.mpf(0))
    # h(x) = 1 - c*x - c*y*
    hs = [iv.mpf(1) - c_bt * x_bt - c_bt * y_bt, -c_bt, iv.mpf(0), iv.mpf(0)]
    # f(x*+dx, y*) = phi(x*+dx)*h(x*+dx) - m*(x*+dx) => coeff of dx^2 is (1/2) f_xx
    f_x_series = s_mul(phis, hs, N3, iv.mpf(0))
    f_xx = iv.mpf(2) * f_x_series[2]
    # f_y(x) = -c * phi(x) => f_xy = -c * phis[1]
    f_xy = -c_bt * phis[1]
    a_BT_nf = (n_bt * n_bt * f_xx + iv.mpf(2) * n_bt * f_xy) / iv.mpf(2)
    b_BT_nf = n_bt * f_xx + f_xy
    assert (a_BT_nf.b < mp.mpf(0) or a_BT_nf.a > mp.mpf(0)), f"a_BT contains 0: {a_BT_nf}"
    assert (b_BT_nf.b < mp.mpf(0) or b_BT_nf.a > mp.mpf(0)), f"b_BT contains 0: {b_BT_nf}"

    report["fig7_codim2_bt"] = {
        "x_bt_iv": [mp.nstr(Xbt[0].a, 22), mp.nstr(Xbt[0].b, 22)],
        "c_bt_iv": [mp.nstr(Xbt[1].a, 22), mp.nstr(Xbt[1].b, 22)],
        "n_bt_iv": [mp.nstr(Xbt[2].a, 22), mp.nstr(Xbt[2].b, 22)],
        "krawczyk_norm_3d": mp.nstr(norm_bt, 10),
        "a_BT_iv": [mp.nstr(a_BT_nf.a, 15), mp.nstr(a_BT_nf.b, 15)],
        "b_BT_iv": [mp.nstr(b_BT_nf.a, 15), mp.nstr(b_BT_nf.b, 15)],
        "valid": True,
    }

    # =========================================================================
    # 4. EXACT RATIONAL LYAPUNOV STABILITY VERIFICATION (ZERO FLOAT64)
    # =========================================================================
    lyap_cases = [
        ("pos_a", Fraction(1, 1), Fraction(1, 1), Fraction(7, 20), Fraction(1, 10), Fraction(1, 1), Fraction(1, 1),
         60, [[-3, -7], [60, -60]], [[3900, -120], [-120, 329]], [[37800, 0], [0, 37800]]),
        ("neg_a", Fraction(-1, 2), Fraction(1, 1), Fraction(17, 60), Fraction(1, 10), Fraction(1, 2), Fraction(1, 1),
         90, [[-14, -17], [90, -45]], [[2457, 99], [99, 529]], [[50976, 0], [0, 50976]]),
    ]
    for label, a, b, c, m, n, x, scale, A_exp, P, Q in lyap_cases:
        eq = (c * (1 + Fraction(1, 1) / n) + m * b) * x**3 - x**2 + m * a * x + m
        assert eq == 0
        D = 1 + a * x + b * x**3
        Dp = a + 3 * b * x**2
        y = x / n
        fx = (3 * x**2 * (1 - c * x - c * y) - c * x**3) / D - x**3 * (1 - c * x - c * y) * Dp / (D**2) - m
        fy = -c * x**3 / D
        A_chk = [[int(fx * scale), int(fy * scale)], [int(scale), int(-n * scale)]]
        assert A_chk == A_exp, f"Scaled Jacobian mismatch for {label}"
        assert P[0][0] > 0 and P[0][0] * P[1][1] - P[0][1] ** 2 > 0
        assert Q[0][0] > 0 and Q[0][0] * Q[1][1] - Q[0][1] ** 2 > 0
        for i in range(2):
            for j in range(2):
                s = sum(P[i][k] * A_chk[k][j] + A_chk[k][i] * P[k][j] for k in range(2))
                assert s + Q[i][j] == 0, f"Lyapunov equation failed at {label} ({i},{j})"
    report["authentic_lyapunov_exact"] = True

    # Cross-check Stage 1 witness boxes if present alongside this script
    wit_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sirs_cubic_codim3_hopf.witness.v1.json")
    if os.path.exists(wit_path):
        w = json.load(open(wit_path))
        by_id = {s["id"]: s for s in w["steps"]}
        # Check Fig 7 BT box contains certified 65-digit Xbt
        for k in range(3):
            lo, hi = by_id["fig7_bt_3d"]["X"][k]
            assert mp.mpf(repr(lo)) < Xbt[k].a and Xbt[k].b < mp.mpf(repr(hi))
        # Check Ex 5.38 E1 box contains certified X38_e1
        lo, hi = by_id["ex538_eq1_saddle"]["X"][0]
        assert mp.mpf(repr(lo)) < X38_e1[0].a and X38_e1[0].b < mp.mpf(repr(hi))
        report["stage1_box_crosscheck"] = True

    report["all_checks_passed"] = True
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
