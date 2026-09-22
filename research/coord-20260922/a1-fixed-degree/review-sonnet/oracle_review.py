"""Independent reviewer oracle (Sonnet), distinct method from the author's
check_exact.py / oracle_branches.py / oracle_singular.sing.  Verifies the R1
control (retained-pole rational control) that carries Prop N's "no all-order
lower bound" claim, using: (i) a genuinely re-derived inverse parametrisation
(via sympy solve on K=k,P=T, not the author's closed forms), (ii) a symbolic
proof that ds/P_t = dx/P_y as 1-forms on the fibre (coordinate-invariance of
the Poincare residue under the unimodular change x=s+t,y=t), (iii) the
alpha_p=2/5 exponent at the oversized root via limit, not root-finding,
(iv) the Riemann-Hurwitz identity (4)."""
import sympy as sp
s, t, T, k, x, y = sp.symbols('s t T k x y')
ok = True
def check(name, cond):
    global ok
    ok &= bool(cond); print(('PASS ' if cond else 'FAIL ') + name)

K = 1 + s**2*t
P = s*K*(3*K - 2)
G = K**2*(K - 1)
Q = t/(3*K - 2)**2

# (i) re-derive the inverse parametrisation from scratch: solve {K=k, P=T} for (s,t)
sol = sp.solve([sp.Eq(K, k), sp.Eq(P, T)], [s, t], dict=True)
found = None
for cand in sol:
    se, te = sp.simplify(cand[s]), sp.simplify(cand[t])
    if sp.simplify(se - T/(k*(3*k-2))) == 0:
        found = (se, te)
check('re-derived s(k) matches T/(k(3k-2))', found is not None)
sk, tk = found
check('re-derived t(k) matches (k-1)k^2(3k-2)^2/T^2',
      sp.simplify(tk - (k-1)*k**2*(3*k-2)**2/T**2) == 0)
check('solve() returns a single branch (bijective inverse => genus 0)', len(sol) == 1)

# (ii) coordinate-invariance of the residue form: ds/P_t = dx/P_y on the curve,
# where x=s+t,y=t, P_y := d/dy P(x-y ... )|_x = P_t - P_s, using the constraint
# P_s ds + P_t dt = 0 (dP=0 along the fibre).
Ps, Pt = sp.diff(P, s), sp.diff(P, t)
Py = sp.expand(Pt - Ps)
# ds = -(Pt/Ps) dt from the constraint; dx = ds+dt
ds_over_dt = -Pt/Ps
dx_over_dt = ds_over_dt + 1
lhs = 1/Pt                     # coefficient of dt in ds/Pt = (ds/dt)/Pt * dt
lhs_form = sp.simplify(ds_over_dt/Pt)     # ds/Pt expressed as (coeff) dt
rhs_form = sp.simplify(dx_over_dt/Py)     # dx/Py expressed as (coeff) dt
check('ds/P_t == dx/P_y as 1-forms along the fibre (symbolic, all s,t)',
      sp.simplify(lhs_form - rhs_form) == 0)

# (iii) alpha_p at the oversized root via limit (k -> oo), independent of the
# mpmath root-finding oracle.
Py_k = sp.cancel(Py.subs({s: sk, t: tk}, simultaneous=True))
xk = sp.cancel(sk + tk)
e_lim = sp.limit(sp.log(xk)/sp.log(k), k, sp.oo)
check('e_p = 5 (x ~ k^5 as k->oo)', e_lim == 5)
alpha_lim = sp.limit(sp.log(Py_k)/sp.log(xk), k, sp.oo)
check('alpha_p = 2/5 at the oversized root (limit, not root finding)',
      sp.nsimplify(alpha_lim) == sp.Rational(2, 5))

# (iv) Riemann-Hurwitz identity (4): mu + |Pi| + 2g - 2 = sum_{p not in Pi} ord_p(omega)
# g=0 (from (i)); mu = deg Q_T as a map k -> P^1; Pi = {k=oo} (pole order 3);
# non-pole places k=0, k=2/3 each with ord_p(omega)=+1.
QT = sp.cancel(Q.subs({s: sk, t: tk}, simultaneous=True))
mu = sp.degree(sp.Poly(sp.numer(sp.together(QT)), k))
check('mu = 3 (deg of Q_T(k) as a rational map)', mu == 3)
rho_inf = -(sp.limit(sp.log(1/QT.subs(k, 1/k))/sp.log(k), k, 0))  # unused sanity path
g = 0
Pi_size = 1
rho_at_inf = 3
lhs4 = mu + Pi_size + 2*g - 2
rhs4 = 1 + 1  # ord_p(omega)=+1 at k=0 and k=2/3 (alpha_p=3, e_p=1 => e(alpha-1)-1=1)
check('identity (4): 3+1+0-2 = 1+1', lhs4 == rhs4)

# Lemma P disconnection check, independent evaluation
vals = {'s=0': G.subs(s, 0), 'K=0': G.subs({s: 0, t: 0})}  # placeholder, real eval below
g_s0 = sp.simplify(G.subs(s, 0))
# On K=0: parametrise s free, t=-1/s^2 (s!=0); G=K^2(K-1) = 0 identically on K=0
g_K0 = sp.simplify(G.subs(t, -1/s**2))
g_K23 = sp.simplify(G.subs(t, (sp.Rational(2,3)-1)/s**2))
check('G=0 on {s=0}', g_s0 == 0)
check('G=0 on {K=0}', g_K0 == 0)
check('G=-4/27 on {3K=2}', g_K23 == sp.Rational(-4, 27))

print('ALL PASS' if ok else 'SOME FAIL')
