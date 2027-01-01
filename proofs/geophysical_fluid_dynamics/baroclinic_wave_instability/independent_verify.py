#!/usr/bin/env python3
"""
Stage 2 Independent 65-dps mpmath.iv + Exact Fraction Oracle:
8D Pedlosky-Samelson Baroclinic Wave Model (arXiv:2612.12065v1).
Author: Shlok Bendkule (ORCID: 0009-0004-8376-4387)
"""
from fractions import Fraction
import mpmath as mp

mp.mp.dps = 65

print("=== STAGE 2: INDEPENDENT 65-DPS MPMATH.IV + EXACT FRACTION ORACLE ===")

# 1. Exact rational parameters for m=1, K^2 = 2*pi^2, J=6
q = [(2 * j - 1) ** 2 for j in range(1, 7)]
b = [Fraction(qj, qj + 2) for qj in q]
c = [2 - bj for bj in b]
atilde = [Fraction(32 * qj, (qj - 4) ** 2 * (qj + 2)) for qj in q]

# 2. Exact phase-space divergence
div_factor = Fraction(3, 2) + sum(b)
assert div_factor == Fraction(223289477, 34363494)
div_01315 = -Fraction(1315, 10000) * div_factor
assert div_01315 == Fraction(-58725132451, 68726988000)
div_iv = mp.iv.mpf(div_01315.numerator) / mp.iv.mpf(div_01315.denominator)
assert div_iv.a > mp.mpf("-0.854470") and div_iv.b < mp.mpf("-0.854469")
print(f"[PASS] Exact 8D divergence at gamma=0.1315: {div_01315} = {float(div_01315):.12f} (confirms paper -0.854470)")

# 3. Exact J=6 finite-truncation amplitude shift A_*^(6) > 1
S6 = sum(atilde[j] * (1 + c[j] / b[j]) for j in range(6))
assert S6 == Fraction(20013170048, 2029052025)
A6_iv = mp.iv.pi * mp.iv.sqrt(mp.iv.mpf(S6.denominator) / mp.iv.mpf(S6.numerator))
assert A6_iv.a > mp.mpf("1.000319007") and A6_iv.b < mp.mpf("1.000319008")
print(f"[PASS] Exact J=6 equilibrium amplitude A_*^(6) in [{mp.nstr(A6_iv.a, 13)}, {mp.nstr(A6_iv.b, 13)}] > 1 (truncation shift +3.19e-4 vs J=inf limit A=1)")

# 4. Universal All-J>=2, All-gamma>0 Linear Stability Criterion
stab_j2 = atilde[0] * (2 * b[0] - 1) + atilde[1] * (2 * b[1] - 1)
assert stab_j2 == Fraction(66496, 245025) and stab_j2 > 0
for j in range(2, 6):
    assert 2 * b[j] - 1 > 0
stab_j6 = sum(atilde[j] * (2 * b[j] - 1) for j in range(6))
s1_j6 = -stab_j6 / (4 * sum(atilde))
assert s1_j6 == Fraction(-3006767189748832813, 79839170274057736356) and s1_j6 < 0
print(f"[PASS] Universal all-J>=2 criterion: sum_{{j=1}}^2 a_tilde_j(2b_j-1) = {stab_j2} > 0; J=6 s1 = {float(s1_j6):.10f} < 0")

# 5. Exact J=1 Hopf Bifurcation Routh-Hurwitz check (gamma_H^2 = 2/33)
# P3(lam) = lam^3 + (11/6)g lam^2 + (g^2/2 + 1/3) lam + (2/3)g
# c2*c1 - c0 = g * (33*g^2 - 2) / 36
for g_test, expected_sign in [(Fraction(1, 5), -1), (Fraction(1, 2), +1)]:
    rh = g_test * (33 * g_test * g_test - 2) / 36
    assert (rh > 0) == (expected_sign > 0)
print(f"[PASS] Exact J=1 Hopf threshold gamma_H = sqrt(2/33) = {float(mp.sqrt(mp.mpf(2)/33)):.12f}")

