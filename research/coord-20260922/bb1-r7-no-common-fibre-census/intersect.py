import sympy as sp
t, s = sp.symbols('t s')

curves = {
 'A': (t**4 - 2*t**2 + t, t**3 - t),
 'B': (t**5 - t, t**3 - 2*t),
 'C': (t**5 - t, t**4 + t),
 'G': (t**4 + t**2, t**3 - t),
}

def intersection_count(nameU, nameV):
    P1, Q1 = curves[nameU]
    P2, Q2 = curves[nameV]
    P2s = P2.subs(t, s); Q2s = Q2.subs(t, s)
    F1 = sp.expand(P1 - P2s); F2 = sp.expand(Q1 - Q2s)
    H = sp.resultant(F1, F2, s)
    H = sp.expand(H)
    if H == 0:
        return None, 'resultant vanishes identically (common component?)'
    Hp = sp.Poly(H, t)
    roots = sp.roots(Hp)  # exact rational/algebraic roots with multiplicity where found
    total_deg = Hp.degree()
    # factor for exact structure
    fac = sp.factor(H)
    return total_deg, fac

pairs = [('A','G'), ('A','B'), ('G','B'), ('A','C'), ('G','C')]
for u, v in pairs:
    deg, fac = intersection_count(u, v)
    print(u, v, 'resultant degree (affine intersection count with mult, t-count) =', deg)
    print('   factorization:', fac)
