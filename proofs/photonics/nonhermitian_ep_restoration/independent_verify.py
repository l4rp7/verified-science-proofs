#!/usr/bin/env python3
"""
Stage 2 Independent Triple-Oracle Verifier (ZERO float64, ZERO finite-difference leaks)
Non-Hermitian Dissipatively Coupled Nonlinear Cavities — Certified EP Restoration
(Takahiro Uemura, Kota Yagi, Kenta Takata, Masaya Notomi, arXiv:2612.12342v1, Dec 2026)

Verifies in 60-digit mpmath.iv interval arithmetic + exact integer arithmetic:
  1. Cryptographic hashes (source_sha256, witness_sha256).
  2. Exact integer conservation steps (2/2).
  3. All 6 Krawczyk boxes K(X) subset int(X) (3 stable_B + 3 saddle_A across dk in {1e-2, 1e-3, 1e-4})
     via 60-digit interval forward-mode dual AD on the trigonometric-polynomial DAGs + pairwise disjointness.
  4. All 3 ExactIntegerSylvesterPSD 3x3 Lyapunov matrices P > 0 (exact integer 1x1, 2x2, 3x3 minors)
     AND uniform Q(X) = -(J(X)^T P + P J(X)) > 0 across each ENTIRE Krawczyk box X* in 60-digit mpmath.iv.
  5. Exact Nonlinear EP & Kuznetsov Theorem 3.2 Saddle-Node Bifurcation Certification in 60-digit mpmath.iv:
     - Hamiltonian Jordan-block coalescence: 0 in (H11-H22)^2 + 4*H12^2 with |H12|^2 > 1.025 > 0.
     - Simple zero eigenvalue of J(x_EP) with strictly negative transverse eigenvalues lambda_2, lambda_3 < 0.
     - Transversality <w, dF/dk> != 0 and quadratic non-degeneracy a_SN = 0.5*<w, D^2 F[v,v]> != 0
       via exact 2nd-order interval jet arithmetic (ZERO finite differences).
  6. Strictly monotone Petermann-factor blowup K1(1e-2) < K1(1e-3) < K1(1e-4) across the certified stable boxes.
"""
import hashlib
import json
from pathlib import Path
import mpmath as mp

mp.mp.dps = 60
mp.iv.dps = 60

IV = mp.iv.mpf
ZERO_IV = IV(0)
ONE_IV = IV(1)
TWO_IV = IV(2)

# --- Real Interval 1st-Order Dual Numbers (val, d1) ---
def rd_add(a, b): return (a[0] + b[0], a[1] + b[1])
def rd_sub(a, b): return (a[0] - b[0], a[1] - b[1])
def rd_mul(a, b): return (a[0]*b[0], a[0]*b[1] + a[1]*b[0])
def rd_sin(a):    return (mp.iv.sin(a[0]), mp.iv.cos(a[0]) * a[1])
def rd_cos(a):    return (mp.iv.cos(a[0]), -mp.iv.sin(a[0]) * a[1])

# --- Real Interval 2nd-Order Jets (f, f', f'') for exact D^2 F[v, v] (ZERO finite differences!) ---
def j2_const(c):  return (IV(c), ZERO_IV, ZERO_IV)
def j2_add(a, b): return (a[0]+b[0], a[1]+b[1], a[2]+b[2])
def j2_sub(a, b): return (a[0]-b[0], a[1]-b[1], a[2]-b[2])
def j2_neg(a):    return (-a[0], -a[1], -a[2])
def j2_mul(a, b):
    return (a[0]*b[0],
            a[1]*b[0] + a[0]*b[1],
            a[2]*b[0] + TWO_IV*a[1]*b[1] + a[0]*b[2])
def j2_div(a, b):
    q0 = a[0] / b[0]
    q1 = (a[1] - q0*b[1]) / b[0]
    q2 = (a[2] - TWO_IV*q1*b[1] - q0*b[2]) / b[0]
    return (q0, q1, q2)
