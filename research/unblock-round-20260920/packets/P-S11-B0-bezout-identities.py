"""S11-B0-bezout, script 1: exact verification of the B0 packet-22 identities
   (1)  I_X = (S_x, S_y+(r+s)x) = (P,Q)
   (4)  det Hess(S) - (r+s) S_xy = rs   in C[x,y]/(P,Q)
on explicit pairs, with positive, negative and mutation controls.
All computations are exact over QQ with sympy.
"""
import sympy as sp

x, y = sp.symbols('x y')


def eigenfield(P, Q, r, s):
    """X = A d_x + B d_y with X(P)=rP, X(Q)=sQ.  Valid for any P,Q,r,s."""
    Px, Py = sp.diff(P, x), sp.diff(P, y)
    Qx, Qy = sp.diff(Q, x), sp.diff(Q, y)
    A = sp.expand(r*Qy*P - s*Py*Q)
    B = sp.expand(s*Px*Q - r*Qx*P)
    return A, B


def potential(A, B, r, s):
    """S with S_y = A-(r+s)x, S_x = -B.  Returns None if not integrable."""
    c = sp.expand(sp.diff(A, x) + sp.diff(B, y))       # div X
    if sp.simplify(c - (r+s)) != 0:
        return None, c
    # integrate S_x = -B in x, then fix the y-part
    S = sp.integrate(sp.expand(-B), x)
    rest = sp.expand(sp.diff(S, y) - (A - (r+s)*x))
    S = sp.expand(S - sp.integrate(rest, y))
    return S, c


def ideal_eq(gens1, gens2):
    """Test (gens1) == (gens2) in QQ[x,y] by two-sided Groebner reduction."""
    G1 = sp.groebner(gens1, x, y, order='lex')
    G2 = sp.groebner(gens2, x, y, order='lex')
    a = all(sp.simplify(G2.reduce(g)[1]) == 0 for g in gens1)
    b = all(sp.simplify(G1.reduce(g)[1]) == 0 for g in gens2)
    return a and b


def in_ideal(f, gens):
    G = sp.groebner(gens, x, y, order='lex')
    return sp.simplify(G.reduce(sp.expand(f))[1]) == 0


def report(name, P, Q, r, s, mutate_S=None, rs_mut=None):
    print('=' * 70)
    print(name, '  r =', r, ' s =', s)
    print('  P =', sp.expand(P))
    print('  Q =', sp.expand(Q))
    J = sp.expand(sp.diff(P, x)*sp.diff(Q, y) - sp.diff(P, y)*sp.diff(Q, x))
    print('  J(P,Q) =', J)
    A, B = eigenfield(P, Q, r, s)
    print('  A =', A)
    print('  B =', B)
    print('  X(P)-rP =', sp.expand(A*sp.diff(P, x)+B*sp.diff(P, y)-r*P))
    print('  X(Q)-sQ =', sp.expand(A*sp.diff(Q, x)+B*sp.diff(Q, y)-s*Q))
    S, div = potential(A, B, r, s)
    print('  div X =', div, ' (must be r+s =', r+s, ')')
    if S is None:
        print('  NO POLYNOMIAL POTENTIAL S: div X is not the constant r+s')
        print('  ideal (A,B) == (P,Q)? ', ideal_eq([A, B], [P, Q]))
        return
    if mutate_S is not None:
        S = sp.expand(S + mutate_S)
        print('  *** MUTATED S by', mutate_S)
    print('  S =', sp.expand(S))
    Sx, Sy = sp.diff(S, x), sp.diff(S, y)
    print('  check S_x + B =', sp.expand(Sx + B), ' ; S_y-(A-(r+s)x) =',
          sp.expand(Sy - (A - (r+s)*x)))
    F = sp.expand(Sx)
    G = sp.expand(Sy + (r+s)*x)
    print('  F = S_x        =', F)
    print('  G = S_y+(r+s)x =', G)
    print('  IDENTITY (1)  (S_x, S_y+(r+s)x) == (P,Q) ? ', ideal_eq([F, G], [P, Q]))
    Sxx, Syy, Sxy = sp.diff(S, x, 2), sp.diff(S, y, 2), sp.diff(S, x, y)
    D = sp.expand(Sxx*Syy - Sxy**2 - (r+s)*Sxy)
    print('  det Hess(S)-(r+s)S_xy =', D)
    tgt = r*s if rs_mut is None else rs_mut
    if rs_mut is not None:
        print('  *** MUTATED right-hand side rs ->', rs_mut)
    print('  IDENTITY (4)  det Hess - (r+s)S_xy - %s in (P,Q) ? ' % tgt,
          in_ideal(D - tgt, [P, Q]))


if __name__ == '__main__':
    print('sympy', sp.__version__)
    # ---- POSITIVE CONTROLS (Keller, J=1) ----
    for M in (2, 3, 5):
        report('POS shear (x, y+x^%d)' % M, x, y + x**M, 2, 3)
    u = x + y**2
    report('POS automorphism (x+y^2, y+(x+y^2)^2)', u, y + u**2, 2, 3)
    # same pair, other eigenvalue pair: the construction is hypothesis-free
    report('POS automorphism, (r,s)=(1,1)', u, y + u**2, 1, 1)
    report('POS automorphism, (r,s)=(1,2) [resonant rb=sa: 1*4=2*2]', u, y + u**2, 1, 2)
    # ---- NEGATIVE CONTROLS (J not a nonzero constant) ----
    report('NEG (x, y^2), J=2y', x, y**2, 2, 3)
    report('NEG quasi-finite F_2=(x, x y^2+y), J=1+2xy', x, x*y**2 + y, 2, 3)
    report('NEG common power P=H^3,Q=H^5, H=x+y, J=0', (x+y)**3, (x+y)**5, 2, 3)
    # ---- MUTATION CONTROLS ----
    report('MUT automorphism, S -> S + x^3', u, y + u**2, 2, 3, mutate_S=x**3)
    report('MUT automorphism, rs -> 5', u, y + u**2, 2, 3, rs_mut=5)
    report('MUT shear M=3, S -> S + y^3', x, y + x**3, 2, 3, mutate_S=y**3)
