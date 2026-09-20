"""S11-B0-bezout, script 2: exact intersection multiplicity at the line at
infinity, and the fibre-count identity  N = deg F * deg G - I_inf(F,G).

I_inf is computed INDEPENDENTLY of N:
  * a generic linear change of (x,y) moves every infinity point off [1:0:0];
  * homogenize, restrict to the chart y=1 -> curves f(u,z), g(u,z);
  * A = QQ[u,z]/(f,g) is finite dimensional (checked);
  * the part supported on {z=0} is ker(M_z^dim A), whose dimension is I_inf.
Everything is exact over QQ.
"""
import sympy as sp

x, y, u, z = sp.symbols('x y u z')


def quot_basis(gens, vs):
    """Monomial basis of QQ[vs]/(gens); None if not zero-dimensional."""
    G = sp.groebner(gens, *vs, order='grevlex')
    if list(G.exprs) == [sp.Integer(1)] or all(
            sp.Poly(g, *vs).total_degree() == 0 for g in G.exprs):
        return G, []                      # unit ideal: quotient is 0
    if G.is_zero_dimensional is False:
        return None, None
    lead = [sp.Poly(g, *vs).monoms()[0] for g in
            [sp.Poly(p, *vs).as_expr() for p in G.polys]]
    lead = [sp.Poly(p, *vs).LM(order='grevlex').exponents for p in G.polys]
    # bounded search box from the pure powers in the leading ideal
    bnd = []
    for i in range(len(vs)):
        b = None
        for m in lead:
            if all(m[j] == 0 for j in range(len(vs)) if j != i):
                b = m[i] if b is None else min(b, m[i])
        if b is None:
            return None, None
        bnd.append(b)
    basis = []
    import itertools
    for e in itertools.product(*[range(b) for b in bnd]):
        if not any(all(e[i] >= m[i] for i in range(len(vs))) for m in lead):
            basis.append(e)
    return G, basis


def mono(e, vs):
    r = sp.Integer(1)
    for v, k in zip(vs, e):
        r *= v**k
    return r


def dim_quot(gens, vs):
    G, basis = quot_basis(gens, vs)
    return None if basis is None else len(basis)


def I_infinity(F, G_, verbose=False):
    """Total intersection multiplicity on the line at infinity of the affine
    curves F=0, G_=0 (degrees taken literally)."""
    dF, dG = sp.Poly(F, x, y).total_degree(), sp.Poly(G_, x, y).total_degree()
    # generic affine change of coordinates
    a, b, c, d = 1, 0, 3, 1          # unipotent-ish, det = 1
    t = sp.symbols('t')
    for (a, b, c, d) in [(1, 0, 3, 1), (1, 1, 2, 3), (2, 1, 5, 3), (1, 7, 3, 22)]:
        Fc = sp.expand(F.subs({x: a*x + b*y, y: c*x + d*y}, simultaneous=True))
        Gc = sp.expand(G_.subs({x: a*x + b*y, y: c*x + d*y}, simultaneous=True))
        if (sp.Poly(Fc, x, y).total_degree() != dF or
                sp.Poly(Gc, x, y).total_degree() != dG):
            continue
        Ftop = sum(cf*mono(m, (x, y)) for m, cf in
                   zip(sp.Poly(Fc, x, y).monoms(), sp.Poly(Fc, x, y).coeffs())
                   if sum(m) == dF)
        Gtop = sum(cf*mono(m, (x, y)) for m, cf in
                   zip(sp.Poly(Gc, x, y).monoms(), sp.Poly(Gc, x, y).coeffs())
                   if sum(m) == dG)
        # [1:0:0] is an infinity intersection point iff y | both top forms
        if sp.rem(sp.Poly(Ftop, y), sp.Poly(y, y)) == 0 and \
           sp.rem(sp.Poly(Gtop, y), sp.Poly(y, y)) == 0:
            continue
        break
    f = sp.expand(sp.simplify(z**dF * Fc.subs({x: u/z, y: 1/z})))
    g = sp.expand(sp.simplify(z**dG * Gc.subs({x: u/z, y: 1/z})))
    f, g = sp.expand(sp.together(f)), sp.expand(sp.together(g))
    if sp.gcd(f, g) != 1:
        return None, 'common component in the chart'
    Gb, basis = quot_basis([f, g], (u, z))
    if basis is None:
        return None, 'chart algebra not finite dimensional'
    n = len(basis)
    idx = {e: i for i, e in enumerate(basis)}
    M = sp.zeros(n, n)
    for j, e in enumerate(basis):
        red = Gb.reduce(sp.expand(z*mono(e, (u, z))))[1]
        pol = sp.Poly(red, u, z)
        for m, cf in zip(pol.monoms(), pol.coeffs()):
            M[idx[m], j] = cf
    Mn = M**n
    ker = Mn.nullspace()
    return len(ker), 'chart dim %d' % n


