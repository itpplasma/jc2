# bb1-r6c: exact data of the rigid deepest (4,10) member with two bad points.
from sage.all import *
R = PolynomialRing(QQ,'t'); t = R.gen()
p = t**4 + 4*t
# independent construction of Pol(w^j), w = p^(1/2) as Laurent series at infinity
L = LaurentSeriesRing(QQ,'u', default_prec=40); u = L.gen()   # u = 1/t
w = (u**-4*(1+4*u**3)).sqrt() if False else u**-2*(1+4*u**3).sqrt()
def Pol(f):
    return sum(f[-k]*t**k for k in range(1, 20) if -k >= f.valuation())
P5, P3, P1 = Pol(w**5), Pol(w**3), Pol(w)
print("Pol w^5 =", P5, "; Pol w^3 =", P3, "; Pol w =", P1)
a3, a1 = var('a3 a1')
Kz = CyclotomicField(3); z = Kz.gen()
S = PolynomialRing(QQ,'A3,A1'); A3, A1 = S.gens()
qg = P5 + A3*P3.change_ring(S) + A1*P1.change_ring(S)
dq = qg.derivative(PolynomialRing(S,'t').gen()) if False else None
T = PolynomialRing(S,'T'); TT = T.gen()
qT = P5(TT) + A3*P3(TT) + A1*P1(TT)
r = qT.derivative(TT) % (TT**2 - TT + 1)   # bad at roots of t^2-t+1 = -zeta,-zeta^2
eqs = [r[0], r[1]]
sol = S.ideal(eqs).variety()
print("solutions (A3,A1):", sol)
s = sol[0]; A3v, A1v = s[A3], s[A1]
q = P5 + A3v*P3 + A1v*P1
print("q =", q)
print("gcd(p',q') =", gcd(p.derivative(), q.derivative()))
# birationality: deg_T gcd(p(T)-p(t), q(T)-q(t)) == 1
RT = PolynomialRing(R,'T'); T2 = RT.gen()
g = gcd(p(T2)-p, q(T2)-q)
print("birational test deg gcd =", g.degree())
# nu_1 = [u^1] (t^-1 coefficient) of Q(w), Q = w^5 + A3 w^3 + A1 w
Qw = w**5 + A3v*w**3 + A1v*w
print("nu_1 = [t^-1] Q(w) =", Qw[1])
# local germs at bad points: order of vanishing of p'', q'' etc
Ka = PolynomialRing(Kz,'t'); tk = Ka.gen()
for t0 in [-z, -z**2, Kz(-1)]:
    pk, qk = p.change_ring(Kz), q.change_ring(Kz)
    # germ: (p(t0+v)-p(t0), q(t0+v)-q(t0)); kill v^2 of Y using X
    X = pk(tk+t0)-pk(t0); Y = qk(tk+t0)-qk(t0)
    c = Y[2]/X[2]; Z = Y - c*X
    print("t0=",t0," ord X =", min(i for i in range(12) if X[i]!=0), " ord(Y - cX) =", min(i for i in range(12) if Z[i]!=0), " Y1 =", Y[1])
# double points: divided differences
A = (p(T2)-p)//(T2-t); B = (q(T2)-q)//(T2-t)
res = A.resultant(B)
print("Res deg", res.degree(), " factors", [(f.degree(), e) for f, e in res.factor()])