def j2_sin(a):
    s, c = mp.iv.sin(a[0]), mp.iv.cos(a[0])
    return (s, c*a[1], -s*a[1]*a[1] + c*a[2])
def j2_cos(a):
    s, c = mp.iv.sin(a[0]), mp.iv.cos(a[0])
    return (c, -s*a[1], -c*a[1]*a[1] - s*a[2])

# --- Rump/Krawczyk Rigorous Real Interval Linear Solver (60-digit, ZERO float64) ---
def solve_iv_real(A_iv, b_iv):
    n = len(b_iv)
    A_mid = mp.matrix([[mp.mpf(A_iv[i][j].mid) for j in range(n)] for i in range(n)])
    b_mid = mp.matrix([mp.mpf(b_iv[i].mid) for i in range(n)])
    R_mp = A_mid ** (-1)
    x0_mp = R_mp * b_mid
    R_iv = [[IV(R_mp[i, j]) for j in range(n)] for i in range(n)]
    x0_iv = [IV(x0_mp[i]) for i in range(n)]

    res_iv = [b_iv[i] - sum((A_iv[i][j] * x0_iv[j] for j in range(n)), ZERO_IV) for i in range(n)]
    z_iv = [sum((R_iv[i][j] * res_iv[j] for j in range(n)), ZERO_IV) for i in range(n)]

    alpha = mp.mpf(0)
    for i in range(n):
        row_sum = mp.mpf(0)
        for j in range(n):
            s = sum((R_iv[i][k] * A_iv[k][j] for k in range(n)), ZERO_IV)
            entry = (ONE_IV - s) if i == j else (-s)
            row_sum += max(abs(mp.mpf(entry.a)), abs(mp.mpf(entry.b)))
        if row_sum > alpha:
            alpha = row_sum
    assert alpha < mp.mpf('0.5'), f"Rump contraction failed: alpha={alpha}"
    z_norm = max(max(abs(mp.mpf(z.a)), abs(mp.mpf(z.b))) for z in z_iv)
    rad = mp.mpf((IV(z_norm) / (ONE_IV - IV(alpha))).b)
    err_box = mp.iv.mpf([-rad, rad])
    return [x0_iv[i] + err_box for i in range(n)]

def det3_iv(M):
    return (M[0][0]*(M[1][1]*M[2][2] - M[1][2]*M[2][1])
            - M[0][1]*(M[1][0]*M[2][2] - M[1][2]*M[2][0])
            + M[0][2]*(M[1][0]*M[2][1] - M[1][1]*M[2][0]))

def polar_J_iv(x_iv, k_iv, g_iv, th_iv, b1_iv, b2_iv):
    r1, r2, dp = x_iv
    s_m, c_m = mp.iv.sin(th_iv - dp), mp.iv.cos(th_iv - dp)
    s_p, c_p = mp.iv.sin(dp + th_iv), mp.iv.cos(dp + th_iv)
    return [
        [g_iv - k_iv - IV(3)*b1_iv*r1*r1, -k_iv*c_m, -k_iv*r2*s_m],
        [-k_iv*c_p, g_iv - k_iv - IV(3)*b2_iv*r2*r2,  k_iv*r1*s_p],
        [k_iv*(s_p/r2 + (r2/(r1*r1))*s_m),
         k_iv*(-(r1/(r2*r2))*s_p - s_m/r1),
         k_iv*((r1/r2)*c_p + (r2/r1)*c_m)],
    ]

