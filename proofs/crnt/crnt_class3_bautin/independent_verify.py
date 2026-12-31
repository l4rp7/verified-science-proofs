#!/usr/bin/env python3
"""
Stage 2 Independent Triple-Oracle Verifier (ZERO float64, ZERO finite-difference leaks)
Class 3 Minimal Zero-One Mass-Action CRN — Codimension-2 Bautin Bifurcation
(Wang & Xia, arXiv:2612.45461v1, Dec 2026)

Verifies in 60-digit mpmath.iv interval arithmetic + exact integer arithmetic:
  1. Cryptographic hashes (source_sha256, witness_sha256).
  2. All 4 exact integer stoichiometric conservation rows (ker N = span{(1,1,1,1,1)^T}).
  3. All 6 Krawczyk root enclosures (3x 4D steady states + 3x 1D H3 roots) in 60-digit mpmath.iv.
  4. All 3 ExactIntegerSylvesterPSD Lyapunov certificates (P > 0 AND uniform Q = -(C^T P + P C) > 0).
  5. Rigorous 60-digit mpmath.iv Bautin (Generalized Hopf) Certification:
     - IVT root bracketing l1(h1^-) < 0 < l1(h1^+) on width 2e-25 box I_h1 = [h1^-, h1^+].
     - Strict positivity of dl1/dh1 > 0 across entire I_h1 (uniqueness in I_h1) via interval dual AD.
     - Rigorous enclosure of second Lyapunov coefficient l2(I_h1) < 0 (supercritical order-2 Bautin
       => local coexistence of 2 positive limit cycles: stable outer + unstable inner).
     - Rigorous 60-digit interval forward-mode dual-number AD enclosure of the 2x2 transversality
       Jacobian det d(Re nu_+, l1)/d(k3, k4) strictly bounded away from 0 over I_h1.
     - Rigorous enclosure of non-center eigenvalues lambda_3, lambda_4 < 0 over I_h1.
"""
import hashlib
import itertools
import json
from pathlib import Path
import mpmath as mp

mp.mp.dps = 60
mp.iv.dps = 60

IV = mp.iv.mpf
ZERO_IV = IV(0)
ONE_IV = IV(1)

# --- Complex Interval Arithmetic: (re_iv, im_iv) ---
def c_iv(re, im=0):
    return (IV(re), IV(im))

def c_add(a, b):
    return (a[0] + b[0], a[1] + b[1])

def c_sub(a, b):
    return (a[0] - b[0], a[1] - b[1])

def c_neg(a):
    return (-a[0], -a[1])

def c_mul(a, b):
    return (a[0]*b[0] - a[1]*b[1], a[0]*b[1] + a[1]*b[0])

def c_scale(s, a):
    return (s * a[0], s * a[1])

def c_conj(a):
    return (a[0], -a[1])

def c_abs2(a):
    return a[0]*a[0] + a[1]*a[1]

def c_div(a, b):
    d = c_abs2(b)
    assert mp.mpf(d.a) > 0, f"Interval division by zero: {d}"
    return ((a[0]*b[0] + a[1]*b[1]) / d, (a[1]*b[0] - a[0]*b[1]) / d)

def c_dot_h(p, v):
    """Hermitian inner product <p, v> = sum conj(p_j) * v_j."""
    s = c_iv(0, 0)
    for j in range(len(p)):
        s = c_add(s, c_mul(c_conj(p[j]), v[j]))
    return s

# --- Real Interval Dual Numbers: (val_iv, der_iv) ---
def rd(val, der=0):
    return (IV(val), IV(der))

def rd_add(a, b): return (a[0] + b[0], a[1] + b[1])
def rd_sub(a, b): return (a[0] - b[0], a[1] - b[1])
def rd_neg(a):    return (-a[0], -a[1])
def rd_mul(a, b): return (a[0]*b[0], a[0]*b[1] + a[1]*b[0])
def rd_div(a, b):
    assert not (b[0].a <= 0 <= b[0].b), f"Dual division by zero: {b[0]}"
    return (a[0]/b[0], (a[1]*b[0] - a[0]*b[1]) / (b[0]*b[0]))
def rd_sqrt(a):
    s = mp.iv.sqrt(a[0])
    return (s, a[1] / (IV(2)*s))

# --- Complex Interval Dual Numbers: (re_rd, im_rd) ---
def cd(re_rd, im_rd=None):
    if im_rd is None:
        im_rd = rd(0, 0)
    return (re_rd, im_rd)

def cd_add(a, b): return (rd_add(a[0], b[0]), rd_add(a[1], b[1]))
def cd_sub(a, b): return (rd_sub(a[0], b[0]), rd_sub(a[1], b[1]))
def cd_neg(a):    return (rd_neg(a[0]), rd_neg(a[1]))
def cd_mul(a, b):
    return (rd_sub(rd_mul(a[0], b[0]), rd_mul(a[1], b[1])),
            rd_add(rd_mul(a[0], b[1]), rd_mul(a[1], b[0])))
