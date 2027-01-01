#!/usr/bin/env python3
"""
Independent Stage-2 Verification Oracle (65-dps mpmath.iv + exact Fraction)
for Nonreciprocal Swift-Hohenberg (NRSH) O(2)-Symmetric One-Mode System:
  Y. Tateyama, D. Greve, H. Ito, S. Komura, H. Kitahata, U. Thiele,
  Chaos 36, 073149 (2026), DOI 10.1063/5.0326119, arXiv:2602.04325v1.

Zero float64 arithmetic in interval verification; zero finite differences
(uses exact forward-mode interval AD via IDual).
Author: Shlok Bendkule (ORCID: 0009-0004-8376-4387)
"""
from fractions import Fraction
import json
from pathlib import Path
import mpmath as mp

mp.mp.dps = 65
iv = mp.iv
iv.dps = 65


class IDual:
    """Exact forward-mode interval automatic differentiation over mpmath.iv."""
    def __init__(self, val, der):
        self.v = val if isinstance(val, iv.mpf) else iv.mpf(val)
        self.d = [x if isinstance(x, iv.mpf) else iv.mpf(x) for x in der]

    @staticmethod
    def const(c, n):
        return IDual(iv.mpf(c), [iv.mpf(0)] * n)

    @staticmethod
    def var(val, i, n):
        d = [iv.mpf(0)] * n
        d[i] = iv.mpf(1)
        return IDual(val, d)

    def __add__(self, o):
        if not isinstance(o, IDual):
            o = IDual.const(o, len(self.d))
        return IDual(self.v + o.v, [a + b for a, b in zip(self.d, o.d)])

    def __radd__(self, o):
        return self.__add__(o)

    def __sub__(self, o):
        if not isinstance(o, IDual):
            o = IDual.const(o, len(self.d))
        return IDual(self.v - o.v, [a - b for a, b in zip(self.d, o.d)])

    def __rsub__(self, o):
        return IDual.const(o, len(self.d)) - self

    def __neg__(self):
        return IDual(-self.v, [-a for a in self.d])

    def __mul__(self, o):
        if not isinstance(o, IDual):
            o = IDual.const(o, len(self.d))
        return IDual(self.v * o.v, [self.v * b + a * o.v for a, b in zip(self.d, o.d)])

    def __rmul__(self, o):
        return self.__mul__(o)


def idual_sin(x: IDual) -> IDual:
    s = iv.sin(x.v)
    c = iv.cos(x.v)
    return IDual(s, [c * a for a in x.d])


def idual_cos(x: IDual) -> IDual:
    c = iv.cos(x.v)
    s = iv.sin(x.v)
    return IDual(c, [-s * a for a in x.d])


def mp_to_iv_exact(f_float: float) -> iv.mpf:
    fr = Fraction(f_float)
    return iv.mpf(fr.numerator) / iv.mpf(fr.denominator)


def verify_krawczyk_iv(name, F_fn, X_floats, m_floats, Y_floats):
    n = len(m_floats)
    X = [iv.mpf([mp_to_iv_exact(lo).a, mp_to_iv_exact(hi).b]) for lo, hi in X_floats]
    m = [mp_to_iv_exact(x) for x in m_floats]
    Y = [[mp_to_iv_exact(v) for v in row] for row in Y_floats]

    m_vars = [IDual.var(m[i], i, n) for i in range(n)]
    Fm = [fi.v for fi in F_fn(m_vars)]

    X_vars = [IDual.var(X[i], i, n) for i in range(n)]
    FX = F_fn(X_vars)
    JX = [[FX[i].d[j] for j in range(n)] for i in range(n)]

    M = [[iv.mpf(1 if i == j else 0) - sum(Y[i][k] * JX[k][j] for k in range(n))
          for j in range(n)] for i in range(n)]

    row_norms = [sum(max(abs(M[i][j].a), abs(M[i][j].b)) for j in range(n)) for i in range(n)]
    rho_K = max(row_norms)
    assert rho_K < mp.mpf('1'), f"{name}: Krawczyk norm {rho_K} >= 1"

    K = []
    for i in range(n):
        shift = sum(Y[i][j] * Fm[j] for j in range(n))
        corr = sum(M[i][j] * (X[j] - m[j]) for j in range(n))
        Ki = m[i] - shift + corr
        assert Ki.a > X[i].a and Ki.b < X[i].b, f"{name}[{i}]: K(X) not strictly inside X"
        K.append(Ki)

    print(f"  [PASS] {name} ({n}D): rho_K = {mp.nstr(mp.mpf(rho_K.b), 6)}, K(X) strictly inside X")
    return X, K, rho_K


