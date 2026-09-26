"""Fresh reviewer oracle for w9r2 lens match (does not import the author's script).
(1) Orientation of T = d(V_c/Z_g) inside dN = L_1, from a numpy 4x4 determinant with the
    outward normal of V_c = {|c|<=|u|} taken as the GRADIENT of |c|^2-|u|^2 (not d_t).
    dW_X orientation = reverse. Then x mod g by explicit lattice search (K' reoriented so y=g>0,
    m_M left with its complex orientation), compared with -e mod g.
(2) Survivor enumeration from the ORIGINAL forms: E2 rs*x = mu*c (c=-A), det(m_M,h)=x d - g c = +1,
    Euler relation (3.2) with Fractions, Lemma C tau(T(g,x)) inequality n+(e-1)<=2tau,
    B3, lens test via (1)'s lattice function, and the multibranch count mu >= n_z + b_z*e with b_z>=2.
"""
import numpy as np
from fractions import Fraction as Fr
from math import gcd

def emb(tu, tc, t=np.pi/4):   # (Re u, Im u, Re c, Im c), u = cos t e^{i tu}, c = sin t e^{i tc}
    return np.array([np.cos(t)*np.cos(tu), np.cos(t)*np.sin(tu), np.sin(t)*np.cos(tc), np.sin(t)*np.sin(tc)])

def orient_sign_L1(tu=0.37, tc=2.11, h=1e-6):
    """sign of the (theta_u, theta_c) frame on T with T oriented as boundary of V_c inside
    S^3 = boundary of B^4 (complex orientation, outward normals first)."""
    p = emb(tu, tc)
    n = p.copy()                                   # outward normal of B^4
    grad = np.array([-2*p[0], -2*p[1], 2*p[2], 2*p[3]])   # grad(|c|^2-|u|^2): outward from V_c
    nu = grad - grad.dot(n)*n                      # tangent to S^3
    Tu = (emb(tu+h, tc)-emb(tu-h, tc))/(2*h)
    Tc = (emb(tu, tc+h)-emb(tu, tc-h))/(2*h)
    return np.sign(np.linalg.det(np.array([n, nu, Tu, Tc])))

SIG = orient_sign_L1()
# consistency at other points
assert all(orient_sign_L1(a, b) == SIG for a, b in [(0.1, 0.2), (3.0, 5.0), (4.4, 1.2)])

def inter(u, v, g, sign):   # intersection on R^2/L, L of covolume 1/g, coords (theta_u, theta_c)
    return sign * g * (u[0]*v[1]-u[1]*v[0])

def x_mod_g(g, e):
    sgnX = -SIG                                    # P_M inside dW_X carries -dN orientation
    a = (Fr(1, g), Fr(-e, g)); b = (Fr(0), Fr(1))
    mM = (Fr(1), Fr(0)); beta = b
    lam = None
    for i in range(-2, 3):
        for j in range(-2, 3):
            v = (i*a[0]+j*b[0], i*a[1]+j*b[1])
            if inter(beta, v, g, sgnX) == 1:
                lam = v; break
        if lam: break
    # solve mM = x beta + y lam
    det = beta[0]*lam[1]-beta[1]*lam[0]
    x = (mM[0]*lam[1]-mM[1]*lam[0])/det; y = (beta[0]*mM[1]-beta[1]*mM[0])/det
    assert x.denominator == 1 and y.denominator == 1 and abs(y) == g
    if y < 0: x, y = -x, -y                        # reorient K' (beta, lam jointly)
    return int(x) % g

print("orientation sign of (th_u,th_c) on dV_c in L_1:", SIG)
bad = [(g, e) for g in range(2, 40) for e in range(1, 4*g) if gcd(g, e) == 1 and x_mod_g(g, e) != (-e) % g]
print("(1) x == -e mod g checked on", sum(1 for g in range(2, 40) for e in range(1, 4*g) if gcd(g, e) == 1),
      "pairs; failures:", len(bad))

# ---------- (2) enumeration from original forms ----------
LENS = {}
def lens_ok(g, e):
    if (g, e) not in LENS: LENS[(g, e)] = x_mod_g(g, e)
    return LENS[(g, e)]
rows = []
for g in range(2, 9):
    for A in range(1, 8):
        c = -A
        for x in range(-(g*A), 0):                     # x<0 branch
            num = 1 + g*c                              # x d - g c = 1  ->  x d = 1 + g c
            if num % x: continue
            d = num // x
            if d < 1 or gcd(abs(c), d) != 1: continue
            for r in range(2, 60):
                for s in range(r+1, 60):
                    if gcd(r, s) != 1: continue
                    if A > 1 and r % A and s % A: continue
                    mu = Fr(r*s*x, c)                  # E2: rs x = mu c
                    if mu.denominator != 1: continue
                    t = 1 if A > 1 else 0
                    e = mu*(Fr(1, r)+Fr(1, s)) - 1 + t - (Fr(1, A) if t else 0)   # (3.2)
                    if e.denominator != 1 or e < 1 or e > mu: continue
                    e = int(e); mu = int(mu)
                    n = g*x; tau2 = -(g-1)*(abs(x)-1)          # 2 tau(T(g,x)), x<0
                    if n + (e-1) > tau2: continue              # Lemma C
                    rows.append((A, g, d, abs(x), r, s, e, mu))
rows.sort()
print("(2) Lemma-C survivors:", len(rows), " D=1:", sum(1 for z in rows if z[2] == 1))
b3 = [z for z in rows if gcd(z[1], z[6]) == 1 and z[1] <= z[6]-1]
print("    after B3:", len(b3))
lo = [z for z in b3 if lens_ok(z[1], z[6]) == (-z[3]) % z[1]]
print("    after oriented core-fixed lens (lattice fn):", len(lo))
lu = [z for z in b3 if any((-z[3]) % z[1] == (sg*pow(z[6], ex, z[1])) % z[1] for sg in (1, -1) for ex in (1, -1))]
print("    after unoriented lens:", len(lu))
fin = [z for z in lo if z[7] >= 2*z[6]]
print("    after mu>=2e:", len(fin), " unoriented:", sum(1 for z in lu if z[7] >= 2*z[6]),
      " B3 only:", sum(1 for z in b3 if z[7] >= 2*z[6]))
print("    |x| values in lens survivors:", sorted({z[3] for z in lo}),
      " e==g+|x| for all with |x|<=g:", all(z[6] == z[1]+z[3] for z in lo if z[3] <= z[1]))
print("    identity |x|(r+s-A-D)==2 on lens survivors:", all(z[3]*(z[4]+z[5]-z[0]-z[2]) == 2 for z in lo))
print("    r=2 among fin:", sum(1 for z in fin if z[4] == 2))
fin.sort(key=lambda z: (z[7], z))
print("    first by mu:", fin[:4])
print("    flagship (1,3,2,1,2,3,4,6) in rows/lo/fin:", *[(1, 3, 2, 1, 2, 3, 4, 6) in L for L in (rows, lo, fin)])