def cd_scale_rd(s, a): return (rd_mul(s, a[0]), rd_mul(s, a[1]))
def cd_conj(a):   return (a[0], rd_neg(a[1]))
def cd_abs2(a):   return rd_add(rd_mul(a[0], a[0]), rd_mul(a[1], a[1]))
def cd_div(a, b):
    d = cd_abs2(b)
    return (rd_div(rd_add(rd_mul(a[0], b[0]), rd_mul(a[1], b[1])), d),
            rd_div(rd_sub(rd_mul(a[1], b[0]), rd_mul(a[0], b[1])), d))
def cd_dot_h(p, v):
    s = cd(rd(0, 0), rd(0, 0))
    for j in range(len(p)):
        s = cd_add(s, cd_mul(cd_conj(p[j]), v[j]))
    return s

# --- Rump/Krawczyk Rigorous Real Interval Linear Solver (60-digit, ZERO float64) ---
def solve_iv_real(A_iv, b_iv):
    """
    Rigorous enclosure of x solving A*x = b for all A in A_iv, b in b_iv.
    Uses 60-digit mpmath point inverse R as preconditioner (R is exact constants).
    If alpha = ||I - R*A_iv||_inf < 1, then x in x0 + [-r, r] where
    r = ||R*(b_iv - A_iv*x0)||_inf / (1 - alpha).
    """
    n = len(b_iv)
    A_mid = mp.matrix([[mp.mpf(A_iv[i][j].mid) for j in range(n)] for i in range(n)])
    b_mid = mp.matrix([mp.mpf(b_iv[i].mid) for i in range(n)])
    R_mp = A_mid ** (-1)
    x0_mp = R_mp * b_mid

    # Convert exact point preconditioner R and x0 to degenerate intervals
    R_iv = [[IV(R_mp[i, j]) for j in range(n)] for i in range(n)]
    x0_iv = [IV(x0_mp[i]) for i in range(n)]

    # Compute res_iv = b_iv - A_iv * x0_iv
    res_iv = []
    for i in range(n):
        s = ZERO_IV
        for j in range(n):
            s = s + A_iv[i][j] * x0_iv[j]
        res_iv.append(b_iv[i] - s)

    # Compute z_iv = R_iv * res_iv
    z_iv = []
    for i in range(n):
        s = ZERO_IV
        for j in range(n):
            s = s + R_iv[i][j] * res_iv[j]
        z_iv.append(s)

    # Compute C_iv = I - R_iv * A_iv and alpha = ||C_iv||_inf
    alpha = mp.mpf(0)
    for i in range(n):
        row_sum = mp.mpf(0)
        for j in range(n):
            s = ZERO_IV
            for k in range(n):
                s = s + R_iv[i][k] * A_iv[k][j]
            entry = (ONE_IV - s) if i == j else (-s)
            row_sum += max(abs(mp.mpf(entry.a)), abs(mp.mpf(entry.b)))
        if row_sum > alpha:
            alpha = row_sum

    assert alpha < mp.mpf('0.5'), f"Rump contraction failed: alpha = {alpha}"
    z_norm = max(max(abs(mp.mpf(z.a)), abs(mp.mpf(z.b))) for z in z_iv)
    # Rigorous upper bound on radius using interval division
    rad_iv = IV(z_norm) / (ONE_IV - IV(alpha))
    rad = mp.mpf(rad_iv.b)
    err_box = mp.iv.mpf([-rad, rad])
    return [x0_iv[i] + err_box for i in range(n)]

def solve_iv_complex(M_iv, b_iv):
    """Solve n x n complex interval linear system via 2n x 2n real block system."""
    n = len(b_iv)
    A_r = [[ZERO_IV]*(2*n) for _ in range(2*n)]
    b_r = [ZERO_IV]*(2*n)
    for i in range(n):
        b_r[2*i]   = b_iv[i][0]
        b_r[2*i+1] = b_iv[i][1]
        for j in range(n):
            re_m, im_m = M_iv[i][j]
            A_r[2*i][2*j]     =  re_m
            A_r[2*i][2*j+1]   = -im_m
            A_r[2*i+1][2*j]   =  im_m
            A_r[2*i+1][2*j+1] =  re_m
    x_r = solve_iv_real(A_r, b_r)
    return [(x_r[2*i], x_r[2*i+1]) for i in range(n)]

def solve_cd_linear(M_cd, b_cd):
    """
    Rigorous enclosure of (x, dx) solving (M + eps*M')(x + eps*x') = b + eps*b'
    over complex interval dual numbers!
    """
    n = len(b_cd)
    M0 = [[(M_cd[i][j][0][0], M_cd[i][j][1][0]) for j in range(n)] for i in range(n)]
    b0 = [(b_cd[i][0][0], b_cd[i][1][0]) for i in range(n)]
    x0 = solve_iv_complex(M0, b0)

    # rhs_der = b' - M' * x0
    rhs1 = []
    for i in range(n):
        s = (b_cd[i][0][1], b_cd[i][1][1])
        for j in range(n):
            m1_ij = (M_cd[i][j][0][1], M_cd[i][j][1][1])
            s = c_sub(s, c_mul(m1_ij, x0[j]))
        rhs1.append(s)
    x1 = solve_iv_complex(M0, rhs1)
    return [((x0[i][0], x1[i][0]), (x0[i][1], x1[i][1])) for i in range(n)]

