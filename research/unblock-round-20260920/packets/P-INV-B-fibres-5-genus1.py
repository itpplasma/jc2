"""INV-B-fibres-5, part 6: can a genus-1 one-place curve sit in A^2 with (v(x),v(y)) != (2,3)?
O(C) = C[u,s], s^2 = u^3+Au+B, v(u)=2, v(s)=3.  Take the most general
x in L(4.inf) with leading u^2 and y in L(6.inf) with leading u^3 (constants dropped,
scalings normalised).  Implicitise by linear algebra and test smoothness in A^2."""
import sympy as sp, random
x, y, u, s = sp.symbols('x y u s')

def red(p, A, B):
    """reduce modulo s^2 - (u^3+Au+B) to the form a(u) + b(u) s"""
    p = sp.expand(p)
    while sp.Poly(p, s).degree() >= 2:
        P = sp.Poly(p, s)
        d = P.degree()
        p = sp.expand(p - P.coeff_monomial(s**d)*s**(d-2)*(s**2 - (u**3 + A*u + B)))
    return sp.expand(p)

def implicitise(X, Y, A, B, D=6, dy=4):
    mons = [(i, j) for i in range(D+1) for j in range(dy+1) if i + j <= D]
    cs = sp.symbols('c0:%d' % len(mons))
    expr = sum(c*red(X**i*Y**j, A, B) for c, (i, j) in zip(cs, mons))
    expr = red(sp.expand(expr), A, B)
    eqs = sp.Poly(expr, u, s).coeffs()
    sol = sp.solve(eqs, cs, dict=True)
    if not sol:
        return None
    s0 = sol[0]
    free = [c for c in cs if c not in s0]
    if not free:
        return None
    sub = {c: (1 if c == free[0] else 0) for c in free}
    G = sum(sp.expand(s0.get(c, c)).subs(sub)*x**i*y**j for c, (i, j) in zip(cs, mons))
    return sp.expand(G)

def smooth(G):
    gb = sp.groebner([G, sp.diff(G, x), sp.diff(G, y)], x, y, order='lex')
    return list(gb.exprs) == [sp.Integer(1)]

random.seed(7)
print("x = u^2 + b*s + c*u ,  y = u^3 + d*u*s + e*u^2 + f*s + g*u  on s^2=u^3+Au+B")
print("(pole orders v(x)=4, v(y)=6 ; the case (v(x),v(y))=(2,3) is EXCLUDED by construction)")
print()
hits = 0
for trial in range(10):
    A, B = random.choice([1, 2, -1, 3, 0]), random.choice([1, -1, 5, -7, 2])
    if sp.Integer(4*A**3 + 27*B**2) == 0:
        continue
    b, c, d, e, f, g = [random.choice([-1, 0, 1, 2]) for _ in range(6)]
    X = u**2 + b*s + c*u
    Y = u**3 + d*u*s + e*u**2 + f*s + g*u
    G = implicitise(X, Y, A, B)
    if G is None:
        print(f"  trial {trial}: A={A},B={B},(b..g)=({b},{c},{d},{e},{f},{g}) -> no degree<=6 relation")
        continue
    degG = sp.Poly(G, x, y).total_degree()
    sm = smooth(G)
    irr = sp.factor_list(G)
    nfac = sum(m for _, m in irr[1])
    print(f"  trial {trial}: A={A},B={B},(b,c,d,e,f,g)=({b},{c},{d},{e},{f},{g}) -> "
          f"deg G={degG}, deg_y={sp.Poly(G,y).degree()}, #factors={nfac}, SMOOTH in A^2: {sm}")
    if sm and nfac == 1:
        hits += 1
        print("     *** candidate genus-1 one-place curve with (v(x),v(y))=(4,6):", G)
print()
print("smooth irreducible models found:", hits)