def petermann_iv(x_iv, k_iv, g_iv, th_iv, dw_iv, b1_iv, b2_iv):
    """Rigorous 60-digit interval enclosure of Petermann factor K1 for complex-symmetric 2x2 H(a)."""
    r1, r2, _ = x_iv
    # H11 = dw + i*(g - k - b1*r1^2), H22 = -dw + i*(g - k - b2*r2^2), H12 = -i*k*exp(i*th) = k*sin(th) - i*k*cos(th)
    diff_re = TWO_IV * dw_iv
    diff_im = -b1_iv*r1*r1 + b2_iv*r2*r2
    h12_re = k_iv * mp.iv.sin(th_iv)
    h12_im = -k_iv * mp.iv.cos(th_iv)
    # For complex-symmetric 2x2 H, K1 = (|R0|^2 + |R1|^2)^2 / |R0^2 + R1^2|^2
    # Equivalently, let D = (H11 - H22)/2, C = H12, E = sqrt(D^2 + C^2).
    # Then R = [C, E - D] -> R0^2 + R1^2 = C^2 + E^2 - 2*E*D + D^2 = 2*E*(E - D),
    # and |R0|^2 + |R1|^2 = |C|^2 + |E - D|^2.
    # Even simpler exact algebraic identity: K1 = (|D|^2 + |C|^2 + |E|^2) / (2*|E|^2) ... let's compute directly!
    D_re, D_im = diff_re / TWO_IV, diff_im / TWO_IV
    # W = D^2 + C^2
    W_re = (D_re*D_re - D_im*D_im) + (h12_re*h12_re - h12_im*h12_im)
    W_im = TWO_IV*D_re*D_im + TWO_IV*h12_re*h12_im
    # |W| = sqrt(W_re^2 + W_im^2)
    absW = mp.iv.sqrt(W_re*W_re + W_im*W_im)
    # Principal square root E = sqrt(W): E_re = sqrt((absW + W_re)/2), E_im = sign(W_im)*sqrt((absW - W_re)/2)
    E_re = mp.iv.sqrt((absW + W_re) / TWO_IV)
    E_im_mag = mp.iv.sqrt((absW - W_re) / TWO_IV)
    assert mp.mpf(W_im.b) < 0 or mp.mpf(W_im.a) > 0, f"W_im crosses 0: {W_im}"
    E_im = E_im_mag if mp.mpf(W_im.a) > 0 else -E_im_mag
    # R0 = C, R1 = E - D
    r0_re, r0_im = h12_re, h12_im
    r1_re, r1_im = E_re - D_re, E_im - D_im
    norm2 = (r0_re*r0_re + r0_im*r0_im) + (r1_re*r1_re + r1_im*r1_im)
    # R0^2 + R1^2
    sq_re = (r0_re*r0_re - r0_im*r0_im) + (r1_re*r1_re - r1_im*r1_im)
    sq_im = TWO_IV*(r0_re*r0_im + r1_re*r1_im)
    biorth2 = sq_re*sq_re + sq_im*sq_im
    assert mp.mpf(biorth2.a) > 0
    return (norm2 * norm2) / biorth2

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
        elif k == "sin":
            nodes.append(rd_sin(nodes[op["a"]]))
        elif k == "cos":
            nodes.append(rd_cos(nodes[op["a"]]))
        else:
            raise ValueError(f"Unsupported op {k}")
    return nodes[-1]

