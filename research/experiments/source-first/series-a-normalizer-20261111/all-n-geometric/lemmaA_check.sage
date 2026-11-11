# Lemma A (conductor identity along a critical curve), exact test over GF(p) on the degree-3 control map (d = 1).
# F = (Pm, Q), critical curve E_h: j = 0, branch curve S = F(E_h) with equation sigma(p,q).
# In coordinates (t, eps) = (w, j) near E_h:   sigma(F)/eps^2 |_E  =  (phi/2) * (Jac_(t,eps) F / eps)|_E,
# where phi is defined by dsigma(v) = phi * det(gamma', v) along gamma(t) = F|_E.  Here Jac_(t,eps)/eps = 1/j_r.
p = 10009; F = GF(p)
S1.<u1,k1> = PolynomialRing(F, order='lex'); T.<x> = PolynomialRing(S1)
U_ = 1+u1*x; K_ = 1+k1*x
I = S1.ideal((3*(K_^2-K_-x) - 2*U_*(x*U_-x).derivative()).coefficients())
s = I.variety(F)[0]
R.<r,w,pp,qq> = PolynomialRing(F, order='degrevlex')
U = 1 + s[u1]*r; K = 1 + s[k1]*r; h = R((U-K)/r); V = R((U-1-2*r*U.derivative(r)-6*r*h)/(3*r))
Pm = w*(r*w^2+U); Q = r*w^2 - V*r          # d = 1: V constant
j = r*w^4 + (6*r*h+1)*w^2 + r*h^2 + h - 1
J = Pm.derivative(r)*Q.derivative(w) - Pm.derivative(w)*Q.derivative(r)
assert J == -j
sig = R.ideal([pp-Pm, qq-Q, j]).elimination_ideal([r,w]).gens()[0]
print('branch curve: degree', sig.degree(), ' (p-degree %d, q-degree %d)' % (sig.degree(pp), sig.degree(qq)))
pull = sig.subs({pp:Pm, qq:Q})
rho, rem = pull.quo_rem(j^2)
print('sigma(F) divisible by j^2:', rem == 0, '; residual curve R has (r,w)-degree', rho.degree())
jr = j.derivative(r); jw = j.derivative(w)
ok = 0; tot = 0; ratios = set()
for t in range(2, 200):
    den = F(t)^4 + 6*h.constant_coefficient()*F(t)^2 + h.constant_coefficient()^2
    if den == 0: continue
    r0 = (1 - h.constant_coefficient() - F(t)^2)/den          # d = 1: h constant, E_h is rational
    pt = {r:r0, w:F(t)}
    if j.subs(pt) != 0 or jr.subs(pt) == 0: continue
    rprime = -jw.subs(pt)/jr.subs(pt)
    g1 = Pm.derivative(r).subs(pt)*rprime + Pm.derivative(w).subs(pt)      # gamma_1'(t)
    g2 = Q.derivative(r).subs(pt)*rprime + Q.derivative(w).subs(pt)
    P0 = Pm.subs(pt); Q0 = Q.subs(pt)
    sq = sig.derivative(qq).subs({pp:P0, qq:Q0}); sp_ = sig.derivative(pp).subs({pp:P0, qq:Q0})
    if g1 == 0 or g2 == 0: continue
    assert sq*g2 + sp_*g1 == 0                       # gamma' is tangent to S
    phi = sq/g1
    lhs = rho.subs(pt); rhs = phi/(2*jr.subs(pt))
    tot += 1
    if rhs != 0: ratios.add(lhs/rhs)
print('points tested:', tot, '; values of LHS/RHS:', ratios)