# --- Class 3 Zero-One CRN Tensors (Interval) ---
def eval_tensors_iv(h):
    h1, h2, h3, h4 = h
    A = [
        [c_iv(-2*h1), c_iv(-h2),   c_iv(-h3), c_iv(-2*h4)],
        [c_iv(-h1),   c_iv(-2*h2), c_iv(-h3), c_iv(-2*h4)],
        [c_iv(-h1),   c_iv(-h2),   c_iv(-h3), c_iv(-h4)  ],
        [c_iv(-h1),   c_iv(0),     c_iv(-h3), c_iv(-h4)  ],
    ]
    def B(u, v):
        s1 = c_iv(0)
        for j in range(4):
            for k in range(4):
                if j != k:
                    s1 = c_add(s1, c_scale(-h[j]*h[k], c_mul(u[j], v[k])))
        s2 = c_iv(0)
        for j in (0, 1, 3):
            for k in (0, 1, 3):
                if j != k:
                    s2 = c_add(s2, c_scale(-h[j]*h[k], c_mul(u[j], v[k])))
        s12 = c_add(s1, s2)
        return [s12, s12, s1, s1]
    def C(u, v, w):
        s1 = c_iv(0)
        for j in range(4):
            for k in range(4):
                if k == j: continue
                for l in range(4):
                    if l == j or l == k: continue
                    s1 = c_add(s1, c_scale(-h[j]*h[k]*h[l], c_mul(c_mul(u[j], v[k]), w[l])))
        s2 = c_iv(0)
        for j in (0, 1, 3):
            for k in (0, 1, 3):
                if k == j: continue
                for l in (0, 1, 3):
                    if l == j or l == k: continue
                    s2 = c_add(s2, c_scale(-h[j]*h[k]*h[l], c_mul(c_mul(u[j], v[k]), w[l])))
        s12 = c_add(s1, s2)
        return [s12, s12, s1, s1]
    def D(u, v, w, z):
        prod_h = h1 * h2 * h3 * h4
        s1 = c_iv(0)
        for p in itertools.permutations((0, 1, 2, 3)):
            t = c_mul(c_mul(u[p[0]], v[p[1]]), c_mul(w[p[2]], z[p[3]]))
            s1 = c_add(s1, c_scale(-prod_h, t))
        return [s1, s1, s1, s1]
    return A, B, C, D

def solve_h2_iv(h1):
    a = IV(12)*h1*h1 + IV(14)*h1 + IV(6)
    b = IV(12)*h1*h1*h1 + IV(22)*h1*h1 + IV(14)*h1 + IV(5)
    c = -IV(2)*h1*h1 - IV(2)*h1
    return (-b + mp.iv.sqrt(b*b - IV(4)*a*c)) / (IV(2)*a)

