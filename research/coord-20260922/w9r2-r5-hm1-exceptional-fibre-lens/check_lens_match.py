"""w9r2 R5(ii) hM=1, t<=1, D>=2: lens-type match of L_1 = P_M(m_M) with the B2 link.

Independent code path (does not import w9r1's check_cable_tau.py).
(1) Orientation oracle: numeric sign of the frame (d_t, d_th_u, d_th_c) on S^3 = dB^4 (complex
    orientation, outward normal first), and numeric Gauss linking number of the two Hopf circles,
    with the stereographic projection's orientation sign computed from its Jacobian.
(2) Lattice oracle: for the Z_g action (u,c)->(eps u, eps^-e c) compute x mod g, where
    m_M = x beta + g lambda', beta.lambda' = +1 on T oriented as dP_M inside dW_X = -L_1.
    Cross-check against the plumbing route: link(1/g(1,-e)) = S^3_{g/e}(U) and
    -L_1 = S^3_{g/x}(U), oriented lens classification q' = q^{+-1}.
(3) Survivor enumeration for t<=1 (loops over r,s,|x|,g; derives A from RH, D from E1),
    matched against w9r1's count 672, then filtered by B3 (gcd(g,e)=1, g<=e-1) and the lens test.
"""
import math, random, sys
from math import gcd

ok = True
# ---------- (1) orientation oracle ----------
def det4(M):
    import itertools
    s = 0.0
    for p in itertools.permutations(range(4)):
        sg = 1
        for i in range(4):
            for j in range(i+1, 4):
                if p[i] > p[j]: sg = -sg
        pr = 1.0
        for i in range(4): pr *= M[i][p[i]]
        s += sg*pr
    return s

def pt(t, a, b):  # (Re u, Im u, Re c, Im c), complex orientation = (x1,y1,x2,y2)
    return [math.cos(t)*math.cos(a), math.cos(t)*math.sin(a), math.sin(t)*math.cos(b), math.sin(t)*math.sin(b)]

def dnum(f, h=1e-6):
    return [(f(h)[k]-f(-h)[k])/(2*h) for k in range(4)]

t0, a0, b0 = math.pi/4, 0.7, 1.9
n = pt(t0, a0, b0)
dt = dnum(lambda h: pt(t0+h, a0, b0)); da = dnum(lambda h: pt(t0, a0+h, b0)); db = dnum(lambda h: pt(t0, a0, b0+h))
s_frame = det4([n, dt, da, db])
print("(1a) sign det(n, d_t, d_th_u, d_th_c) =", round(s_frame, 6), "(expect -1: (d_t,d_th_c,d_th_u) positive on S^3)")
ok &= s_frame < 0
# V_c = {|u|>=|c|} = {t<=pi/4}: outward normal +d_t, so (d_th_c, d_th_u) is positive on T = dV_c,
# i.e. theta_c-loop . theta_u-loop = +1 on dV_c.

def stereo(p):  # from (0,0,0,1)
    return [p[k]/(1-p[3]) for k in range(3)]

def gauss_lk(c1, c2, N=600):
    P = [c1(2*math.pi*i/N) for i in range(N)]; Q = [c2(2*math.pi*j/N) for j in range(N)]
    dP = [[P[(i+1) % N][k]-P[i][k] for k in range(3)] for i in range(N)]
    dQ = [[Q[(j+1) % N][k]-Q[j][k] for k in range(3)] for j in range(N)]
    tot = 0.0
    for i in range(N):
        pi_ = [P[i][k]+dP[i][k]/2 for k in range(3)]
        for j in range(N):
            qj = [Q[j][k]+dQ[j][k]/2 for k in range(3)]
            r = [pi_[k]-qj[k] for k in range(3)]
            rn = math.sqrt(sum(v*v for v in r))**3
            cr = [dP[i][1]*dQ[j][2]-dP[i][2]*dQ[j][1], dP[i][2]*dQ[j][0]-dP[i][0]*dQ[j][2], dP[i][0]*dQ[j][1]-dP[i][1]*dQ[j][0]]
            tot += sum(r[k]*cr[k] for k in range(3))/rn
    return tot/(4*math.pi)

