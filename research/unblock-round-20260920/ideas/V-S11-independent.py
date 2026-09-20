"""Independent re-derivation of the S11-B0-bezout numbers, different methods.

METHOD A (I_inf): resultant elimination, NOT Groebner + nilpotent kernel.
  Choose a linear change so that [1:0:0] lies on NEITHER projective curve
  (checked: Ftop(1,0)!=0 and Gtop(1,0)!=0).  Then
      R(y,z) = Res_x(F_h, G_h)  is a binary form of degree dF*dG, and
      ord_z R = sum of I_p over all p on z=0  =  I_inf.
METHOD B (N = number of DISTINCT points): characteristic polynomial of
  multiplication by a generic linear form on C[x,y]/(P-a,Q-b); the number of
  distinct roots (= deg of squarefree part) is the number of distinct points
  provided the form separates them (checked by trying several forms and
  taking the max).  This does NOT use the colength.
METHOD C (identity (4)): explicit cofactor certificate  D - rs = A*P + B*Q
  obtained with a LEX order and then verified by plain expansion.
"""
import sympy as sp
x, y, u, z, X_ = sp.symbols('x y u z X_')


def homog(f, d, zz):
    p = sp.Poly(f, x, y)
    return sum(c*x**m[0]*y**m[1]*zz**(d-m[0]-m[1])
               for m, c in zip(p.monoms(), p.coeffs()))


def topform(f):
    p = sp.Poly(f, x, y)
    d = p.total_degree()
    return sp.expand(sum(c*x**m[0]*y**m[1]
                         for m, c in zip(p.monoms(), p.coeffs())
                         if sum(m) == d)), d


def I_inf_resultant(F, G):
    """I_inf via Res_x of the homogenizations."""
    for (a, b, c, d) in [(1, 0, 0, 1), (1, 1, 0, 1), (1, 2, 1, 1), (1, 3, 1, 2),
                         (2, 5, 1, 3), (1, 7, 3, 22), (1, 11, 5, 56)]:
        Fc = sp.expand(F.subs({x: a*x + b*y, y: c*x + d*y}, simultaneous=True))
        Gc = sp.expand(G.subs({x: a*x + b*y, y: c*x + d*y}, simultaneous=True))
        Ft, dF = topform(Fc)
        Gt, dG = topform(Gc)
        if dF != sp.Poly(F, x, y).total_degree():
            continue
        if dG != sp.Poly(G, x, y).total_degree():
            continue
        # [1:0:0] on neither curve  <=>  coefficient of x^d nonzero in both
        if Ft.subs({x: 1, y: 0}) == 0 or Gt.subs({x: 1, y: 0}) == 0:
            continue
        Fh, Gh = homog(Fc, dF, z), homog(Gc, dG, z)
        R = sp.Poly(sp.resultant(sp.Poly(Fh, x), sp.Poly(Gh, x)), y, z)
        if R.is_zero:
            return None, 'resultant identically zero (common component)'
        if R.total_degree() != dF*dG:
            return None, 'resultant degree %d != %d' % (R.total_degree(), dF*dG)
        e = min(m[1] for m in R.monoms())     # order of vanishing in z
        return e, 'chg=(%d,%d,%d,%d) degR=%d' % (a, b, c, d, R.total_degree())
    return None, 'no usable coordinate change'


def n_distinct(P0, Q0):
    """Number of DISTINCT common zeros via char poly of a generic linear form."""
    G = sp.groebner([P0, Q0], x, y, order='grevlex')
    if list(G.exprs) == [sp.Integer(1)]:
        return 0
    lead = [sp.Poly(p, x, y).LM(order='grevlex').exponents for p in G.polys]
    bnd = []
    for i in range(2):
        b = None
        for m in lead:
            if all(m[j] == 0 for j in range(2) if j != i):
                b = m[i] if b is None else min(b, m[i])
        if b is None:
            return None
        bnd.append(b)
    basis = [(i, j) for i in range(bnd[0]) for j in range(bnd[1])
             if not any(i >= m[0] and j >= m[1] for m in lead)]
    n = len(basis)
    idx = {e: i for i, e in enumerate(basis)}
    best = 0
    for (p, q) in [(1, 0), (0, 1), (1, 1), (1, 2), (3, 5), (7, 11)]:
        ell = p*x + q*y
        M = sp.zeros(n, n)
        for j, e in enumerate(basis):
            red = G.reduce(sp.expand(ell*x**e[0]*y**e[1]))[1]
            pol = sp.Poly(red, x, y)
            for m, c in zip(pol.monoms(), pol.coeffs()):
                M[idx[m], j] = c
        cp = sp.Poly(M.charpoly(X_).as_expr(), X_)
        sf = sp.Poly(sp.quo(cp.as_expr(), sp.gcd(cp.as_expr(),
                     sp.diff(cp.as_expr(), X_)), X_), X_)
        best = max(best, sf.degree())
    return best, n