def eval_l1_l2_iv(h1_iv):
    """Rigorous 60-digit interval enclosure of (h2, w0, l1, l2, lam3, lam4) on the Hopf curve H3=0."""
    h2_iv = solve_h2_iv(h1_iv)
    h = [h1_iv, h2_iv, ONE_IV, ONE_IV]
    a1 = IV(2)*h1_iv + IV(2)*h2_iv + IV(2)
    a3 = h2_iv * (IV(2)*h1_iv + ONE_IV)
    a4 = h1_iv * h2_iv
    w0 = mp.iv.sqrt(a3 / a1)

    # Non-center eigenvalues lambda^2 + a1*lambda + a1*a4/a3 = 0
    disc_nc = a1*a1 - IV(4)*(a1*a4/a3)
    lam3 = (-a1 + mp.iv.sqrt(disc_nc)) / IV(2)
    lam4 = (-a1 - mp.iv.sqrt(disc_nc)) / IV(2)

    A, B, C, D = eval_tensors_iv(h)

    # Right eigenvector q: (A - i*w0*I) q = 0 with q[3] = 1
    M = [[c_sub(A[r][c], c_iv(0, w0) if r == c else c_iv(0)) for c in range(4)] for r in range(4)]
    M3 = [[M[r+1][c] for c in range(3)] for r in range(3)]
    rhs = [c_neg(M[r+1][3]) for r in range(3)]
    q012 = solve_iv_complex(M3, rhs)
    q_raw = [q012[0], q012[1], q012[2], c_iv(1)]
    nq = mp.iv.sqrt(sum((c_abs2(q_raw[j]) for j in range(4)), ZERO_IV))
    q = [c_scale(ONE_IV / nq, q_raw[j]) for j in range(4)]

    # Left eigenvector p: (A^T + i*w0*I) p = 0 with <p, q> = 1
    MT = [[c_add(A[c][r], c_iv(0, w0) if r == c else c_iv(0)) for c in range(4)] for r in range(4)]
    MT3 = [[MT[r+1][c] for c in range(3)] for r in range(3)]
    rhsT = [c_neg(MT[r+1][3]) for r in range(3)]
    p012 = solve_iv_complex(MT3, rhsT)
    p_raw = [p012[0], p012[1], p012[2], c_iv(1)]
    pq_conj = c_conj(c_dot_h(p_raw, q))
    p = [c_div(p_raw[j], pq_conj) for j in range(4)]

    qb = [c_conj(q[j]) for j in range(4)]

    # Helper: (z*I - A)
    def zI_minus_A(z_c):
        return [[c_sub(z_c if r == c else c_iv(0), A[r][c]) for c in range(4)] for r in range(4)]

    def v_add(*vecs):
        out = [c_iv(0)]*4
        for v in vecs:
            for j in range(4):
                out[j] = c_add(out[j], v[j])
        return out

    def v_scale(z_c, v):
        return [c_mul(z_c, v[j]) for j in range(4)]

    h20 = solve_iv_complex(zI_minus_A(c_iv(0, IV(2)*w0)), B(q, q))
    h11 = solve_iv_complex(zI_minus_A(c_iv(0, 0)), B(q, qb))

    term_21 = v_add(C(q, q, qb), v_scale(c_iv(2), B(q, h11)), B(qb, h20))
    c1 = c_scale(IV(1)/IV(2), c_dot_h(p, term_21))
    l1 = c1[0] / w0

    # Degree-3 and Degree-4 homological solves for l2
    h30 = solve_iv_complex(zI_minus_A(c_iv(0, IV(3)*w0)), v_add(C(q, q, q), v_scale(c_iv(3), B(q, h20))))

    rhs21 = v_add(term_21, v_scale(c_scale(IV(-2), c1), q))
    M1 = zI_minus_A(c_iv(0, w0))
    Bmat = [[c_iv(0)]*5 for _ in range(5)]
    for r in range(4):
        for c in range(4):
            Bmat[r][c] = M1[r][c]
        Bmat[r][4] = q[r]
        Bmat[4][r] = c_conj(p[r])
    sol21 = solve_iv_complex(Bmat, [rhs21[0], rhs21[1], rhs21[2], rhs21[3], c_iv(0)])
    h21 = sol21[:4]

    rhs31 = v_add(
        D(q, q, q, qb),
        v_scale(c_iv(3), C(q, q, h11)),
        v_scale(c_iv(3), C(q, qb, h20)),
        v_scale(c_iv(3), B(h20, h11)),
        B(qb, h30),
        v_scale(c_iv(3), B(q, h21)),
        v_scale(c_scale(IV(-6), c1), h20),
    )
    h31 = solve_iv_complex(zI_minus_A(c_iv(0, IV(2)*w0)), rhs31)

    h02 = [c_conj(h20[j]) for j in range(4)]
    h12 = [c_conj(h21[j]) for j in range(4)]
    c1_re2 = c_add(c1, c_conj(c1))
    rhs22 = v_add(
        D(q, q, qb, qb),
        v_scale(c_iv(4), C(q, qb, h11)),
        C(qb, qb, h20),
        C(q, q, h02),
        v_scale(c_iv(2), B(h11, h11)),
        v_scale(c_iv(2), B(q, h12)),
        v_scale(c_iv(2), B(qb, h21)),
        B(h20, h02),
        v_scale(c_scale(IV(-4), c1_re2), h11),
    )
    h22 = solve_iv_complex(zI_minus_A(c_iv(0, 0)), rhs22)

    term_32 = v_add(
        v_scale(c_iv(6), D(q, q, qb, h11)),
        v_scale(c_iv(3), D(q, qb, qb, h20)),
        D(q, q, q, h02),
        v_scale(c_iv(6), C(q, h11, h11)),
        v_scale(c_iv(6), C(qb, h20, h11)),
        v_scale(c_iv(3), C(q, h20, h02)),
        v_scale(c_iv(3), C(q, q, h12)),
        v_scale(c_iv(6), C(q, qb, h21)),
        C(qb, qb, h30),
        v_scale(c_iv(2), B(qb, h31)),
        v_scale(c_iv(3), B(q, h22)),
        v_scale(c_iv(6), B(h11, h21)),
        v_scale(c_iv(3), B(h20, h12)),
        B(h02, h30),
    )
    c2 = c_scale(ONE_IV / IV(12), c_dot_h(p, term_32))
    l2 = c2[0] / w0
    return h2_iv, w0, l1, l2, lam3, lam4