# orientation sign of stereographic projection on S^3 (frame n-first) at a generic point
q = pt(0.5, 0.3, 1.1)
fr = [dnum(lambda h: pt(0.5+h, 0.3, 1.1)), dnum(lambda h: pt(0.5, 0.3+h, 1.1)), dnum(lambda h: pt(0.5, 0.3, 1.1+h))]
s_S3 = 1 if det4([q]+fr) > 0 else -1           # sign of this frame in S^3 orientation
img = [[(stereo([q[k]+1e-6*f[k] for k in range(4)])[m]-stereo([q[k]-1e-6*f[k] for k in range(4)])[m])/2e-6 for m in range(3)] for f in fr]
d3 = img[0][0]*(img[1][1]*img[2][2]-img[1][2]*img[2][1])-img[0][1]*(img[1][0]*img[2][2]-img[1][2]*img[2][0])+img[0][2]*(img[1][0]*img[2][1]-img[1][1]*img[2][0])
s_proj = s_S3*(1 if d3 > 0 else -1)
Cc = lambda th: stereo(pt(0.0, th, 0.0))          # {c=0}, oriented by theta_u
mu_c = lambda th: stereo(pt(0.25, 0.4, th))       # theta_c-loop near C_c (meridian candidate)
lk = s_proj*gauss_lk(mu_c, Cc)
print("(1b) lk_{S^3}(theta_c-loop, {c=0} by theta_u) =", round(lk, 3), "(expect +1: positive Hopf link)")
ok &= abs(lk-1) < 0.05
# => (mu,lambda)=(theta_c,theta_u) for C_c and mu.lambda=+1 on dN(C_c): the standard knot convention
#    used by w8r3/w9r1 (beta.lambda'=+1, lk(beta,K')=+1) agrees with outward-normal-first orientation.

# ---------- (2) lattice oracle for x mod g ----------
from fractions import Fraction as Fr
def x_mod_g_lattice(g, e):
    # classes in (theta_u, theta_c) units; quotient lattice L = Z^2 + Z(1/g,-e/g); covolume 1/g.
    a = (Fr(1, g), Fr(-e, g)); b = (Fr(0), Fr(1))
    # intersection on T' = d(V_c/Z_g) in the COMPLEX (L_1) orientation: u.v = -g*det(u,v)  [from (1a)]
    inter_L1 = lambda u, v: -g*(u[0]*v[1]-u[1]*v[0])
    inter_WX = lambda u, v: -inter_L1(u, v)       # P_M inside dW_X carries the opposite orientation
    beta = b                                       # meridian of P_M = V_c/Z_g
    mM = (Fr(1), Fr(0))                            # meridian of N(K_1) = V_u/Z_g (theta_u-loop)
    for k in range(-3, 4):
        for sa in (1, -1):
            lam = (sa*a[0]+k*b[0], sa*a[1]+k*b[1])
            if inter_WX(beta, lam) != 1: continue
            # solve m = X beta + Y lam
            Y = mM[0]/lam[0]; X = (mM[1]-Y*lam[1])/beta[1]
            if Y < 0: X, Y = -X, -Y                  # orient so y=g>0
            assert Y == g and X.denominator == 1
            return int(X) % g
    raise RuntimeError

def inv(a, m): return pow(a % m, -1, m)
def oriented_lens_eq(p, q1, q2):  # S^3_{p/q1}(U) ~= S^3_{p/q2}(U) orientation-preservingly
    q1 %= p; q2 %= p
    return q2 == q1 or q2 == inv(q1, p)

bad = 0; cnt = 0
for g in range(2, 40):
    for e in range(g+1, 3*g+3):
        if gcd(g, e) != 1: continue
        cnt += 1
        xm = x_mod_g_lattice(g, e)
        if xm != (-e) % g: bad += 1
        # plumbing route: link(1/g(1,-e)) = S^3_{-g/(-e)}(U) = S^3_{g/e}(U); lattice: L_1 = -S^3_{g/x}(U) = S^3_{g/(-x)}(U)
        if not oriented_lens_eq(g, e, -xm): bad += 1
print("(2) lattice x mod g == -e mod g and plumbing oriented match, cases:", cnt, "failures:", bad)
ok &= bad == 0