# 6. Independent 65-dps 8D Krawczyk + Uniform 8x8 Interval Lyapunov Stability Certification
a_iv = [mp.iv.mpf(x.numerator) / mp.iv.mpf(x.denominator) for x in atilde]
b_iv = [mp.iv.mpf(x.numerator) / mp.iv.mpf(x.denominator) for x in b]
c_iv = [mp.iv.mpf(x.numerator) / mp.iv.mpf(x.denominator) for x in c]

def verify_8d_regime(name: str, g_num: int, g_den: int, sign: int = 1, rad_val: str = "1e-6"):
    g_iv = mp.iv.mpf(g_num) / mp.iv.mpf(g_den)
    gf = mp.mpf(g_num) / mp.mpf(g_den)
    rad = mp.mpf(rad_val)
    a_star = sign * mp.sqrt(mp.mpf(S6.denominator) / mp.mpf(S6.numerator))
    xc = [a_star, gf * a_star] + [(mp.mpf(c[j].numerator)/c[j].denominator)/(mp.mpf(b[j].numerator)/b[j].denominator) * a_star**2 for j in range(6)]
    xc_iv = [mp.iv.mpf(v) for v in xc]
    X_box = [mp.iv.mpf([v - rad, v + rad]) for v in xc]

    def F_eval(X):
        A, B = X[0], X[1]
        V = X[2:]
        out = [mp.iv.mpf(0)] * 8
        out[0] = -g_iv * A + B
        sat = sum(a_iv[j] * (A * A + V[j]) for j in range(6))
        out[1] = -(g_iv / 2) * B + A * (1 + (g_iv * g_iv) / 2 - sat)
        for j in range(6):
            out[2 + j] = -g_iv * (b_iv[j] * V[j] - c_iv[j] * A * A)
        return out

    def J_eval(X):
        A = X[0]
        V = X[2:]
        J = [[mp.iv.mpf(0) for _ in range(8)] for _ in range(8)]
        J[0][0] = -g_iv
        J[0][1] = mp.iv.mpf(1)
        sat_d = sum(a_iv[j] * (3 * A * A + V[j]) for j in range(6))
        J[1][0] = 1 + (g_iv * g_iv) / 2 - sat_d
        J[1][1] = -(g_iv / 2)
        for j in range(6):
            J[1][2 + j] = -a_iv[j] * A
            J[2 + j][0] = 2 * g_iv * c_iv[j] * A
            J[2 + j][2 + j] = -g_iv * b_iv[j]
        return J

    Jm_iv = J_eval(xc_iv)
    Jm = mp.matrix([[Jm_iv[i][k].mid for k in range(8)] for i in range(8)])
    Rm = Jm ** (-1)
    R_iv = [[mp.iv.mpf(Rm[i, k]) for k in range(8)] for i in range(8)]

    fc = F_eval(xc_iv)
    Jb = J_eval(X_box)
    M = [[(mp.iv.mpf(1) if i == k else mp.iv.mpf(0)) - sum(R_iv[i][m] * Jb[m][k] for m in range(8)) for k in range(8)] for i in range(8)]
    norm_M = max(sum(float(abs(M[i][k]).b) for k in range(8)) for i in range(8))
    assert norm_M < 1.0, f"Krawczyk contraction failed for {name}: {norm_M}"

    dx = [X_box[i] - xc_iv[i] for i in range(8)]
    for i in range(8):
        Ki = xc_iv[i] - sum(R_iv[i][k] * fc[k] for k in range(8)) + sum(M[i][k] * dx[k] for k in range(8))
        assert Ki.a > X_box[i].a and Ki.b < X_box[i].b, f"Krawczyk containment failed for {name} coord {i}"

    # Uniform 8x8 interval Lyapunov stability certificate across the ENTIRE 8D Krawczyk box!
    # Solve P*Jm + Jm^T*P = -I_8 via 36x36 linear system for symmetric P
    idx = {}
    cnt = 0
    for i in range(8):
        for j in range(i, 8):
            idx[(i, j)] = cnt
            idx[(j, i)] = cnt
            cnt += 1
    A_lyap = mp.zeros(36, 36)
    rhs_lyap = mp.zeros(36, 1)
    row = 0
    for i in range(8):
        for j in range(i, 8):
            if i == j:
                rhs_lyap[row] = -1
            for k in range(8):
                A_lyap[row, idx[(i, k)]] += Jm[k, j]
                A_lyap[row, idx[(k, j)]] += Jm[k, i]
            row += 1
    p_vec = mp.lu_solve(A_lyap, rhs_lyap)
    P_iv = [[mp.iv.mpf(p_vec[idx[(i, j)]]) for j in range(8)] for i in range(8)]

    # Verify P_iv > 0 and Q_box = -(P_iv * Jb + Jb^T * P_iv) > 0 uniformly via interval Cholesky!
    def check_iv_cholesky(Mat, label):
        n = len(Mat)
        L = [[mp.iv.mpf(0) for _ in range(n)] for _ in range(n)]
        min_diag = mp.mpf("inf")
        for i in range(n):
            for j in range(i + 1):
                s = sum(L[i][k] * L[j][k] for k in range(j))
                if i == j:
                    val = Mat[i][i] - s
                    assert val.a > 0, f"Interval Cholesky failed for {label} diag {i}: {val}"
                    L[i][i] = mp.iv.sqrt(val)
                    if val.a < min_diag:
                        min_diag = val.a
                else:
                    L[i][j] = (Mat[i][j] - s) / L[j][j]
        return float(min_diag)

    p_min = check_iv_cholesky(P_iv, f"{name}_P8")
    Q_box = [[-(sum(P_iv[i][k] * Jb[k][j] + Jb[k][i] * P_iv[k][j] for k in range(8))) for j in range(8)] for i in range(8)]
    q_min = check_iv_cholesky(Q_box, f"{name}_Q8")
    print(f"[PASS] {name} (8D): ||M||={norm_M:.2e}, uniform 8x8 interval Cholesky P8_min={p_min:.3e} > 0, Q8_min={q_min:.4f} > 0")

