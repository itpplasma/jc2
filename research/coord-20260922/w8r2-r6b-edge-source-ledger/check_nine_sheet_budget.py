"""(B) ledger on the nine-sheet control, with an independent delta count.
Oracle 1: formula g(J)=m*g0+(m-1)(a-1)/2 (cable genus) = c_inf/2.
Oracle 2: off-diagonal resultant of the explicit parametrization over GF(P):
  number of distinct roots t of Res_s(P(s,t),Q(s,t)) = 2*#(double points),
  and total degree = 2*delta_total when every double point is a transverse node.
Oracle 3: gcd(p',q')=1 (no singular branch) => G0 gives E=0."""
import sympy as sp
t, s = sp.symbols('t s')
p = t**12 + t**7
q = t**16 + sp.Rational(4,3)*t**11 + sp.Rational(2,9)*t**6 - sp.Rational(4,81)*t
# action data (nine-sheet control s.3, s.6): mu = sum_j D_j, one missing orbit index e
mu, e, D = 9, 2, [9]
assert mu == sum(D)
m, r, s_, a = 4, 3, 4, 23
g0 = (r-1)*(s_-1)//2
gJ = m*g0 + (m-1)*(a-1)//2
cinf = m*(r-1)*(s_-1) + (m-1)*(a-1)
assert 2*gJ == cinf == 90
E_needed = mu - 1 - e          # budget (B), one prime, residue degree one
print("E needed by (B):", E_needed)
dp, dq = sp.diff(p, t), sp.diff(q, t)
g = sp.gcd(sp.Poly(dp, t), sp.Poly(dq, t))
print("gcd(p',q') degree:", g.degree())
assert g.degree() == 0   # all finite branches smooth -> E = 0 (G0)
# oracle 2 over GF(P)
P = 1000003
Pst = sp.Poly(sp.cancel((p - p.subs(t, s))/(t - s)), s, t, modulus=P)
q81 = sp.expand(81*q)  # scaling q is a target automorphism
Qst = sp.Poly(sp.cancel((q81 - q81.subs(t, s))/(t - s)), s, t, modulus=P)
R = sp.Poly(sp.resultant(Pst, Qst, s).as_expr(), t, modulus=P)
sqf = sp.Poly(sp.gcd(R, R.diff(t)), t, modulus=P)
print("deg Res:", R.degree(), " deg gcd(R,R'):", sqf.degree())
print("E actual (all branches smooth):", 0, " -> (B) residual", E_needed - 0)
# upper bound for ANY curve with this end: E <= (e-1)*sum(n_b-1) <= (e-1)*delta_total
print("counting bound (e-1)*g(J):", (e-1)*gJ, " E_needed fits:", E_needed <= (e-1)*gJ)