def eigen_FG(P, Q, r, s):
    Px, Py, Qx, Qy = sp.diff(P, x), sp.diff(P, y), sp.diff(Q, x), sp.diff(Q, y)
    return sp.expand(r*Qx*P - s*Px*Q), sp.expand(r*Qy*P - s*Py*Q)


def certificate_id4(P, Q, r, s, name):
    """METHOD C: explicit cofactors for identity (4), verified by expansion."""
    Fv, Gv = eigen_FG(P, Q, r, s)          # S_x , S_y+(r+s)x
    # recover S by integration (exists iff J is the constant 1)
    J = sp.expand(sp.diff(P, x)*sp.diff(Q, y) - sp.diff(P, y)*sp.diff(Q, x))
    Sx, Sy = Fv, sp.expand(Gv - (r + s)*x)
    S = sp.integrate(Sx, x)
    S = sp.expand(S + sp.integrate(sp.expand(Sy - sp.diff(S, y)), y))
    ok_pot = sp.simplify(sp.diff(S, x) - Sx) == 0 and sp.simplify(sp.diff(S, y) - Sy) == 0
    D = sp.expand(sp.diff(S, x, 2)*sp.diff(S, y, 2) - sp.diff(S, x, 1, y, 1)**2
                  - (r + s)*sp.diff(S, x, 1, y, 1))
    tgt = sp.expand(D - r*s)
    co, rem = sp.reduced(tgt, [P, Q], x, y, order='lex')
    back = sp.expand(co[0]*P + co[1]*Q + rem)
    print('  %-46s J=%s potential_ok=%s' % (name, J, ok_pot))
    print('    det Hess - (r+s)S_xy - rs = (%s)*P + (%s)*Q + rem(%s)'
          % (sp.factor(co[0]), sp.factor(co[1]), rem))
    print('    certificate re-expands correctly: %s ; remainder zero: %s'
          % (sp.expand(back - tgt) == 0, rem == 0))


if __name__ == '__main__':
    print('sympy', sp.__version__)
    uu = x + y**2
    cases = [
        ('shear M=3 (x,y+x^3) r,s=2,3', x, y + x**3, 2, 3,
         [(0, 0), (sp.Rational(1, 2), 3)]),
        ('auto (x+y^2,y+(x+y^2)^2) r,s=2,3', uu, y + uu**2, 2, 3,
         [(0, 0), (2, sp.Rational(-1, 3))]),
        ('auto resonant r,s=1,2', uu, y + uu**2, 1, 2,
         [(0, 0), (2, sp.Rational(-1, 3))]),
        ('non-Keller F_2=(x,xy^2+y) r,s=2,3', x, x*y**2 + y, 2, 3,
         [(0, 0), (0, 5), (1, 1), (sp.Rational(3, 7), 2)]),
    ]
    print('\n### METHOD A/B: I_inf by RESULTANT, N by distinct-root count')
    for name, P, Q, r, s, shifts in cases:
        print('=' * 70)
        print(name)
        for (a0, b0) in shifts:
            P0, Q0 = sp.expand(P - a0), sp.expand(Q - b0)
            nd = n_distinct(P0, Q0)
            Fv, Gv = eigen_FG(P0, Q0, r, s)
            dF = sp.Poly(Fv, x, y).total_degree()
            dG = sp.Poly(Gv, x, y).total_degree()
            dP = sp.Poly(P0, x, y).total_degree()
            dQ = sp.Poly(Q0, x, y).total_degree()
            Ie, me = I_inf_resultant(Fv, Gv)
            Ir, mr = I_inf_resultant(P0, Q0)
            print('  t=(%s,%s)  Ndistinct=%s colength=%s' % (a0, b0, nd[0], nd[1]))
            print('    raw : dP*dQ=%d  I_inf=%s  ->  %s   [%s]'
                  % (dP*dQ, Ir, (dP*dQ - Ir) if Ir is not None else '-', mr))
            print('    eig : dF*dG=%d  I_inf=%s  ->  %s   [%s]'
                  % (dF*dG, Ie, (dF*dG - Ie) if Ie is not None else '-', me))
            if Ie is not None and Ir is not None:
                print('    (T3a) dF*dG-dP*dQ+I_raw = %s   vs I_eig = %s  -> %s'
                      % (dF*dG - dP*dQ + Ir, Ie,
                         'MATCH' if dF*dG - dP*dQ + Ir == Ie else 'MISMATCH'))
    print('\n### METHOD C: explicit cofactor certificates for identity (4)')
    for M in (2, 3, 5):
        certificate_id4(x, y + x**M, 2, 3, 'shear M=%d, r,s=2,3' % M)
    certificate_id4(uu, y + uu**2, 2, 3, 'auto, r,s=2,3')
    certificate_id4(uu, y + uu**2, 1, 1, 'auto, r,s=1,1')
    certificate_id4(uu, y + uu**2, 1, 2, 'auto, r,s=1,2 (resonant)')