verify_8d_regime("krawczyk_8d_gamma01315_pos", 1315, 10000, sign=1)
verify_8d_regime("krawczyk_8d_gamma01315_neg", 1315, 10000, sign=-1)
verify_8d_regime("krawczyk_8d_gamma01280_pos", 1280, 10000, sign=1)

# 7. Exact Integer Verification of Authentic 3x3 (J=1) and 4x4 (J=2) Lyapunov Pairs
lyap_specs = [
    ("lyap_j1_3x3 (J=1, gamma=1/2)",
     [[-12, 24, 0], [-5, -6, -4], [40, 0, -4]],
     [[37975, 21020, 13540], [21020, 87280, -2416], [13540, -2416, 7216]],
     [[38400, 0, 0], [0, 38400, 0], [0, 0, 38400]]),
    ("lyap_j2_4x4 (J=2, gamma=1)",
     [[-2244, 2244, 0, 0], [86, -1122, -275, -243], [7480, 0, -748, 0], [5304, 0, 0, -1836]],
     [[105, 75, 25, 5], [75, 159, 7, -9], [25, 7, 13, 0], [5, -9, 0, 7]],
     [[31300, -1468, -2417, 2271], [-1468, 20196, 715, 795], [-2417, 715, 23298, -774], [2271, 795, -774, 21330]]),
]

def exact_det(M):
    n = len(M)
    if n == 1:
        return M[0][0]
    if n == 2:
        return M[0][0]*M[1][1] - M[0][1]*M[1][0]
    total = 0
    for col in range(n):
        sub = [row[:col] + row[col+1:] for row in M[1:]]
        total += ((-1)**col) * M[0][col] * exact_det(sub)
    return total

for label, Jm, Pm, Qm in lyap_specs:
    n = len(Jm)
    for i in range(n):
        for j in range(n):
            val = sum(Pm[i][k]*Jm[k][j] + Jm[k][i]*Pm[k][j] for k in range(n)) + Qm[i][j]
            assert val == 0, f"Lyapunov residual failed for {label} ({i},{j}): {val}"
    for k in range(1, n + 1):
        assert exact_det([row[:k] for row in Pm[:k]]) > 0
        assert exact_det([row[:k] for row in Qm[:k]]) > 0
    print(f"[PASS] {label}: exact integer P*J + J^T*P + Q = 0, P > 0, Q > 0")

print("ALL STAGE-2 65-DPS MPMATH.IV AND EXACT FRACTION CHECKS PASSED.")
