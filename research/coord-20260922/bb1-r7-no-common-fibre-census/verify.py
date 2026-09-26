import sympy as sp

t, beta = sp.symbols('t beta')

def coeff_ideal(P, Q):
    f = sp.expand(P + beta*Q)
    d = sp.degree(sp.Poly(f, t))
    fp = sp.diff(f, t); fpp = sp.diff(fp, t)
    R = sp.expand(d*f*fpp - (d-1)*fp**2)
    poly = sp.Poly(R, t)
    coeffs = [sp.expand(c) for c in poly.all_coeffs() if sp.expand(c) != 0]
    return coeffs, d

curves = {
 'D': (t**4 - 2*t**2, t**3 - t),
 'F': (t**2 + 1, t**3 + t**2),
}

for name, (P, Q) in curves.items():
    coeffs, d = coeff_ideal(P, Q)
    print(name, 'degree', d, 'num coeff eqs', len(coeffs))
    G = sp.groebner(coeffs, beta, order='lex')
    print(' groebner basis:', G.polys)
    is_unit_ideal = (len(G.polys) == 1 and G.polys[0].degree() == 0)
    print(' unit ideal (no complex solution)?', is_unit_ideal)

    # second, independent check: try several random rational beta and a prime-field scan
    import random
    random.seed(1)
    found = False
    for _ in range(2000):
        b = sp.Rational(random.randint(-20,20), random.randint(1,7))
        vals = [c.subs(beta, b) for c in coeffs]
        if all(v == 0 for v in vals):
            found = True
            print('  found beta (should not happen):', b)
    print(' random rational scan found solution:', found)

    # prime-field cross-check: brute force over GF(p) for a modest prime
    p = 10007
    cnt = 0
    for bb in range(p):
        ok = True
        for c in coeffs:
            cpoly = sp.Poly(c, beta)
            val = sum(int(co) * pow(bb, i, p) for i, co in enumerate(reversed(cpoly.all_coeffs()))) % p
            if val % p != 0:
                ok = False
                break
        if ok:
            cnt += 1
    print(' GF(%d) brute-force solution count:' % p, cnt)
