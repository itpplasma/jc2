"""Exact behavior controls for the frozen common-centre marked theorem."""
import sympy as S

z, u, w, x, v, y, X, Y, A, B, t = S.symbols("z u w x v y X Y A B t")
checks = 0


def check(label, claim):
    global checks
    assert claim, label
    checks += 1
    print("PASS", label)


def zero(poly):
    return S.cancel(poly) == 0


def jac2(f, g, s, t):
    return S.diff(f, s)*S.diff(g, t) - S.diff(f, t)*S.diff(g, s)


def almost_square(poly):
    leading, factors = S.sqf_list(poly, z)
    simple = S.Mul(*[f for f, multiplicity in factors if multiplicity == 1])
    rootpart = S.Mul(*[f for f, multiplicity in factors if multiplicity == 2])
    check("almost-square multiplicities", S.degree(simple, z) == 1 and all(m in (1, 2) for _, m in factors))
    check("squarefree part and simple root disjoint", S.degree(S.gcd(rootpart, S.diff(rootpart, z)), z) == 0 and S.degree(S.gcd(rootpart, simple), z) == 0)
    return leading, simple, rootpart


# Recover the Laurent unit from independently factored examples, including n=1.
for n, scale, eta in [(1, 2, 3), (3, -3, 2), (5, 2, -5), (9, 3, 7), (15, -2, 1)]:
    odd = eta*S.chebyshevt(n, z/scale)
    branch = S.expand(odd - eta)
    leading, simple, rootpart = almost_square(branch)
    simple_root = S.solve(simple, z)[0]
    central = branch.subs(z, 0)
    K = S.expand(leading*rootpart*rootpart.subs(z, -z))
    check(f"Pell norm n={n}", zero(odd**2 - (z*z - simple_root**2)*K*K - central**2))
    Z = simple_root*(u + 1/u)/2
    W = simple_root*(u - 1/u)/2
    recovered = S.cancel((odd + K*w).subs({z: Z, w: W}, simultaneous=True))
    expected = eta*u**(((-1)**((n-1)//2))*n)
    check(f"Laurent monomial recovery n={n}", zero(recovered - expected))

# Actual inverses validate embedded partners under affine input/output changes.
for n, power in [(1, 3), (3, 2), (9, 3), (15, 2)]:
    first = 5*S.chebyshevt(n, (z-7)/3) - 2
    second = first**power - 3*first + 2*z + 11
    inverse = (B - A**power + 3*A - 11)/2
    check(f"embedding inverse after affine changes n={n}", zero(inverse.subs({A: first, B: second}, simultaneous=True) - z))

# Composite approximate-root identities, and a perturbation that fails the degree bound.
for n, d in [(9, 3), (15, 3), (15, 5), (21, 7)]:
    monic_n = S.Poly(S.chebyshevt(n, z), z).monic().as_expr()
    monic_d = S.Poly(S.chebyshevt(d, z), z).monic().as_expr()
    k = n//d
    check(f"Chebyshev composition n={n}, d={d}", zero(S.chebyshevt(n, z) - S.chebyshevt(k, S.chebyshevt(d, z))))
    check(f"constant ambiguity n={n}, d={d}", S.degree(S.expand(monic_n-(monic_d+7)**k), z) <= n-d)
    check(f"nonconstant mutation detected n={n}, d={d}", S.degree(S.expand(monic_n-(monic_d+z)**k), z) > n-d)

# Full marked example: a shifted centre and a nonlinear branch-preserving lift.
centre, horizontal_scale, alpha, gamma = 7, 2, 3, 9
E = -alpha*centre + v*v + 2*v
U = alpha*x + E
branch = S.chebyshevt(5, (z-centre)/horizontal_scale) + 1
H0 = branch.subs(z, X/alpha + centre)
c1 = S.expand(H0.subs(X, U) + gamma*v)
c2 = U
b1, b2 = c1.subs({x: z, v: 0}), c2.subs({x: z, v: 0})
almost_square(b1)
almost_square(b2)
check("common shifted centre", zero(b1.subs(z, centre+z) + b1.subs(z, centre-z) - 2*b1.subs(z, centre)) and zero(b2.subs(z, centre+z) + b2.subs(z, centre-z) - 2*b2.subs(z, centre)))
check("coprime marked branches", S.degree(S.gcd(b1, b2), z) == 0)
vinv = (A - H0.subs(X, B))/gamma
xinv = (B - E.subs(v, vinv))/alpha
check("quotient inverse v", zero(vinv.subs({A: c1, B: c2}, simultaneous=True)-v))
check("quotient inverse x", zero(xinv.subs({A: c1, B: c2}, simultaneous=True)-x))
V = S.expand(c1 - H0.subs(X, c2))
check("rectifier preserves the original branch ideal", V == gamma*v)
Xlift, Ylift = U.subs(v, y*y), 3*y
inverse_y = Y/3
inverse_x = (X - E.subs(v, inverse_y**2))/alpha
check("original-plane polynomial inverse x", zero(inverse_x.subs({X: Xlift, Y: Ylift}, simultaneous=True)-x))
check("original-plane polynomial inverse y", zero(inverse_y.subs({X: Xlift, Y: Ylift}, simultaneous=True)-y))
check("selected original equation preserved", zero(c1.subs(v, y*y) - H0.subs(X, Xlift) - Ylift**2))
check("lift has nonzero constant Jacobian", zero(jac2(Xlift, Ylift, x, y)-9))

# The nonembedding mutation retains both almost-square structures and coprimality.
m1, m2 = S.chebyshevt(15, z)+1, S.chebyshevt(3, z)-1
almost_square(m1)
almost_square(m2)
check("nonembedding mutation is coprime", S.degree(S.gcd(m1, m2), z) == 0)
check("nonembedding mutation common centre", zero(m1+m1.subs(z, -z)-2) and zero(m2+m2.subs(z, -z)+2))
check("nonembedding mutation explicit collision", all(zero(f.subs(z, 0)-f.subs(z, S.sqrt(3)/2)) for f in (m1, m2)))
check("proper common composite", zero(m1 - S.chebyshevt(5, m2+1)-1))

# Removing the nonzero central value admits three critical values, unlike Chebyshev.
central_zero = z*(z*z-1)**2
almost_square(central_zero)
critical = [S.Integer(1), S.Integer(-1), S.sqrt(5)/5, -S.sqrt(5)/5]
check("zero-centre mutation is odd", zero(central_zero+central_zero.subs(z, -z)) and central_zero.subs(z, 0) == 0)
check("zero-centre mutation has three critical values", all(zero(S.diff(central_zero, z).subs(z, r)) for r in critical) and len({S.simplify(central_zero.subs(z, r)) for r in critical}) == 3)

# Vanishing on the branch alone is insufficient without the coordinate-pair condition.
badV = v*(x+1)
check("non-coordinate branch mutation collapses a line", badV.subs({x: -1, v: 0}) == badV.subs({x: -1, v: 1}) == 0 and jac2(x, badV, x, v) == x+1)
wrong_branch = v+x*x
check("quotient automorphism need not preserve branch", jac2(x, wrong_branch, x, v) == 1 and wrong_branch.subs(v, 0) != 0)
squarefree_wrong = S.Poly(y*y+x*x, y, domain=S.QQ.frac_field(x)).sqf_part()
check("wrong branch has no polynomial square-root lift", squarefree_wrong.degree() == 2)

print(f"PASS: {checks} independent common-centre controls")
