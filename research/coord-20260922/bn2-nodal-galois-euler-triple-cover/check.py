# bn2: Galois type of the lift cubic Phi_F and the Euler identity for X.
# Engine: sympy (exact) + numpy (numerical monodromy). Run: timeout 120 python3 check.py
import random, itertools, sys
import numpy as np
import sympy as sp
from sympy import Rational as R
f, u, T, x, y, a = sp.symbols('f u T x y a')
random.seed(20260923)
PASS = []
def ok(name, cond):
    PASS.append((name, bool(cond))); print(('PASS ' if cond else 'FAIL ') + name)
eta, kap = R(7, 3), R(-5, 2)
def Phi(P, Q):
    return sp.expand(T**3 - (2*eta + 3*P)*T + 2*Q)
cusp = lambda X, Y: (X + 2*eta/3)**3 - Y**2          # Delta = G(fold)
G = lambda A, U: (U**2 + A, U**3 + (eta + R(3, 2)*A)*U)
# A. discriminant identity (symbolic eta)
e = sp.Symbol('e')
d = sp.discriminant(T**3 - (2*e + 3*x)*T + 2*y, T)
ok('A1 disc_T Phi = 108((x+2e/3)^3-y^2)', sp.expand(d - 108*((x + 2*e/3)**3 - y**2)) == 0)
# B. formal h19 pair F0=G(a(f),u): Phi factors (T-u)(T^2+uT-(2u^2+2eta+3a)) identically in a
Pa, Qa = G(a, u)
quad = T**2 + u*T - (2*u**2 + 2*eta + 3*a)
ok('B1 Phi_G(a,u) = (T-u)*quad identically', sp.expand(Phi(Pa, Qa) - (T - u)*quad) == 0)
dq = sp.discriminant(quad, T)
ok('B2 disc(quad) = 9u^2+8eta+12a', sp.expand(dq - (9*u**2 + 8*eta + 12*a)) == 0)
ok('B3 disc(Phi_G) = (9u^2+8eta+12a)(2eta+3a)^2',
   sp.expand(sp.discriminant(Phi(Pa, Qa), T) - dq*(2*eta + 3*a)**2) == 0)
D0 = sp.expand(cusp(u**2, u**3 + eta*u))
ok('B4 D(0,u)=(eta^2/27)(9u^2+8eta), simple roots (L0 meets B at 2 pts)',
   sp.expand(D0 - eta**2/27*(9*u**2 + 8*eta)) == 0)
# formal root a(f): eta a + 3/4 a^2 = kap f, series to order N
N = 7
cs = sp.symbols('c1:%d' % (N + 1)); A = sum(cs[i]*f**(i + 1) for i in range(N))
eqs = sp.Poly(sp.expand(eta*A + R(3, 4)*A**2 - kap*f), f).all_coeffs()[::-1][1:N + 1]
sol = {}
for i in range(N):
    sol[cs[i]] = sp.solve(eqs[i].subs(sol), cs[i])[0]
aser = sp.expand(A.subs(sol))
ok('B5 a(f) series: eta a+3/4 a^2-kap f = O(f^(N+1))',
   all(sp.expand(eta*aser + R(3, 4)*aser**2 - kap*f).coeff(f, i) == 0 for i in range(N + 1)))
# quad disc mod f is 9u^2+8eta, squarefree nonconstant in u => not a square in Q[u][[f]]
ok('B6 formal quad disc mod f is not a square', sp.sqf_list(9*u**2 + 8*eta)[1][0][1] == 1)
# C. polynomial truncations F_k=G(a_k(f),u): reducible 1+2, Galois Z/2, square fold factor, J nonconst
for k in (1, 2, 3):
    ak = sum(aser.coeff(f, i)*f**i for i in range(1, k + 1))
    Pk, Qk = G(ak, u)
    fl = sp.factor_list(Phi(Pk, Qk), T, f, u)[1]
    degs = sorted(sp.Poly(g, T).degree() for g, m in fl)
    Dk = sp.expand(cusp(Pk, Qk))
    sq = [m for g, m in sp.factor_list(Dk, f, u)[1] if m >= 2]
    Jk = sp.expand(sp.diff(Pk, f)*sp.diff(Qk, u) - sp.diff(Pk, u)*sp.diff(Qk, f))
    ok('C%d truncation k=%d: Phi splits %s, D has square factor, J nonconstant' % (k, k, degs),
       degs == [1, 2] and len(sq) >= 1 and sp.Poly(Jk, f, u).total_degree() > 0)
