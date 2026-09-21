"""Control for Theorem 2 (coprime bidegree (d,N) = (4,5)): A = Z^4 + a2 Z^2 + a1 Z + a0 weighted
homogeneous (wt Z = wt s = 1), B = [A^(5/4)]_+ (formal expansion), conditions [Z^-1]A^(5/4) = [Z^-2]A^(5/4) = 0.
Checks J(A,B) in C[s]\\{0}, then the resultant Res_Z(A-X,B-Y) has u-degree N W/2 with a nonzero constant
leading coefficient, for s = u and s = u^2 + u."""
from sympy import symbols, Rational, ff, factorial, expand, Poly, resultant, solve, S, diff, factor

Z, u, X, Y, al, be, ga = symbols('Z u X Y alpha beta gamma')
d, N = 4, 5


def coeff_Zj(a, j, x):
    """[Z^j] of (Z^4 + a2 Z^2 + a1 Z + a0)^x, a = (a2, a1, a0), formal expansion in 1/Z."""
    a2, a1, a0 = a
    tot = S(0)
    w = 4 * x - j  # need 2i + 3k + 4l = 4x - j ... x rational: use weight w = d*x - j must be integer
    wint = int(w)
    assert w == wint
    for l in range(0, wint // 4 + 1):
        for k in range(0, (wint - 4 * l) // 3 + 1):
            r = wint - 4 * l - 3 * k
            if r % 2:
                continue
            i = r // 2
            n = i + k + l
            tot += ff(x, n) / (factorial(i) * factorial(k) * factorial(l)) * a2**i * a1**k * a0**l
    return expand(tot)


x = Rational(N, d)
a = (al, be, ga)
eq1 = coeff_Zj(a, -1, x); eq2 = coeff_Zj(a, -2, x)
print("[Z^-1] A^(5/4) =", factor(eq1)); print("[Z^-2] A^(5/4) =", factor(eq2))
sols = solve([eq1, eq2], [be, ga], dict=True)
print("solutions (beta, gamma) in terms of alpha:", sols)
ok = True
for sol in sols:
    for sv in [u, u**2 + u]:
        aa = (al * sv**2, sol[be] * sv**3, sol[ga] * sv**4)
        aa = tuple(expand(t.subs(al, 3)) for t in aa)
        A = Z**4 + aa[0] * Z**2 + aa[1] * Z + aa[2]
        B = expand(sum(coeff_Zj(aa, j, x) * Z**j for j in range(0, N + 1)))
        J = expand(diff(A, Z) * diff(B, u) - diff(A, u) * diff(B, Z))
        Jin = Poly(J, Z).degree() == 0 and J != 0
        degs = [Poly(t, u).degree() if t != 0 else -1 for t in aa]
        w = max(degs[0] / 2, degs[1] / 3, degs[2] / 4)
        W = int(12 * w)  # wt u = 12 here (lcm for d = 4), wt Z = W
        Rf = Poly(expand(resultant(A - X, B - Y, Z)), u)
        lc = Rf.LC()
        good = Jin and Rf.degree() == int(d * N * w) and lc.free_symbols == set() and lc != 0
        ok &= good
        print(f"(4,5) member beta={sol[be]}, gamma={sol[ga]}, s={sv}: J={factor(J)} | Res deg_u={Rf.degree()} "
              f"(dNw={int(d*N*w)}) lc={lc} | OK={good}")
print("THEOREM 2 (4,5) CONTROLS OK" if ok else "FAILURE")
