#!/usr/bin/env python3
"""Independent numeric oracle for the chart framing identity

    n_fr = lk(K_cap, K'_cap) = -N_c + w(beta),   w(beta) = sum_{k=1}^{q-1} M_{0k},

where K_cap is the normal circle of M at a finite point c_0 (chart
x = u^{-q}, y = u^{N_c}(c - beta(1/u))), K'_cap is the normal circle at a
second point c_1 (the push-off along M in the trivialised normal bundle,
i.e. the surgery slope m_M), and M_{0k} is the top t-exponent (t = 1/u) of
Y(t) - Y(zeta^k t).

The oracle does NOT use the winding formula.  It places both curves on the
polydisc boundary face {|x| = R}, radially projects to the round S^3 in C^2
(the polydisc boundary is star-shaped, so the projection is injective),
stereographically projects to R^3 from a point far from both curves, and
evaluates the Gauss linking integral numerically.  Predictions from the
closed formula are printed next to the numeric value.  A mirror mutation
(y -> conj(y), which reverses the orientation of C^2) must flip the sign.
"""
import sys
import numpy as np

def curve(q, Nc, beta, c, eps, theta):
    """K(theta) in C^2 for the chart (q, Nc, beta), point c on M, radius eps."""
    u = eps * np.exp(1j * theta)
    x = u ** (-q)
    y = c * u ** Nc
    for k, b in beta.items():
        y = y - b * u ** (Nc - k)
    return x, y

def to_R3(x, y, mirror=False):
    if mirror:
        y = np.conj(y)
    v = np.stack([x.real, x.imag, y.real, y.imag], axis=1)
    v = v / np.linalg.norm(v, axis=1)[:, None]            # radial projection to S^3
    # stereographic projection from the generic unit point p (far from all curves used)
    p = np.array([0.0, 0.28, 0.96, 0.0]); p = p / np.linalg.norm(p)
    e1 = np.array([1.0, 0.0, 0.0, 0.0]); e1 -= p * (p @ e1); e1 /= np.linalg.norm(e1)
    e2 = np.array([0.0, 1.0, 0.0, 0.0]); e2 -= p * (p @ e2) + e1 * (e1 @ e2); e2 /= np.linalg.norm(e2)
    e3 = np.array([0.0, 0.0, 0.0, 1.0]); e3 -= p * (p @ e3) + e1 * (e1 @ e3) + e2 * (e2 @ e3); e3 /= np.linalg.norm(e3)
    denom = 1.0 - v @ p
    return np.stack([v @ e1, v @ e2, v @ e3], axis=1) / denom[:, None]

def gauss_lk(P, Q):
    dP = np.roll(P, -1, axis=0) - P
    dQ = np.roll(Q, -1, axis=0) - Q
    Pm = P + 0.5 * dP
    Qm = Q + 0.5 * dQ
    total = 0.0
    B = 400
    for i in range(0, len(Pm), B):
        r = Pm[i:i + B, None, :] - Qm[None, :, :]
        cr = np.cross(dP[i:i + B, None, :], dQ[None, :, :])
        num = np.einsum('ijk,ijk->ij', r, cr)
        den = np.linalg.norm(r, axis=2) ** 3
        total += np.sum(num / den)
    return total / (4 * np.pi)

def top_exponent_diff(q, Nc, beta, k):
    """top t-exponent of Y(t) - Y(zeta^k t), Y(t) = sum a_j t^j, j = k' - Nc."""
    zeta = np.exp(2j * np.pi * k / q)
    exps = sorted({kk - Nc for kk in beta}, reverse=True)
    for j in exps:
        b = beta[j + Nc]
        if abs(b * (1 - zeta ** j)) > 1e-12:
            return j
    return None  # strands coincide: chart not separated

def predicted(q, Nc, beta):
    w = sum(top_exponent_diff(q, Nc, beta, k) for k in range(1, q))
    return -Nc + w, w

CASES = [
    # (q, Nc, beta, label, expected extra info)
    (1, 6, {3: -1.0}, "Y_3 torsor control (q=1, e=5): expect -2k=-6"),
    (2, 3, {2: 1.0}, "D_2 chart (2,3,w^2): expect -4 (= -|det G_B|)"),
    (3, 4, {3: 1.0}, "D_3 chart (3,4,w^3): expect -6"),
    (2, 5, {2: 1.0}, "(2,5,w^2): K_cap=T(2,-3), e=3: expect -8"),
    (3, 4, {2: 1.0}, "(3,4,w^2): K_cap=T(3,-2), e=1: expect -8"),
    (3, 5, {1: 1.0}, "(3,5,w): K_cap=T(3,-4), e=2: expect -13"),
    (2, 3, {1: 1.0, 4: 1.0}, "(2,3,w+w^4) reviewer witness: y has a pole, expect -2"),
]

def hopf_sign(theta):
    """Orientation calibration: the Hopf link of the complex axes {y=0},{x=0}
    has lk = +1 in S^3 = boundary of B^4 with the complex orientation (the two
    complex lines meet once positively).  Returns the sign that converts the
    raw Gauss integral of this chart to the complex orientation."""
    x1 = np.exp(1j * theta); y1 = 0 * theta + 0j
    x2 = 0 * theta + 0j; y2 = np.exp(1j * theta)
    raw = gauss_lk(to_R3(x1, y1), to_R3(x2, y2))
    return float(np.sign(raw)), raw

def main():
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
    eps = 0.55
    theta = np.linspace(0, 2 * np.pi, N, endpoint=False)
    sgn, raw = hopf_sign(theta)
    print(f"Hopf calibration: raw Gauss integral of the complex-axes Hopf link = {raw:+.5f}; "
          f"all values below are multiplied by {sgn:+.0f} to report the complex orientation")
    x1 = np.exp(1j * theta)
    rot3 = sgn * gauss_lk(to_R3(x1, 0 * theta + 0j), to_R3(x1, 0.3 * np.exp(3j * theta)))
    print(f"rotation calibration: (e^it,0) vs (e^it,0.3e^3it) -> lk = {rot3:+.4f} (expect +3)")
    ok = abs(rot3 - 3) < 0.05
    for q, Nc, beta, label in CASES:
        n_pred, w = predicted(q, Nc, beta)
        x0, y0 = curve(q, Nc, beta, 0.0, eps, theta)
        x1, y1 = curve(q, Nc, beta, 1.0, eps, theta)
        # separation check on the polydisc face (both on |x| = eps^-q)
        dmin = np.min(np.abs(y0[:, None] - y1[None, :]) + np.abs(x0[:, None] - x1[None, :]))
        lk = sgn * gauss_lk(to_R3(x0, y0), to_R3(x1, y1))
        lk_m = sgn * gauss_lk(to_R3(x0, y0, True), to_R3(x1, y1, True))
        good = abs(lk - n_pred) < 0.05 and abs(lk_m + n_pred) < 0.05
        ok &= good
        print(f"{label}\n   q={q} Nc={Nc} beta={beta} w(beta)={w} predicted n={n_pred}"
              f"  numeric lk={lk:+.4f}  mirror lk={lk_m:+.4f}  min-sep={dmin:.3g}  "
              f"{'PASS' if good else 'FAIL'}")
    print("ALL PASS" if ok else "SOME FAIL")

if __name__ == "__main__":
    main()