# ---------- (3) t<=1 survivor enumeration (own loop order) ----------
# Data: V_0 solid torus with <=1 cone order A (A=1: t=0); K' exceptional of order D in S^3.
# E1 + sign lemma: |x| D = g A - 1 (x<0).  E2: mu = r s |x| / A.  RH (3.2): |x|(r+s) = e A + 1.
# Cone divisibility: A | r or A | s (A>1).  Lemma C: e <= g + |x|.  1 <= e <= mu.
# Window identical to w9r1 part 4: A<=7, 2<=g<=8, 2<=r<s<60, gcd(r,s)=1.
surv = []
for r in range(2, 60):
    for s in range(r+1, 60):
        if gcd(r, s) != 1: continue
        for ax in range(1, 60):
            N = ax*(r+s) - 1                     # = e*A
            for A in range(1, 8):
                if N % A: continue
                if A > 1 and r % A and s % A: continue
                e = N//A
                if (r*s*ax) % A: continue
                mu = r*s*ax//A
                if not (1 <= e <= mu): continue
                for g in range(2, 9):
                    if (g*A-1) % ax: continue
                    D = (g*A-1)//ax
                    if D < 1: continue
                    if e <= g + ax:
                        surv.append((A, g, D, ax, r, s, e, mu))
surv.sort()
nD1 = sum(1 for z in surv if z[2] == 1)
print("(3) t<=1 Lemma-C survivors:", len(surv), "(w9r1 reports 672), with D=1:", nD1)
ok &= len(surv) == 672 and nD1 == 0
b3 = [z for z in surv if gcd(z[1], z[6]) == 1 and z[1] <= z[6]-1]
lens_or = [z for z in b3 if (z[6] - z[3]) % z[1] == 0]          # x == -e mod g  <=>  e == |x| mod g
def unor(z):
    A, g, D, ax, r, s, e, mu = z
    xm = (-ax) % g
    return any((xm - t) % g == 0 for t in (e, -e, inv(e, g), -inv(e, g)))
lens_un = [z for z in b3 if unor(z)]
print("    after B3 (gcd(g,e)=1, g<=e-1):", len(b3))
print("    after oriented core-refined lens test e == |x| (mod g):", len(lens_or))
print("    after unoriented lens test x == +-e^{+-1} (mod g):", len(lens_un))
print("    fails B3 only by g>e-1:", sum(1 for z in surv if gcd(z[1], z[6]) == 1 and z[1] > z[6]-1),
      " by gcd(g,e)>1:", sum(1 for z in surv if gcd(z[1], z[6]) > 1))
from collections import Counter
print("    lens_or by (A,|x|):", sorted(Counter((z[0], z[3]) for z in lens_or).items()))
print("    first oriented survivors:", lens_or[:10])
print("    d=mu-e distribution:", sorted(Counter(z[7]-z[6] for z in lens_or).items())[:12])

# ---------- (4) Sigma + NODE_FREE filter ----------
# Sigma (gluing-two-branch): sum_z Delta_z = d-1, Delta_z = mu - n_z - b_z e >= 0, d = mu - e.
# C must have a multibranch point (else C unibranch => excluded, R1_NODE_FREE_EXCLUSION, IPWS);
# b_z >= 2 and Delta_z >= 0 force mu >= 2e.
lemC_tight = all(z[6] == z[1] + z[3] for z in lens_or if z[3] <= z[1])
print("(4) oriented-lens survivors with |x|<=g all have e = g+|x| (Lemma C tight):", lemC_tight)
ok &= lemC_tight
fin = [z for z in lens_or if z[7] >= 2*z[6]]
fin_un = [z for z in lens_un if z[7] >= 2*z[6]]
print("    after mu >= 2e (oriented lens):", len(fin), " (unoriented lens):", len(fin_un),
      " (no lens test, B3 only):", sum(1 for z in b3 if z[7] >= 2*z[6]))
print("    killed by mu>=2e with r=2:", sum(1 for z in lens_or if z[7] < 2*z[6] and z[4] == 2))
fin.sort(key=lambda z: (z[7], z))
print("    survivors (A,g,D,|x|,r,s,e,mu) sorted by mu:", fin[:12])
print("    flagship (1,3,2,1,2,3,4,6) in fin:", (1, 3, 2, 1, 2, 3, 4, 6) in fin)
print("ALL OK" if ok else "FAIL")
sys.exit(0 if ok else 1)
