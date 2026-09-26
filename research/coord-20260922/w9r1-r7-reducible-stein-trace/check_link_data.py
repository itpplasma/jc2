"""Linking data of L_inf(C_1 u C_2) for two coprime-type polynomial curves
separated at infinity (C_1 -> [0:1:0], C_2 -> [1:0:0]).
Route A (exact, sympy): lk = #affine intersections = deg_t Res_u(...), and the
resultant is squarefree (transverse, distinct points) for random members.
Route B (numeric, independent): Gauss linking integral of the actual knots
C_i cap S^3_R after an SO(4) rotation and stereographic projection; sign
calibrated on the positive Hopf link {x=0} u {y=0}.
Also prints lk(K_1,{x=0})=r_1, lk(K_1,{y=0})=s_1 (torus-knot position) and
the fibre intersection number Delta = s_1 s_2 - r_1 r_2 on the Heegaard torus.
Run: timeout 120 python3 check_link_data.py"""
import random, sys
import numpy as np
import sympy as sp

rng = random.Random(20260923)
t, u = sp.symbols('t u')

def rpoly(var, deg):
    return var**deg + sum(rng.randint(-3, 3) * var**k for k in range(deg))

def knot(px, py, R, N, swap):
    """points of {(x,y)=(px(t),py(t))} on |x|^2+|y|^2=R^2, ordered by arg t."""
    fx, fy = sp.lambdify(t, px, 'numpy'), sp.lambdify(t, py, 'numpy')
    th = np.linspace(0, 2*np.pi, N, endpoint=False)
    lo, hi = np.full(N, 1e-3), np.full(N, R + 10.0)
    for _ in range(200):
        mid = 0.5*(lo+hi); z = mid*np.exp(1j*th)
        val = np.abs(fx(z))**2 + np.abs(fy(z))**2
        big = val > R**2; hi = np.where(big, mid, hi); lo = np.where(big, lo, mid)
    z = 0.5*(lo+hi)*np.exp(1j*th)
    X, Y = fx(z)*np.ones(N), fy(z)*np.ones(N)
    return np.stack([X, Y], axis=1) / R

def circle(which, N):
    th = np.linspace(0, 2*np.pi, N, endpoint=False); e = np.exp(1j*th)
    return np.stack([e, 0*e], 1) if which == 'x' else np.stack([0*e, e], 1)

ROT = None
def proj(P):
    v = np.stack([P[:,0].real, P[:,0].imag, P[:,1].real, P[:,1].imag], 1) @ ROT.T
    return v[:, :3] / (1 - v[:, 3])[:, None]

def gauss(A, B):
    a, b = proj(A), proj(B)
    da, db = np.roll(a, -1, 0) - a, np.roll(b, -1, 0) - b
    am, bm = a + da/2, b + db/2
    d = am[:, None, :] - bm[None, :, :]
    cr = np.cross(da[:, None, :], db[None, :, :])
    return (np.einsum('ijk,ijk->ij', d, cr) / np.linalg.norm(d, axis=2)**3).sum() / (4*np.pi)

def main():
    global ROT
    M = np.linalg.qr(np.random.default_rng(7).normal(size=(4, 4)))[0]
    if np.linalg.det(M) < 0: M[:, 0] *= -1
    ROT = M
    sgn = np.sign(gauss(circle('y', 3000), circle('x', 3000)))  # positive Hopf link
    ok = True
    for (r1, s1, r2, s2) in [(2, 3, 2, 3), (2, 3, 2, 5), (3, 4, 2, 3), (2, 5, 3, 5)]:
        p1, q1 = rpoly(t, r1), rpoly(t, s1)       # C_1: (x,y)=(p1,q1), y-dominant
        q2, p2 = rpoly(u, s2), rpoly(u, r2)       # C_2: (x,y)=(q2,p2), x-dominant
        res = sp.Poly(sp.resultant(q2 - p1, p2 - q1, u), t)
        sqf = sp.degree(sp.gcd(res.as_expr(), sp.diff(res.as_expr(), t)), t) == 0
        R, N = 3.0e3, 6000
        K1, K2 = knot(p1, q1, R, N, False), knot(q2.subs(u, t), p2.subs(u, t), R, N, True)
        lk12 = sgn*gauss(K1, K2); lkx = sgn*gauss(K1, circle('y', 3000))
        lky = sgn*gauss(K1, circle('x', 3000))
        good = (res.degree() == s1*s2 and abs(lk12 - s1*s2) < 0.05
                and abs(lkx - r1) < 0.05 and abs(lky - s1) < 0.05)
        ok &= good
        print(f"(r1,s1,r2,s2)=({r1},{s1},{r2},{s2}) degRes={res.degree()} sqfree={sqf} "
              f"s1s2={s1*s2} gaussLk12={lk12:.3f} lk(K1,x=0)={lkx:.3f} lk(K1,y=0)={lky:.3f} "
              f"Delta=s1s2-r1r2={s1*s2-r1*r2} {'PASS' if good else 'FAIL'}")
    print('ALL PASS' if ok else 'SOME FAIL'); sys.exit(0 if ok else 1)

main()