# --- Rigorous 60-digit Interval Forward-Mode Dual-Number AD for Transversality & Uniqueness ---
def eval_dual_Re_nu_and_l1(h_dual, w0_iv):
    """
    Given dual-number steady-state parameters h_dual = [h1_d, h2_d, h3_d, h4_d]
    evaluated at a Hopf box (where nu_0 = i*w0_iv), propagates exact interval dual numbers
    (ZERO finite differences!) to return:
      (Re(nu)_dual, l1_dual)
    """
    h1, h2, h3, h4 = h_dual
    a1 = rd_add(rd_add(rd_mul(rd(2), h1), rd_mul(rd(2), h2)), rd_add(h3, h4))
    a2 = rd_add(rd_add(rd_mul(rd(3), rd_mul(h1, h2)), rd_mul(h1, h3)),
                rd_add(rd_mul(h2, h3), rd_mul(rd(2), rd_mul(h2, h4))))
    a3 = rd_mul(h2, rd_add(rd_add(rd_mul(h1, h3), rd_mul(h1, h4)), rd_mul(h3, h4)))
    a4 = rd_mul(rd_mul(h1, h2), rd_mul(h3, h4))

    # Exact implicit differentiation of P(nu) = nu^4 + a1*nu^3 + a2*nu^2 + a3*nu + a4 = 0 at nu = i*w0
    # dP/dp (holding nu fixed at i*w0) = a1'*(i*w0)^3 + a2'*(i*w0)^2 + a3'*(i*w0) + a4'
    # P'(i*w0) = 4*(i*w0)^3 + 3*a1*(i*w0)^2 + 2*a2*(i*w0) + a3
    w0 = w0_iv
    w2 = w0 * w0
    w3 = w2 * w0
    dP_re = -a2[1]*w2 + a4[1]
    dP_im = -a1[1]*w3 + a3[1]*w0
    Pp_re = -IV(3)*a1[0]*w2 + a3[0]
    Pp_im = -IV(4)*w3 + IV(2)*a2[0]*w0
    dnu_c = c_neg(c_div((dP_re, dP_im), (Pp_re, Pp_im)))
    nu = cd((ZERO_IV, dnu_c[0]), (w0, dnu_c[1]))

    # Build dual Jacobian A_cd
    def zc(r): return cd(r, rd(0, 0))
    A = [
        [zc(rd_mul(rd(-2), h1)), zc(rd_neg(h2)),          zc(rd_neg(h3)), zc(rd_mul(rd(-2), h4))],
        [zc(rd_neg(h1)),         zc(rd_mul(rd(-2), h2)),  zc(rd_neg(h3)), zc(rd_mul(rd(-2), h4))],
        [zc(rd_neg(h1)),         zc(rd_neg(h2)),          zc(rd_neg(h3)), zc(rd_neg(h4))        ],
        [zc(rd_neg(h1)),         zc(rd(0, 0)),            zc(rd_neg(h3)), zc(rd_neg(h4))        ],
    ]
    def B_cd(u, v):
        s1 = cd(rd(0, 0), rd(0, 0))
        for j in range(4):
            for k in range(4):
                if j != k:
                    s1 = cd_add(s1, cd_scale_rd(rd_neg(rd_mul(h_dual[j], h_dual[k])), cd_mul(u[j], v[k])))
        s2 = cd(rd(0, 0), rd(0, 0))
        for j in (0, 1, 3):
            for k in (0, 1, 3):
                if j != k:
                    s2 = cd_add(s2, cd_scale_rd(rd_neg(rd_mul(h_dual[j], h_dual[k])), cd_mul(u[j], v[k])))
        s12 = cd_add(s1, s2)
        return [s12, s12, s1, s1]
    def C_cd(u, v, w):
        s1 = cd(rd(0, 0), rd(0, 0))
        for j in range(4):
            for k in range(4):
                if k == j: continue
                for l in range(4):
                    if l == j or l == k: continue
                    coeff = rd_neg(rd_mul(rd_mul(h_dual[j], h_dual[k]), h_dual[l]))
                    s1 = cd_add(s1, cd_scale_rd(coeff, cd_mul(cd_mul(u[j], v[k]), w[l])))
        s2 = cd(rd(0, 0), rd(0, 0))
        for j in (0, 1, 3):
            for k in (0, 1, 3):
                if k == j: continue
                for l in (0, 1, 3):
                    if l == j or l == k: continue
                    coeff = rd_neg(rd_mul(rd_mul(h_dual[j], h_dual[k]), h_dual[l]))
                    s2 = cd_add(s2, cd_scale_rd(coeff, cd_mul(cd_mul(u[j], v[k]), w[l])))
        s12 = cd_add(s1, s2)
        return [s12, s12, s1, s1]

    # Dual right eigenvector q: (A - nu*I) q = 0, q[3] = 1
    M = [[cd_sub(A[r][c], nu if r == c else cd(rd(0))) for c in range(4)] for r in range(4)]
    q012 = solve_cd_linear([[M[r+1][c] for c in range(3)] for r in range(3)], [cd_neg(M[r+1][3]) for r in range(3)])
    q_raw = [q012[0], q012[1], q012[2], cd(rd(1))]
    nq2 = rd(0, 0)
    for j in range(4):
        nq2 = rd_add(nq2, cd_abs2(q_raw[j]))
    nq = rd_sqrt(nq2)
    inv_nq = rd_div(rd(1), nq)
    q = [cd_scale_rd(inv_nq, q_raw[j]) for j in range(4)]

    # Dual left eigenvector p: (A^T - conj(nu)*I) p = 0, <p, q> = 1
    nu_b = cd_conj(nu)
    MT = [[cd_sub(A[c][r], nu_b if r == c else cd(rd(0))) for c in range(4)] for r in range(4)]
    p012 = solve_cd_linear([[MT[r+1][c] for c in range(3)] for r in range(3)], [cd_neg(MT[r+1][3]) for r in range(3)])
    p_raw = [p012[0], p012[1], p012[2], cd(rd(1))]
    pq_conj = cd_conj(cd_dot_h(p_raw, q))
    p = [cd_div(p_raw[j], pq_conj) for j in range(4)]

    qb = [cd_conj(q[j]) for j in range(4)]
    two_nu = cd_scale_rd(rd(2), nu)
    nu_plus_nub = cd_add(nu, nu_b)
    M20 = [[cd_sub(two_nu if r == c else cd(rd(0)), A[r][c]) for c in range(4)] for r in range(4)]
    M11 = [[cd_sub(nu_plus_nub if r == c else cd(rd(0)), A[r][c]) for c in range(4)] for r in range(4)]
    h20 = solve_cd_linear(M20, B_cd(q, q))
    h11 = solve_cd_linear(M11, B_cd(q, qb))

    t21 = [cd_add(cd_add(C_cd(q, q, qb)[j], cd_scale_rd(rd(2), B_cd(q, h11)[j])), B_cd(qb, h20)[j]) for j in range(4)]
    c1 = cd_scale_rd(rd(IV(1)/IV(2)), cd_dot_h(p, t21))
    l1_d = rd_div(c1[0], nu[1])
    return nu[0], l1_d