# D. positive control: a Keller automorphism F (J const). Theorem GS mechanism:
#    D=F^*c squarefree (etale pullback of reduced), nonconstant => not square => S3 (Phi irreducible)
p1 = f + R(2, 3)*u**2 - u**3/5
Bq = u + R(3, 7)*p1**2 - p1
Fa = (p1 + Bq/2, Bq)                                       # triangular composite
Ja = sp.expand(sp.diff(Fa[0], f)*sp.diff(Fa[1], u) - sp.diff(Fa[0], u)*sp.diff(Fa[1], f))
Da = sp.expand(cusp(*Fa))
mults = [m for g, m in sp.factor_list(Da, f, u)[1]]
fla = sp.factor_list(Phi(*Fa), T, f, u)[1]
ok('D1 control automorphism: J=%s constant, D squarefree %s, Phi irreducible' % (Ja, mults),
   Ja.is_number and Ja != 0 and all(m == 1 for m in mults)
   and len(fla) == 1 and fla[0][1] == 1 and sp.Poly(fla[0][0], T).degree() == 3)
# E. numerical monodromy on a generic complex line (f,u)=(f0+s v1, u0+s v2), star loops
def monodromy(Pk, Qk, seed):
    rng = np.random.default_rng(seed)
    f0, u0, v1, v2 = rng.normal(size=4) + 1j*rng.normal(size=4)
    s = sp.Symbol('s')
    sub = {f: f0 + s*v1, u: u0 + s*v2}
    Dl = sp.Poly(sp.expand(cusp(Pk, Qk).subs(sub)), s)
    br = np.roots([complex(c) for c in Dl.all_coeffs()])
    cf = [sp.lambdify(s, sp.expand(c.subs(sub)), 'numpy')
          for c in (-(2*eta + 3*Pk), 2*Qk)]
    roots = lambda sv: np.roots([1, 0, cf[0](sv), cf[1](sv)])
    base = 0.0 + 0.0j
    def track(path):
        cur = roots(path[0])
        for sv in path[1:]:
            nxt = roots(sv)
            perm = min(itertools.permutations(range(3)),
                       key=lambda p: sum(abs(cur[i] - nxt[p[i]]) for i in range(3)))
            cur = nxt[list(perm)]
        return cur
    gens = []
    r0 = roots(base)
    for b in br:
        rad = 0.3*min([abs(b - c) for c in br if c != b] + [1.0])
        d = (b - base)/abs(b - base); st = b - rad*d
        seg = np.linspace(base, st, 4000)
        circ = b - rad*d*np.exp(2j*np.pi*np.linspace(0, 1, 4000))
        path = np.concatenate([seg, circ, seg[::-1]])
        end = track(path)
        gens.append(tuple(int(np.argmin(abs(end - r0[i])) ) for i in range(3)))
    grp = {(0, 1, 2)}
    while True:
        new = {tuple(g[h[i]] for i in range(3)) for g in grp for h in gens} | grp
        if new == grp: break
        grp = new
    return len(br), gens, grp
nb, gens, grp = monodromy(*Fa, 1)
ok('E1 control automorphism: %d branch pts, monodromy group order %d (S3)' % (nb, len(grp)),
   len(grp) == 6)
ak2 = sum(aser.coeff(f, i)*f**i for i in range(1, 3))
nb, gens, grp = monodromy(*G(ak2, u), 2)
fixed = [i for i in range(3) if all(g[i] == i for g in grp)]
ok('E2 truncation k=2: %d branch pts, monodromy order %d, fixed sheet %s (S2, 1+2)' % (nb, len(grp), fixed),
   len(grp) == 2 and len(fixed) == 1)
# F. Euler identity for X on the model M_d + cuspidal cubic Delta meeting Gamma=pi(Z1) in k pts
dd, kk = sp.symbols('d k')
rh = 3 - (dd - 2*kk) - dd                   # chi(X)=3-chi(B)-c, chi(B)=d-2k, c=d
strata = [(3*dd, kk - 1), (3*(dd - 2), -kk), (3*1, 1), (2*dd, -kk), (1*dd, 1), (2*(dd - 2), kk)]
integ = sum(v*c for v, c in strata)          # int #F^-1 #G^-1 dchi over target strata
ok('F1 M_d: RH over source = etale count over A^2_(a,u): chi(X)=%s' % sp.expand(rh),
   sp.expand(rh - integ) == 0)
chiG = 1                                     # Gamma=pi(Z1) ~ A^1; strata: A^2-Gamma, Gamma-pt, pi(x*)
ok('F2 M_d source Euler check int #F^-1 dchi = 1',
   sp.expand(dd*(1 - chiG) + (dd - 2)*(chiG - 1) + 1*1) == 1)
print('SUMMARY %d/%d PASS' % (sum(c for _, c in PASS), len(PASS)))
sys.exit(0 if all(c for _, c in PASS) else 1)