def det_2x2(M):
    return M[0][0] * M[1][1] - M[0][1] * M[1][0]


def det_3x3(M):
    return (
        M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
        - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
        + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0])
    )


def check_sylvester_int(name, M):
    n = len(M)
    for i in range(n):
        for j in range(n):
            assert M[i][j] == M[j][i], f"{name}: not symmetric"
    assert M[0][0] > 0, f"{name}: minor 1 <= 0"
    if n >= 2:
        assert det_2x2(M) > 0, f"{name}: minor 2 <= 0"
    if n >= 3:
        assert det_3x3(M) > 0, f"{name}: minor 3 <= 0"
    print(f"  [PASS] {name} ({n}x{n} exact int): Sylvester minors strictly > 0")


def check_sylvester_iv(name, M):
    n = len(M)
    m1 = M[0][0]
    assert m1.a > 0, f"{name}: minor 1 interval {m1} not > 0"
    if n >= 2:
        m2 = det_2x2(M)
        assert m2.a > 0, f"{name}: minor 2 interval {m2} not > 0"
    if n >= 3:
        m3 = det_3x3(M)
        assert m3.a > 0, f"{name}: minor 3 interval {m3} not > 0"
    print(f"  [PASS] {name} ({n}x{n} uniform 65-dps iv): min minor1={mp.nstr(mp.mpf(m1.a), 8)}, min minor{n}={mp.nstr(mp.mpf((m3 if n==3 else m2).a), 8)} > 0")


def matmul_exact(A, B):
    n = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


def mat_T(A):
    n = len(A)
    return [[A[j][i] for j in range(n)] for i in range(n)]