def main():
    base = Path(__file__).resolve().parent
    vxl_path = base / "crnt_class3_bautin.vxl"
    wit_path = base / "crnt_class3_bautin.witness.v1.json"
    wit_raw = wit_path.read_text(encoding="utf-8")
    wit = json.loads(wit_raw)

    # 1. Cryptographic hashes
    src_sha = hashlib.sha256(vxl_path.read_bytes()).hexdigest()
    assert src_sha == wit["source_sha256"], "source_sha256 mismatch"
    idx = wit_raw.rfind(',"witness_sha256":"')
    assert idx != -1
    wit_body = wit_raw[:idx] + "}"
    wit_sha = hashlib.sha256(wit_body.encode("utf-8")).hexdigest()
    assert wit_sha == wit["witness_sha256"], "witness_sha256 mismatch"

    # 2. Exact integer stoichiometric conservation (4 steps)
    cons_steps = [s for s in wit["steps"] if s["rule"] == "ExactLinearConservation"]
    assert len(cons_steps) == 4
    for s in cons_steps:
        val = sum(int(c) * int(x) for c, x in zip(s["coeffs"], s["qty"]))
        assert val == 0, f"Conservation failed: {s['name']}"

    # 3. Independently evaluate all 6 Krawczyk boxes K(X) subset int(X) in 60-digit mpmath.iv via DAG dual AD
    def eval_dag_dual(dag, x_iv, deriv_idx):
        nodes = []
        for op in dag:
            k = op["op"]
            if k == "arg":
                i = op["i"]
                nodes.append((x_iv[i], ONE_IV if i == deriv_idx else ZERO_IV))
            elif k == "const":
                nodes.append((IV(mp.mpf(repr(op["v"]))), ZERO_IV))
            elif k == "add":
                nodes.append(rd_add(nodes[op["a"]], nodes[op["b"]]))
            elif k == "sub":
                nodes.append(rd_sub(nodes[op["a"]], nodes[op["b"]]))
            elif k == "mul":
                nodes.append(rd_mul(nodes[op["a"]], nodes[op["b"]]))
            elif k == "div":
                nodes.append(rd_div(nodes[op["a"]], nodes[op["b"]]))
            else:
                raise ValueError(f"Unsupported op {k}")
        return nodes[-1]

    kraw_steps = [s for s in wit["steps"] if s["rule"] == "KrawczykRootWitness"]
    assert len(kraw_steps) == 6
    for s in kraw_steps:
        n = int(s["n"])
        X = [mp.iv.mpf([mp.mpf(repr(b[0])), mp.mpf(repr(b[1]))]) for b in s["X"]]
        m = [IV(mp.mpf(repr(v))) for v in s["m"]]
        Y = [[IV(mp.mpf(repr(v))) for v in row] for row in s["Y"]]
        for box in X:
            assert mp.mpf(box.a) > 0 and mp.mpf(box.b) > mp.mpf(box.a)
        # f(m) and J_f(X)
        fm = [eval_dag_dual(s["f_m_dags"][i], m, -1)[0] for i in range(n)]
        Jf = [[eval_dag_dual(s["f_m_dags"][i], X, j)[1] for j in range(n)] for i in range(n)]
        # K(X) = m - Y*f(m) + (I - Y*Jf(X))*(X - m)
        for i in range(n):
            yfm = ZERO_IV
            for j in range(n):
                yfm = yfm + Y[i][j] * fm[j]
            corr = ZERO_IV
            for j in range(n):
                yj = ZERO_IV
                for k in range(n):
                    yj = yj + Y[i][k] * Jf[k][j]
                entry = (ONE_IV - yj) if i == j else (-yj)
                corr = corr + entry * (X[j] - m[j])
            ki = m[i] - yfm + corr
            assert mp.mpf(ki.a) > mp.mpf(X[i].a) and mp.mpf(ki.b) < mp.mpf(X[i].b), (
                f"Krawczyk containment failed on {s['id']} dim {i}: K={ki}, X={X[i]}"
            )

    # 4. Verify all 3 ExactIntegerSylvesterPSD matrices (P > 0 AND uniform Q = -(C^T P + P C) > 0)
    psd_steps = [s for s in wit["steps"] if s["rule"] == "ExactIntegerSylvesterPSD"]
    assert len(psd_steps) == 3
    psd_h1_map = {
        "hopf_h1_1_supercritical_noncenter_lyapunov_psd": IV(1),
        "bautin_star_noncenter_lyapunov_psd": IV(mp.mpf("1.2263064224760247051422221809124328188424505023640423707944")),
        "hopf_h1_2_subcritical_noncenter_lyapunov_psd": IV(2),
    }
    for s in psd_steps:
        mat = s["M"]
        p00, p01, p10, p11 = int(mat[0][0]), int(mat[0][1]), int(mat[1][0]), int(mat[1][1])
        assert p01 == p10 and p00 > 0 and (p00 * p11 - p01 * p10) > 0, f"Sylvester PSD failed: {s['name']}"
        # Also verify Q = -(C^T P + P C) > 0 on the non-center companion block C = [[0, 1], [-c0, -c1]]
        h1_v = psd_h1_map[s["id"]]
        h2_v = solve_h2_iv(h1_v)
        c1 = IV(2)*h1_v + IV(2)*h2_v + IV(2)
        a3 = h2_v * (IV(2)*h1_v + ONE_IV)
        c0 = c1 * (h1_v * h2_v) / a3
        C_nc = [[ZERO_IV, ONE_IV], [-c0, -c1]]
        P_iv = [[IV(p00), IV(p01)], [IV(p10), IV(p11)]]
        Q_iv = [[ZERO_IV, ZERO_IV], [ZERO_IV, ZERO_IV]]
        for r in range(2):
            for c in range(2):
                val = ZERO_IV
                for k in range(2):
                    val = val + C_nc[k][r] * P_iv[k][c] + P_iv[r][k] * C_nc[k][c]
                Q_iv[r][c] = -val
        q_m1 = Q_iv[0][0]
        q_m2 = Q_iv[0][0] * Q_iv[1][1] - Q_iv[0][1] * Q_iv[1][0]
        assert mp.mpf(q_m1.a) > 0 and mp.mpf(q_m2.a) > 0, f"Lyapunov Q > 0 failed on {s['id']}: m1={q_m1}, m2={q_m2}"

    # 5. Rigorous 60-digit mpmath.iv Bautin Certification
    h1_center = mp.mpf("1.2263064224760247051422221809124328188424505023640423707944")
    rad_h1 = mp.mpf("1e-25")
    h1_lo_pt = h1_center - rad_h1
    h1_hi_pt = h1_center + rad_h1
    h1_box = mp.iv.mpf([h1_lo_pt, h1_hi_pt])

    # 5a. IVT Bracketing: l1(h1_lo_pt) < 0 < l1(h1_hi_pt)
    _, _, l1_lo, _, _, _ = eval_l1_l2_iv(IV(h1_lo_pt))
    _, _, l1_hi, _, _, _ = eval_l1_l2_iv(IV(h1_hi_pt))
    assert mp.mpf(l1_lo.b) < 0, f"IVT lower failed: {l1_lo}"
    assert mp.mpf(l1_hi.a) > 0, f"IVT upper failed: {l1_hi}"

    # 5b. Full box enclosure of h2*, w0*, l2*, lambda_3, lambda_4 over I_h1
    h2_box, w0_box, l1_box, l2_box, lam3_box, lam4_box = eval_l1_l2_iv(h1_box)
    assert mp.mpf(l2_box.b) < 0, f"l2 not strictly negative on box: {l2_box}"
    assert mp.mpf(lam3_box.b) < 0 and mp.mpf(lam4_box.b) < 0, "Non-center eigenvalues not strictly negative"

    # 5c. Rigorous uniqueness: dl1/dh1 > 0 across entire I_h1 via interval dual AD along H3=0
    h1_d_curve = rd(h1_box, ONE_IV)
    a_d = rd_add(rd_add(rd_mul(rd(12), rd_mul(h1_d_curve, h1_d_curve)), rd_mul(rd(14), h1_d_curve)), rd(6))
    b_d = rd_add(rd_add(rd_mul(rd(12), rd_mul(rd_mul(h1_d_curve, h1_d_curve), h1_d_curve)),
                        rd_mul(rd(22), rd_mul(h1_d_curve, h1_d_curve))),
                 rd_add(rd_mul(rd(14), h1_d_curve), rd(5)))
    c_d = rd_sub(rd_mul(rd(-2), rd_mul(h1_d_curve, h1_d_curve)), rd_mul(rd(2), h1_d_curve))
    disc_d = rd_sub(rd_mul(b_d, b_d), rd_mul(rd(4), rd_mul(a_d, c_d)))
    h2_d_curve = rd_div(rd_add(rd_neg(b_d), rd_sqrt(disc_d)), rd_mul(rd(2), a_d))
    _, l1_curve_d = eval_dual_Re_nu_and_l1([h1_d_curve, h2_d_curve, rd(1, 0), rd(1, 0)], w0_box)
    dl1_dh1_box = l1_curve_d[1]
    assert mp.mpf(dl1_dh1_box.a) > 0, f"Uniqueness failed: dl1/dh1 = {dl1_curve_d}"

    # 5d. Rigorous 2x2 Transversality Jacobian d(Re nu_+, l1)/d(k3, k4) over entire I_h1
    # Fixing k1* = k2* = h1_box * h2_box, k5 = 1:
    #   h1 = k3, h2 = k4, h3 = 1, h4 = (k2*)/(k3*k4)
    #   => dh/dk3 = (1, 0, 0, -1/h1), dh/dk4 = (0, 1, 0, -1/h2) at h3=h4=1!
    dr_dk3_d, dl_dk3_d = eval_dual_Re_nu_and_l1(
        [rd(h1_box, ONE_IV), rd(h2_box, ZERO_IV), rd(ONE_IV, ZERO_IV), rd(ONE_IV, -ONE_IV / h1_box)],
        w0_box,
    )
    dr_dk4_d, dl_dk4_d = eval_dual_Re_nu_and_l1(
        [rd(h1_box, ZERO_IV), rd(h2_box, ONE_IV), rd(ONE_IV, ZERO_IV), rd(ONE_IV, -ONE_IV / h2_box)],
        w0_box,
    )
    det_transv = dr_dk3_d[1] * dl_dk4_d[1] - dr_dk4_d[1] * dl_dk3_d[1]
    assert mp.mpf(det_transv.a) > 0, f"Transversality Jacobian not strictly nonzero: {det_transv}"

    def iv_pair(x):
        return [mp.nstr(mp.mpf(x.a), 32), mp.nstr(mp.mpf(x.b), 32)]

    receipt = {
        "schema": "vexil.stage2_receipt.v1",
        "target": "Class 3 Minimal Zero-One Mass-Action CRN Bautin Bifurcation (Wang & Xia, arXiv:2612.45461v1)",
        "precision_dps": 60,
        "float64_used": False,
        "finite_differences_used": False,
        "source_sha256": src_sha,
        "witness_sha256": wit_sha,
        "stage1_steps_verified": {
            "ExactLinearConservation": 4,
            "KrawczykRootWitness": 6,
            "ExactIntegerSylvesterPSD": 3,
        },
        "bautin_certification": {
            "h1_star_box": iv_pair(h1_box),
            "h2_star_box": iv_pair(h2_box),
            "omega0_star_box": iv_pair(w0_box),
            "ivt_l1_lower_box": iv_pair(l1_lo),
            "ivt_l1_upper_box": iv_pair(l1_hi),
            "ivt_sign_change_verified": True,
            "dl1_dh1_on_box": iv_pair(dl1_dh1_box),
            "uniqueness_on_box_verified": True,
            "l2_star_box": iv_pair(l2_box),
            "l2_strictly_negative_verified": True,
            "transversality_jacobian": {
                "dRe_nu_dk3": iv_pair(dr_dk3_d[1]),
                "dRe_nu_dk4": iv_pair(dr_dk4_d[1]),
                "dl1_dk3": iv_pair(dl_dk3_d[1]),
                "dl1_dk4": iv_pair(dl_dk4_d[1]),
                "det_J_transv_box": iv_pair(det_transv),
                "transversality_strictly_positive_verified": True,
            },
            "non_center_eigenvalues": {
                "lambda_3_box": iv_pair(lam3_box),
                "lambda_4_box": iv_pair(lam4_box),
                "strictly_negative_verified": True,
            },
        },
        "status": "PASS",
    }
    (base / "verification_receipt.json").write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    print("STAGE 2 INDEPENDENT 60-DIGIT INTERVAL + DUAL-AD VERIFICATION: PASS")
    print("  h1* in", receipt["bautin_certification"]["h1_star_box"])
    print("  h2* in", receipt["bautin_certification"]["h2_star_box"])
    print("  l1(h1^-) < 0:", mp.nstr(mp.mpf(l1_lo.b), 12), "< 0")
    print("  l1(h1^+) > 0:", mp.nstr(mp.mpf(l1_hi.a), 12), "> 0")
    print("  dl1/dh1  > 0:", iv_pair(dl1_dh1_box)[0], "..", iv_pair(dl1_dh1_box)[1])
    print("  l2(I_h1) < 0:", iv_pair(l2_box)[0], "..", iv_pair(l2_box)[1])
    print("  det J_T  > 0:", iv_pair(det_transv)[0], "..", iv_pair(det_transv)[1])
    print("  lambda_3 < 0:", iv_pair(lam3_box)[0], "..", iv_pair(lam3_box)[1])
    print("  lambda_4 < 0:", iv_pair(lam4_box)[0], "..", iv_pair(lam4_box)[1])

if __name__ == "__main__":
    main()