def eigen_FG(P, Q, r, s):
    Px, Py = sp.diff(P, x), sp.diff(P, y)
    Qx, Qy = sp.diff(Q, x), sp.diff(Q, y)
    F = sp.expand(r*Qx*P - s*Px*Q)          # = S_x
    G_ = sp.expand(r*Qy*P - s*Py*Q)         # = S_y+(r+s)x = A
    return F, G_


def case(name, P, Q, r, s, shifts):
    print('=' * 72)
    print(name, ' r,s =', r, s)
    print('  P =', sp.expand(P), '   Q =', sp.expand(Q))
    print('  J =', sp.expand(sp.diff(P, x)*sp.diff(Q, y)-sp.diff(P, y)*sp.diff(Q, x)))
    for (a0, b0) in shifts:
        P0, Q0 = sp.expand(P - a0), sp.expand(Q - b0)
        Npts = dim_quot([P0, Q0], (x, y))
        rad = dim_quot([P0, Q0] , (x, y))
        F, G_ = eigen_FG(P0, Q0, r, s)
        dF = sp.Poly(F, x, y).total_degree()
        dG = sp.Poly(G_, x, y).total_degree()
        Iinf, msg = I_infinity(F, G_)
        # same for the raw pair (P0,Q0)
        dP = sp.Poly(P0, x, y).total_degree()
        dQ = sp.Poly(Q0, x, y).total_degree()
        Iinf2, msg2 = I_infinity(P0, Q0)
        print('  t = (%s,%s):' % (a0, b0))
        print('    dim C[x,y]/(P-a,Q-b) = %s   (= N when the fibre is reduced)' % Npts)
        print('    eigenfield pair: deg S_x = %d, deg(S_y+(r+s)x) = %d, product = %d'
              % (dF, dG, dF*dG))
        print('    I_inf(S_x, S_y+(r+s)x) = %s  [%s]' % (Iinf, msg))
        if Iinf is not None and Npts is not None:
            print('    CHECK  deg*deg - I_inf = %d   vs  N = %d   -> %s'
                  % (dF*dG - Iinf, Npts, 'OK' if dF*dG-Iinf == Npts else 'FAIL'))
        print('    raw pair:        deg P = %d, deg Q = %d, product = %d' % (dP, dQ, dP*dQ))
        print('    I_inf(P-a, Q-b) = %s  [%s]' % (Iinf2, msg2))
        if Iinf2 is not None and Npts is not None:
            print('    CHECK  degP*degQ - I_inf = %d  vs N = %d  -> %s'
                  % (dP*dQ - Iinf2, Npts, 'OK' if dP*dQ-Iinf2 == Npts else 'FAIL'))


if __name__ == '__main__':
    print('sympy', sp.__version__)
    case('POS shear (x, y+x^3) [automorphism, mu=1]', x, y + x**3, 2, 3,
         [(0, 0), (sp.Rational(1, 2), 3)])
    uu = x + y**2
    case('POS automorphism (x+y^2, y+(x+y^2)^2) [mu=1]', uu, y + uu**2, 2, 3,
         [(0, 0), (2, sp.Rational(-1, 3))])
    case('POS automorphism, resonant (r,s)=(1,2)', uu, y + uu**2, 1, 2,
         [(0, 0), (2, sp.Rational(-1, 3))])
    case('CTRL non-Keller quasi-finite F_2=(x, x y^2+y), mu=2, escape over x=0',
         x, x*y**2 + y, 2, 3, [(0, 0), (0, 5), (1, 1), (sp.Rational(3, 7), 2)])
    case('CTRL non-etale (x, y^2): Bezout counts multiplicity, not points',
         x, y**2, 2, 3, [(0, 0), (1, 4)])