def main():
    here = Path(__file__).resolve().parent
    w = json.loads((here / "nrsh_o2_tricritical_bistability.witness.v1.json").read_text())
    steps = {s["id"]: s for s in w["steps"]}

    print("=== Stage 2 Independent 65-dps mpmath.iv + Exact Fraction Oracle ===")

    def F_tt(v):
        e, a = v[0], v[1]
        c1 = IDual.const(iv.mpf(1), 2)
        half = IDual.const(iv.mpf(1) / iv.mpf(2), 2)
        c125 = IDual.const(iv.mpf(5) / iv.mpf(4), 2)
        return [
            (c1 + a) * (c1 + a) * (e + half) + (e - half) * (e - half) * (e - half),
            c125 - e * e - a * a,
        ]

    def F_ap_ss(v):
        r1, r2 = v[0], v[1]
        c_m07 = IDual.const(iv.mpf(-7) / iv.mpf(10), 2)
        c_03 = IDual.const(iv.mpf(3) / iv.mpf(10), 2)
        c_3 = IDual.const(iv.mpf(3), 2)
        c_211 = IDual.const(iv.mpf(211) / iv.mpf(100), 2)
        c_011 = IDual.const(iv.mpf(11) / iv.mpf(100), 2)
        return [
            (c_m07 - c_3 * r1 * r1) * r1 + c_211 * r2,
            (c_03 - c_3 * r2 * r2) * r2 - c_011 * r1,
        ]

    def F_tw_hopf(v):
        a = v[0]
        a2 = a * a
        c4 = IDual.const(iv.mpf(4), 1)
        c3 = IDual.const(iv.mpf(3), 1)
        c5 = IDual.const(iv.mpf(5), 1)
        return [c4 * a2 * a2 - c3 * a2 - c4 * a - c5]

    def F_tw_3d(v):
        r1, r2, eta = v[0], v[1], v[2]
        c = idual_cos(eta)
        s = idual_sin(eta)
        c1 = IDual.const(iv.mpf(1), 3)
        c3 = IDual.const(iv.mpf(3), 3)
        return [
            -(c3 * r1 * r1 * r1) - c3 * r2 * c,
            (c1 - c3 * r2 * r2) * r2 + r1 * c,
            (c3 * r2 * r2 - r1 * r1) * s,
        ]

    X_tt, _, _ = verify_krawczyk_iv("krawczyk_tt_point_2d", F_tt, steps["krawczyk_tt_point_2d"]["X"], steps["krawczyk_tt_point_2d"]["m"], steps["krawczyk_tt_point_2d"]["Y"])
    X_st, _, _ = verify_krawczyk_iv("krawczyk_bistable_ss_stable_2d", F_ap_ss, steps["krawczyk_bistable_ss_stable_2d"]["X"], steps["krawczyk_bistable_ss_stable_2d"]["m"], steps["krawczyk_bistable_ss_stable_2d"]["Y"])
    X_sd, _, _ = verify_krawczyk_iv("krawczyk_bistable_ss_saddle_2d", F_ap_ss, steps["krawczyk_bistable_ss_saddle_2d"]["X"], steps["krawczyk_bistable_ss_saddle_2d"]["m"], steps["krawczyk_bistable_ss_saddle_2d"]["Y"])
    X_hp, _, _ = verify_krawczyk_iv("krawczyk_tw_hopf_threshold_1d", F_tw_hopf, steps["krawczyk_tw_hopf_threshold_1d"]["X"], steps["krawczyk_tw_hopf_threshold_1d"]["m"], steps["krawczyk_tw_hopf_threshold_1d"]["Y"])
    X_tw, _, _ = verify_krawczyk_iv("krawczyk_tw_stable_3d", F_tw_3d, steps["krawczyk_tw_stable_3d"]["X"], steps["krawczyk_tw_stable_3d"]["m"], steps["krawczyk_tw_stable_3d"]["Y"])

    eps_tt_exact = -iv.sqrt(iv.mpf(2)) / iv.mpf(4)
    alpha_tt_exact = iv.mpf(3) * iv.sqrt(iv.mpf(2)) / iv.mpf(4)
    assert eps_tt_exact in X_tt[0] and alpha_tt_exact in X_tt[1], "Exact TT closed-form not in Krawczyk box!"
    print("  [PASS] Closed-form (-sqrt(2)/4, 3*sqrt(2)/4) strictly enclosed in krawczyk_tt_point_2d")

    assert X_sd[0].b < X_st[0].a and X_sd[1].b < X_st[1].a, "Stable and Saddle AP-SS boxes overlap!"
    print("  [PASS] Stable AP-SS and Saddle AP-SS Krawczyk boxes strictly disjoint")

    r1_sd, r2_sd = X_sd[0], X_sd[1]
    j11 = iv.mpf(-7) / iv.mpf(10) - iv.mpf(9) * r1_sd * r1_sd
    j12 = iv.mpf(211) / iv.mpf(100)
    j21 = iv.mpf(-11) / iv.mpf(100)
    j22 = iv.mpf(3) / iv.mpf(10) - iv.mpf(9) * r2_sd * r2_sd
    det_sd = j11 * j22 - j12 * j21
    assert det_sd.b < 0, f"Saddle det not strictly < 0: {det_sd}"
    print(f"  [PASS] Saddle AP-SS uniform hyperbolicity: det(J_2x2) in [{mp.nstr(mp.mpf(det_sd.a), 8)}, {mp.nstr(mp.mpf(det_sd.b), 8)}] < 0")

    P_N = [[int(x) for x in row] for row in steps["lyapunov_P_null_2x2"]["M"]]
    Q_N = [[int(x) for x in row] for row in steps["lyapunov_Q_null_2x2"]["M"]]
    J_N_100 = [[-70, -211], [11, 30]]
    lhs_N = [[matmul_exact(P_N, J_N_100)[i][j] + matmul_exact(mat_T(J_N_100), P_N)[i][j] + Q_N[i][j] for j in range(2)] for i in range(2)]
    assert lhs_N == [[0, 0], [0, 0]], f"Null Lyapunov coupling failed: {lhs_N}"
    check_sylvester_int("lyapunov_P_null_2x2", P_N)
    check_sylvester_int("lyapunov_Q_null_2x2", Q_N)
    print("  [PASS] Pair 1 (Null State N): EXACT integer P_N*(100*J_N) + (100*J_N)^T*P_N + Q_N = 0")

    P_SS = [[int(x) for x in row] for row in steps["lyapunov_P_ss_3x3"]["M"]]
    Q_SS_mid = [[int(x) for x in row] for row in steps["lyapunov_Q_ss_3x3"]["M"]]
    check_sylvester_int("lyapunov_P_ss_3x3", P_SS)
    check_sylvester_int("lyapunov_Q_ss_3x3", Q_SS_mid)
    r1_m = mp_to_iv_exact(steps["krawczyk_bistable_ss_stable_2d"]["m"][0])
    r2_m = mp_to_iv_exact(steps["krawczyk_bistable_ss_stable_2d"]["m"][1])
    J_SS_mid_iv = [
        [iv.mpf(-7) / iv.mpf(10) - iv.mpf(9) * r1_m * r1_m, iv.mpf(211) / iv.mpf(100), iv.mpf(0)],
        [iv.mpf(-11) / iv.mpf(100), iv.mpf(3) / iv.mpf(10) - iv.mpf(9) * r2_m * r2_m, iv.mpf(0)],
        [iv.mpf(0), iv.mpf(0), -(iv.mpf(211) / iv.mpf(100) * (r2_m / r1_m) - iv.mpf(11) / iv.mpf(100) * (r1_m / r2_m))],
    ]
    J_SS_1e6 = [[int(mp.nint(((mp.mpf(J_SS_mid_iv[i][j].a) + mp.mpf(J_SS_mid_iv[i][j].b)) / 2) * mp.mpf(10**6))) for j in range(3)] for i in range(3)]
    lhs_SS = [[matmul_exact(P_SS, J_SS_1e6)[i][j] + matmul_exact(mat_T(J_SS_1e6), P_SS)[i][j] + Q_SS_mid[i][j] for j in range(3)] for i in range(3)]
    assert lhs_SS == [[0]*3 for _ in range(3)], f"SS midpoint Lyapunov coupling failed: {lhs_SS}"
    r1_b, r2_b = X_st[0], X_st[1]
    J_SS_box = [
        [iv.mpf(-7) / iv.mpf(10) - iv.mpf(9) * r1_b * r1_b, iv.mpf(211) / iv.mpf(100), iv.mpf(0)],
        [iv.mpf(-11) / iv.mpf(100), iv.mpf(3) / iv.mpf(10) - iv.mpf(9) * r2_b * r2_b, iv.mpf(0)],
        [iv.mpf(0), iv.mpf(0), -(iv.mpf(211) / iv.mpf(100) * (r2_b / r1_b) - iv.mpf(11) / iv.mpf(100) * (r1_b / r2_b))],
    ]
    P_SS_iv = [[iv.mpf(x) for x in row] for row in P_SS]
    Q_SS_box = [[-(sum(P_SS_iv[i][k] * J_SS_box[k][j] for k in range(3)) + sum(J_SS_box[k][i] * P_SS_iv[k][j] for k in range(3))) for j in range(3)] for i in range(3)]
    check_sylvester_iv("Pair 2 Uniform Box-Lyapunov Q_SS(X_st)", Q_SS_box)

    P_TW = [[int(x) for x in row] for row in steps["lyapunov_P_tw_3x3"]["M"]]
    Q_TW_mid = [[int(x) for x in row] for row in steps["lyapunov_Q_tw_3x3"]["M"]]
    check_sylvester_int("lyapunov_P_tw_3x3", P_TW)
    check_sylvester_int("lyapunov_Q_tw_3x3", Q_TW_mid)

    def J_tw_polar(r1, r2, eta):
        c, s = iv.cos(eta), iv.sin(eta)
        return [
            [-iv.mpf(9) * r1 * r1, -iv.mpf(3) * c, iv.mpf(3) * r2 * s],
            [c, iv.mpf(1) - iv.mpf(9) * r2 * r2, -r1 * s],
            [(-iv.mpf(3) * r2 / (r1 * r1) - iv.mpf(1) / r2) * s,
             (iv.mpf(3) / r1 + r1 / (r2 * r2)) * s,
             (iv.mpf(3) * (r2 / r1) - (r1 / r2)) * c],
        ]

    r1_tm = mp_to_iv_exact(steps["krawczyk_tw_stable_3d"]["m"][0])
    r2_tm = mp_to_iv_exact(steps["krawczyk_tw_stable_3d"]["m"][1])
    eta_tm = mp_to_iv_exact(steps["krawczyk_tw_stable_3d"]["m"][2])
    J_TW_mid_iv = J_tw_polar(r1_tm, r2_tm, eta_tm)
    J_TW_1e6 = [[int(mp.nint(((mp.mpf(J_TW_mid_iv[i][j].a) + mp.mpf(J_TW_mid_iv[i][j].b)) / 2) * mp.mpf(10**6))) for j in range(3)] for i in range(3)]
    lhs_TW = [[matmul_exact(P_TW, J_TW_1e6)[i][j] + matmul_exact(mat_T(J_TW_1e6), P_TW)[i][j] + Q_TW_mid[i][j] for j in range(3)] for i in range(3)]
    assert lhs_TW == [[0]*3 for _ in range(3)], f"TW midpoint Lyapunov coupling failed: {lhs_TW}"

    J_TW_box = J_tw_polar(X_tw[0], X_tw[1], X_tw[2])
    P_TW_iv = [[iv.mpf(x) for x in row] for row in P_TW]
    Q_TW_box = [[-(sum(P_TW_iv[i][k] * J_TW_box[k][j] for k in range(3)) + sum(J_TW_box[k][i] * P_TW_iv[k][j] for k in range(3))) for j in range(3)] for i in range(3)]
    check_sylvester_iv("Pair 3 Uniform Box-Lyapunov Q_TW(X_tw)", Q_TW_box)

    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
