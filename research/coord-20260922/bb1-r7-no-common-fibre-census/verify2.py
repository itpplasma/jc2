import sympy as sp
t, beta = sp.symbols('t beta')

curves = {
 'A': (t**4 - 2*t**2 + t, t**3 - t),
 'B': (t**5 - t, t**3 - 2*t),
 'C': (t**5 - t, t**4 + t),
 'G': (t**4 + t**2, t**3 - t),
}

def coeffs_for(P, Q):
    dP = sp.degree(sp.Poly(P, t))
    f = sp.expand(P + beta*Q); d = dP
    fp = sp.diff(f, t); fpp = sp.diff(fp, t)
    R = sp.expand(d*f*fpp - (d-1)*fp**2)
    return [sp.expand(c) for c in sp.Poly(R, t).all_coeffs() if sp.expand(c) != 0], d

def gf_p_no_root(coeffs, p):
    cnt = 0
    for bb in range(p):
        ok = True
        for c in coeffs:
            cpoly = sp.Poly(c, beta)
            cs = cpoly.all_coeffs()[::-1]
            val = sum(int(co) % p * pow(bb, i, p) for i, co in enumerate(cs)) % p
            if val != 0:
                ok = False; break
        if ok:
            cnt += 1
    return cnt

for name, (P, Q) in curves.items():
    coeffs, d = coeffs_for(P, Q)
    cnt = gf_p_no_root(coeffs, 20011)
    print(name, 'degree', d, 'GF(20011) solutions found:', cnt)