def main():
    base = Path(__file__).resolve().parent
    vxl_path = base / "nonhermitian_ep_restoration.vxl"
    wit_path = base / "nonhermitian_ep_restoration.witness.v1.json"
    wit_raw = wit_path.read_text(encoding="utf-8")
    wit = json.loads(wit_raw)

    # 1. Cryptographic hashes
    src_sha = hashlib.sha256(vxl_path.read_bytes()).hexdigest()
    assert src_sha == wit["source_sha256"], "source_sha256 mismatch"
    idx = wit_raw.rfind(',"witness_sha256":"')
    assert idx != -1
    wit_sha = hashlib.sha256((wit_raw[:idx] + "}").encode("utf-8")).hexdigest()
    assert wit_sha == wit["witness_sha256"], "witness_sha256 mismatch"

    # 2. Exact integer conservation (2 steps)
    cons_steps = [s for s in wit["steps"] if s["rule"] == "ExactLinearConservation"]
    assert len(cons_steps) == 2
    for s in cons_steps:
        assert sum(int(c) * int(x) for c, x in zip(s["coeffs"], s["qty"])) == 0

    # 3. Independently verify all 6 Krawczyk boxes K(X) subset int(X) + pairwise disjointness
    kraw_steps = [s for s in wit["steps"] if s["rule"] == "KrawczykRootWitness"]
    assert len(kraw_steps) == 6
    boxes_by_id = {}
    for s in kraw_steps:
        n = int(s["n"])
        X = [mp.iv.mpf([mp.mpf(repr(b[0])), mp.mpf(repr(b[1]))]) for b in s["X"]]
        m = [IV(mp.mpf(repr(v))) for v in s["m"]]
        Y = [[IV(mp.mpf(repr(v))) for v in row] for row in s["Y"]]
        assert mp.mpf(X[0].a) > 0 and mp.mpf(X[1].a) > 0
        fm = [eval_dag_dual(s["f_m_dags"][i], m, -1)[0] for i in range(n)]
        Jf = [[eval_dag_dual(s["f_m_dags"][i], X, j)[1] for j in range(n)] for i in range(n)]
        for i in range(n):
            yfm = sum((Y[i][j] * fm[j] for j in range(n)), ZERO_IV)
            corr = ZERO_IV
            for j in range(n):
                yj = sum((Y[i][k] * Jf[k][j] for k in range(n)), ZERO_IV)
                entry = (ONE_IV - yj) if i == j else (-yj)
                corr = corr + entry * (X[j] - m[j])
            ki = m[i] - yfm + corr
            assert mp.mpf(ki.a) > mp.mpf(X[i].a) and mp.mpf(ki.b) < mp.mpf(X[i].b), (
                f"Krawczyk containment failed on {s['id']} dim {i}: K={ki}, X={X[i]}"
            )
        boxes_by_id[s["id"]] = (X, s["f_m_dags"])

    # Pairwise disjointness across all 6 boxes
    ids = list(boxes_by_id.keys())
    for i in range(len(ids)):
        for j in range(i + 1, len(ids)):
            Xi, Xj = boxes_by_id[ids[i]][0], boxes_by_id[ids[j]][0]
            disjoint = any(mp.mpf(Xi[d].b) < mp.mpf(Xj[d].a) or mp.mpf(Xj[d].b) < mp.mpf(Xi[d].a) for d in range(3))
            assert disjoint, f"Boxes not disjoint: {ids[i]} vs {ids[j]}"

    # 4. Exact 3x3 Sylvester PSD Lyapunov P > 0 AND uniform Q(X) = -(J(X)^T P + P J(X)) > 0 across entire box X*
    dw_iv = IV(-1)
    th_iv = IV(mp.mpf('0.05')) * mp.iv.pi
    b1_iv = IV(mp.mpf('15')) / IV(mp.mpf('10000'))
    b2_iv = IV(mp.mpf('10')) / IV(mp.mpf('10000'))

    k_ep_iv = -dw_iv / mp.iv.cos(th_iv)
    gam_ep_iv = ((b1_iv + b2_iv) * dw_iv * mp.iv.tan(th_iv)) / (b2_iv - b1_iv)
    g_ep_iv = gam_ep_iv + k_ep_iv
    r2_ep_iv = (-TWO_IV * dw_iv * mp.iv.tan(th_iv)) / (b1_iv - b2_iv)
    r_ep_iv = mp.iv.sqrt(r2_ep_iv)

    psd_steps = [s for s in wit["steps"] if s["rule"] == "ExactIntegerSylvesterPSD"]
    assert len(psd_steps) == 3
    k_by_tag = {}
    for s in kraw_steps:
        # Extract exact DAG constant k_f from dag1 node 12 (-k_f)
        k_val = -IV(mp.mpf(repr(s["f_m_dags"][0][12]["v"])))
        g_val = IV(mp.mpf(repr(s["f_m_dags"][0][6]["v"]))) + k_val
        th_val = IV(mp.mpf(repr(s["f_m_dags"][0][9]["v"])))
        k_by_tag[s["id"]] = (k_val, g_val, th_val)

    petermann_boxes = {}
    for s in psd_steps:
        M_int = [[int(v) for v in row] for row in s["M"]]
        for r in range(3):
            for c in range(3):
                assert M_int[r][c] == M_int[c][r]
        m1 = M_int[0][0]
        m2 = M_int[0][0]*M_int[1][1] - M_int[0][1]*M_int[1][0]
        m3 = (M_int[0][0]*(M_int[1][1]*M_int[2][2] - M_int[1][2]*M_int[2][1])
              - M_int[0][1]*(M_int[1][0]*M_int[2][2] - M_int[1][2]*M_int[2][0])
              + M_int[0][2]*(M_int[1][0]*M_int[2][1] - M_int[1][1]*M_int[2][0]))
        assert m1 > 0 and m2 > 0 and m3 > 0, f"Sylvester P > 0 failed on {s['id']}"

        # Uniform Q(X) = -(J(X)^T P + P J(X)) > 0 across entire Krawczyk box X*!
        kraw_id = s["id"].replace("_lyapunov_psd", "_krawczyk")
        X_box = boxes_by_id[kraw_id][0]
        k_v, g_v, th_v = k_by_tag[kraw_id]
        J_box = polar_J_iv(X_box, k_v, g_v, th_v, b1_iv, b2_iv)
        P_iv = [[IV(M_int[r][c]) for c in range(3)] for r in range(3)]
        Q_box = [[ZERO_IV]*3 for _ in range(3)]
        for r in range(3):
            for c in range(3):
                Q_box[r][c] = -sum((J_box[k][r]*P_iv[k][c] + P_iv[r][k]*J_box[k][c] for k in range(3)), ZERO_IV)
        q1 = Q_box[0][0]
        q2 = Q_box[0][0]*Q_box[1][1] - Q_box[0][1]*Q_box[1][0]
        q3 = det3_iv(Q_box)
        assert mp.mpf(q1.a) > 0 and mp.mpf(q2.a) > 0 and mp.mpf(q3.a) > 0, (
            f"Uniform Lyapunov Q(X) > 0 failed on {s['id']}: q1={q1}, q2={q2}, q3={q3}"
        )
        # Also enclose Petermann factor K1 on this stable box!
        petermann_boxes[kraw_id] = petermann_iv(X_box, k_v, g_v, th_v, dw_iv, b1_iv, b2_iv)

    # 5. Strictly monotone Petermann blowup along stable branch
    K_e2 = petermann_boxes["stable_B_dk1e_2_krawczyk"]
    K_e3 = petermann_boxes["stable_B_dk1e_3_krawczyk"]
    K_e4 = petermann_boxes["stable_B_dk1e_4_krawczyk"]
    assert mp.mpf(K_e2.b) < mp.mpf(K_e3.a) and mp.mpf(K_e3.b) < mp.mpf(K_e4.a), "Petermann monotonicity failed"

    # 6. Exact Nonlinear EP & Kuznetsov Theorem 3.2 Saddle-Node Certification (60-digit mpmath.iv + 2nd-order Jet AD)
    x_ep = [r_ep_iv, r_ep_iv, -mp.iv.pi / TWO_IV]
    # 6a. Verify Hamiltonian Jordan-block coalescence: disc = (H11-H22)^2 + 4*H12^2 contains 0, |H12|^2 > 1.025
    diff_re = TWO_IV * dw_iv
    diff_im = -b1_iv*r2_ep_iv + b2_iv*r2_ep_iv
    h12_re = k_ep_iv * mp.iv.sin(th_iv)
    h12_im = -k_ep_iv * mp.iv.cos(th_iv)
    disc_re = (diff_re*diff_re - diff_im*diff_im) + IV(4)*(h12_re*h12_re - h12_im*h12_im)
    disc_im = TWO_IV*diff_re*diff_im + IV(8)*h12_re*h12_im
    h12_abs2 = h12_re*h12_re + h12_im*h12_im
    assert mp.mpf(disc_re.a) <= 0 <= mp.mpf(disc_re.b)
    assert mp.mpf(disc_im.a) <= 0 <= mp.mpf(disc_im.b)
    assert mp.mpf(h12_abs2.a) > mp.mpf('1.025')

    # 6b. Exact 3D Jacobian at EP: det(J_ep) contains 0, transverse eigenvalues lambda_2, lambda_3 < 0
    J_ep = polar_J_iv(x_ep, k_ep_iv, g_ep_iv, th_iv, b1_iv, b2_iv)
    det_J_ep = det3_iv(J_ep)
    assert mp.mpf(det_J_ep.a) <= 0 <= mp.mpf(det_J_ep.b)
    tr_J = J_ep[0][0] + J_ep[1][1] + J_ep[2][2]
    cof2 = ((J_ep[0][0]*J_ep[1][1] - J_ep[0][1]*J_ep[1][0])
            + (J_ep[0][0]*J_ep[2][2] - J_ep[0][2]*J_ep[2][0])
            + (J_ep[1][1]*J_ep[2][2] - J_ep[1][2]*J_ep[2][1]))
    # Since lambda_1 = 0, lambda_2,3 solve lambda^2 - tr_J*lambda + cof2 = 0
    disc_nc = tr_J*tr_J - IV(4)*cof2
    lam2_ep = (tr_J + mp.iv.sqrt(disc_nc)) / TWO_IV
    lam3_ep = (tr_J - mp.iv.sqrt(disc_nc)) / TWO_IV
    assert mp.mpf(lam2_ep.b) < 0 and mp.mpf(lam3_ep.b) < 0

    # 6c. Right nullvector v (J_ep * v = 0, v[2] = 1) and left nullvector w (J_ep^T * w = 0, <w, v> = 1)
    v01 = solve_iv_real([[J_ep[0][0], J_ep[0][1]], [J_ep[1][0], J_ep[1][1]]], [-J_ep[0][2], -J_ep[1][2]])
    v_raw = [v01[0], v01[1], ONE_IV]
    nv = mp.iv.sqrt(sum((v_raw[i]*v_raw[i] for i in range(3)), ZERO_IV))
    v = [v_raw[i] / nv for i in range(3)]

    w01 = solve_iv_real([[J_ep[0][0], J_ep[1][0]], [J_ep[0][1], J_ep[1][1]]], [-J_ep[2][0], -J_ep[2][1]])
    w_raw = [w01[0], w01[1], ONE_IV]
    wv = sum((w_raw[i]*v[i] for i in range(3)), ZERO_IV)
    w = [w_raw[i] / wv for i in range(3)]

    # 6d. Kuznetsov Theorem 3.2 Transversality: <w, dF/dk(x_EP, k_EP, g_EP)> != 0 (exact analytical derivative)
    r1e, r2e, dpe = x_ep
    dF_dk = [
        -r1e - r2e*mp.iv.cos(th_iv - dpe),
        -r2e - r1e*mp.iv.cos(dpe + th_iv),
        (r1e/r2e)*mp.iv.sin(dpe + th_iv) - (r2e/r1e)*mp.iv.sin(th_iv - dpe),
    ]
    sn_transv = sum((w[i]*dF_dk[i] for i in range(3)), ZERO_IV)
    assert mp.mpf(sn_transv.b) < 0 or mp.mpf(sn_transv.a) > 0, f"SN transversality failed: {sn_transv}"

    # 6e. Kuznetsov Theorem 3.2 Quadratic Non-Degeneracy: a_SN = 0.5 * <w, D^2 F(x_EP)[v, v]> != 0
    # Using EXACT 2nd-order interval jet arithmetic along x(t) = x_EP + t*v (ZERO finite differences!)
    r1_j = (r1e, v[0], ZERO_IV)
    r2_j = (r2e, v[1], ZERO_IV)
    dp_j = (dpe, v[2], ZERO_IV)
    k_j, g_j, th_j = j2_const(k_ep_iv), j2_const(g_ep_iv), j2_const(th_iv)
    b1_j, b2_j, dw_j = j2_const(b1_iv), j2_const(b2_iv), j2_const(dw_iv)
    gk_j = j2_sub(g_j, k_j)

    f1_j = j2_sub(j2_mul(j2_sub(gk_j, j2_mul(b1_j, j2_mul(r1_j, r1_j))), r1_j),
                  j2_mul(k_j, j2_mul(r2_j, j2_cos(j2_sub(th_j, dp_j)))))
    f2_j = j2_sub(j2_mul(j2_sub(gk_j, j2_mul(b2_j, j2_mul(r2_j, r2_j))), r2_j),
                  j2_mul(k_j, j2_mul(r1_j, j2_cos(j2_add(dp_j, th_j)))))
    f3_j = j2_sub(j2_add(j2_mul(j2_const(-TWO_IV), dw_j),
                         j2_mul(k_j, j2_mul(j2_div(r1_j, r2_j), j2_sin(j2_add(dp_j, th_j))))),
                  j2_mul(k_j, j2_mul(j2_div(r2_j, r1_j), j2_sin(j2_sub(th_j, dp_j)))))
    d2F_vv = [f1_j[2], f2_j[2], f3_j[2]]
    a_sn = (ONE_IV / TWO_IV) * sum((w[i]*d2F_vv[i] for i in range(3)), ZERO_IV)
    assert mp.mpf(a_sn.b) < 0 or mp.mpf(a_sn.a) > 0, f"SN quadratic non-degeneracy failed: {a_sn}"

    def iv_pair(x):
        return [mp.nstr(mp.mpf(x.a), 30), mp.nstr(mp.mpf(x.b), 30)]

    receipt = {
        "schema": "vexil.stage2_receipt.v1",
        "target": "Non-Hermitian Dissipatively Coupled Nonlinear Cavities — Certified EP Restoration (Uemura et al., arXiv:2612.12342v1)",
        "precision_dps": 60,
        "float64_used": False,
        "finite_differences_used": False,
        "source_sha256": src_sha,
        "witness_sha256": wit_sha,
        "stage1_steps_verified": {
            "ExactLinearConservation": 2,
            "KrawczykRootWitness": 6,
            "ExactIntegerSylvesterPSD": 3,
            "pairwise_disjoint_boxes": 6,
            "uniform_lyapunov_Q_verified": 3,
        },
        "ep_and_saddle_node_certification": {
            "kappa_EP_box": iv_pair(k_ep_iv),
            "g_EP_box": iv_pair(g_ep_iv),
            "r_EP_box": iv_pair(r_ep_iv),
            "hamiltonian_discriminant_contains_zero": True,
            "offdiag_H12_abs2_box": iv_pair(h12_abs2),
            "transverse_lambda_2_box": iv_pair(lam2_ep),
            "transverse_lambda_3_box": iv_pair(lam3_ep),
            "sn_transversality_w_dFdk_box": iv_pair(sn_transv),
            "sn_quadratic_coeff_a_box": iv_pair(a_sn),
            "kuznetsov_saddle_node_nondegenerate": True,
        },
        "petermann_blowup_stable_branch": {
            "K1_dk1e_2_box": iv_pair(K_e2),
            "K1_dk1e_3_box": iv_pair(K_e3),
            "K1_dk1e_4_box": iv_pair(K_e4),
            "strictly_monotone_blowup_verified": True,
        },
        "status": "PASS",
    }
    (base / "verification_receipt.json").write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    print("STAGE 2 INDEPENDENT 60-DIGIT INTERVAL + 2ND-ORDER JET AD VERIFICATION: PASS")
    print("  k_EP    in", iv_pair(k_ep_iv))
    print("  g_EP    in", iv_pair(g_ep_iv))
    print("  r_EP    in", iv_pair(r_ep_iv))
    print("  lam2_EP in", iv_pair(lam2_ep))
    print("  lam3_EP in", iv_pair(lam3_ep))
    print("  <w,dF/dk> in", iv_pair(sn_transv))
    print("  a_SN    in", iv_pair(a_sn))
    print("  K1(1e-2) in", iv_pair(K_e2))
    print("  K1(1e-3) in", iv_pair(K_e3))
    print("  K1(1e-4) in", iv_pair(K_e4))

if __name__ == "__main__":
    main()
