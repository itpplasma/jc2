import sympy as s
r,x,W,K,U,A2,A1,A0=s.symbols('r x W K U A2 A1 A0')   # x = 1/w; coefficient functions of r treated as symbols
# A = -r w^3 + A2 w^2 + A1 w + A0 = x^-3 * a(x),  B = r W w^2 + K w + U = x^-2 * b(x)
a = -r + A2*x + A1*x**2 + A0*x**3
b = r*W + K*x + U*x**2
def tail_coeffs(n, H):
    """tau_h, h=1..H, of {F^{n/2}}_- for F=A^2+B, from the binomial series sum_k C(n/2,k) A^(n-2k) B^k."""
    tot = 0
    kmax = (3*n + H)//4
    for k in range(1, kmax+1):
        e = 2*k - n
        if e <= 0:   # polynomial term A^(n-2k) B^k: no tail
            continue
        # B^k / A^e = x^(4k-3n) * b^k / a^e ; need coefficients of x^h, h=1..H  => expand b^k * a^(-e) to order H - (4k-3n)
        order = H - (4*k - 3*n)
        if order < 0: continue
        ser = s.series(b**k * a**(-e), x, 0, order+1).removeO()
        term = s.binomial(s.Rational(n,2), k) * s.expand(ser) * x**(4*k-3*n)
        tot += term
    tot = s.expand(tot)
    return [s.factor(tot.coeff(x, h)) for h in range(1, H+1)]
E1 = K + W*A2
for n in (3,5,7):
    t = tail_coeffs(n, 2)
    print(f'=== n={n}')
    for h,val in enumerate(t, start=1):
        print(f'tau_{h} =', val)
        # divisibility by E1 ?
        q, rem = s.div(s.Poly(s.expand(val*r**6), K), s.Poly(E1, K))
        print(f'   tau_{h} mod (K+W*A2) == 0 ?', s.simplify(rem.as_expr())==0)

print('===== normal-form variables: K = E1 - W*A2, U = E0 - W*A1')
E1s,E0s=s.symbols('E1 E0')
sub={K:E1s-W*A2, U:E0s-W*A1}
for n in (3,5,7):
    t=tail_coeffs(n,3)
    for h,val in enumerate(t, start=1):
        v=s.factor(s.expand(val.subs(sub)))
        # collect by powers of E1
        P=s.Poly(s.expand(v*r**(n)), E1s)
        print(f'n={n} tau_{h}: degree in E1 = {P.degree()}; E1-free part =', s.factor(P.coeff_monomial(1)))
