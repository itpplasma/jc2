# Control maps: for every polynomial solution (U,K) of (III) the symmetric pair
#     Pm = w (r w^2 + U),   Q = r w^2 - Vint(r),   Vint' = V,  (a = b = 1)
# is a polynomial map with Jacobian  -(r w^4 + (6 r h + 1) w^2 + r h^2 + h - 1),  h = (U-K)/r.
# Checked exactly over a prime field in which the solution is rational:
#   Jacobian identity; (I); integrality (leading coefficient of the degree-3d equation for r);
#   geometric genus of the critical curve; number of cusps of the map (kernel tangent to the critical curve).
import sys
d = int(sys.argv[1])
def solutions(p):
    F = GF(p)
    names = ['u%d'%i for i in range(1,d+1)] + ['k%d'%i for i in range(1,d+1)]
    S = PolynomialRing(F, names, order='lex'); g = S.gens_dict()
    T.<r> = PolynomialRing(S)
    U = 1 + sum(g['u%d'%i]*r^i for i in range(1,d+1)); K = 1 + sum(g['k%d'%i]*r^i for i in range(1,d+1))
    e = 3*(K^2-K-r) - 2*U*(r*U-r).derivative()
    I = S.ideal(e.coefficients()); J = I.saturation(S.ideal(g['u%d'%d]))[0]
    out = []
    for s in J.variety(F):
        out.append(([F(1)]+[s[g['u%d'%i]] for i in range(1,d+1)], [F(1)]+[s[g['k%d'%i]] for i in range(1,d+1)]))
    return F, out
p = 10007
while True:
    p = next_prime(p); F, sols = solutions(p)
    if sols: break
print('d=%d: prime %d, %d rational exact-degree solutions; using the first' % (d, p, len(sols)))
R.<r,w> = PolynomialRing(F, order='degrevlex')
U = sum(c*r^i for i,c in enumerate(sols[0][0])); K = sum(c*r^i for i,c in enumerate(sols[0][1]))
h = R((U-K)/r)
V = R((U - 1 - 2*r*U.derivative(r) - 6*r*h)/(3*r))
print(' (I) U V = 1 - h - r h^2:', U*V == 1 - h - r*h^2, '  h(0) =', h(0,0), ' V(0) =', V(0,0))
Vint = R(sum(c/(m.degree(r)+1)*r^(m.degree(r)+1) for c,m in zip(V.coefficients(), V.monomials())))
Pm = w*(r*w^2+U); Q = r*w^2 - Vint
Jac = Pm.derivative(r)*Q.derivative(w) - Pm.derivative(w)*Q.derivative(r)
jh = r*w^4 + (6*r*h+1)*w^2 + r*h^2 + h - 1
print(' Jacobian = -j_h:', Jac == -jh)
lead = Vint.coefficient(r^d)*(Vint.coefficient(r^d)+U.coefficient(r^d))^2
print(' equation for r over C[p,q] has degree 3d = %d with constant leading coefficient != 0: %s' % (3*d, lead != 0))
# critical curve
C = Curve(jh)
gen = C.geometric_genus()
print(' critical curve j_h = 0: irreducible:', jh.is_prime() if hasattr(jh,'is_prime') else len(jh.factor())==1, ' geometric genus =', gen, ' (3d-3 = %d for odd d)' % (3*d-3))
# cusps: kernel of dF tangent to critical curve  <=>  j_h = 0 and J(j_h, Q) = 0, minus the critical points of Q
T2 = jh.derivative(r)*Q.derivative(w) - jh.derivative(w)*Q.derivative(r)
Icu = R.ideal([jh, T2])
tot = Icu.vector_space_dimension()
Icr = R.ideal([jh, Q.derivative(r), Q.derivative(w)])
ncr = Icr.vector_space_dimension()
# multiplicity of the critical points of Q inside the scheme {j_h = T2 = 0}
sat = Icu.saturation(R.ideal([Q.derivative(r), Q.derivative(w)]))[0]
ncusp = sat.vector_space_dimension()
print(' {j_h = J(j_h,Q) = 0}: length %d; critical points of Q on it: %d; cusps (rest): %d  (9d-6 = %d)' % (tot, ncr, ncusp, 9*d-6))
npl = 4 if d % 2 == 1 else 2      # places of the critical curve over r = infinity
print(' Euler check 2 = 3d - chi(E_h) - cusps with chi(E_h) = 2-2g-%d:' % npl, 2 == 3*d - (2-2*gen-npl) - ncusp)
# the critical curve maps birationally onto the branch curve: fibres of F_-|E_h over images of random points of E_h
import itertools
cnt = []; tested = 0
for r0 in F:
    if tested >= 12: break
    if r0 == 0: continue
    Rw.<ww> = PolynomialRing(F)
    for w0, mlt in Rw(jh.subs({r: r0, w: ww})).roots():
        if w0 == 0: continue
        p0 = Pm.subs({r: r0, w: w0}); q0 = Q.subs({r: r0, w: w0})
        fib = R.ideal([jh, Pm - p0, Q - q0])
        cnt.append(fib.vector_space_dimension()); tested += 1
print(' lengths of the fibres of F_-|E_h through %d random points of E_h: %s' % (tested, sorted(set(cnt))))
