#!/usr/bin/env python3
"""CX / family lane.  Independent check of the two classical degrees used in the
Euler-characteristic count of Part 1, by direct 0-dimensional intersection with
a random affine 2-plane in the space of binary s-forms:

    deg (coincident-root locus  X_3, a root of multiplicity >= 3) = 3(s-2)
    deg (coincident-root locus  X_{2,2}, two distinct double roots) = 2(s-2)(s-3)

and the resulting arithmetic-genus consistency p_a - delta - kappa = 0 for the
generic plane section of the discriminant hypersurface (so that its
normalisation is P^1 and chi_c(D) = 2 - delta - 2(s-1)).
"""
import itertools
import random
import sympy as sp

OUT = []


def rec(s):
    OUT.append(s)
    print(s, flush=True)


def check(name, cond):
    assert cond, "FAILED: " + name
    rec("PASS  " + name)


lam, mu, r, q, w = sp.symbols('lam mu r q w')
random.seed(20260910)


def count_zero_dim(eqs, gens, bound=16):
    gb = sp.groebner(eqs, *gens, order='grevlex')
    if list(gb.exprs) == [sp.Integer(1)]:
        return 0
    assert gb.is_zero_dimensional, "not zero-dimensional"
    lms = [tuple(sp.Poly(p, *gens).LM(order='grevlex').exponents)
           for p in gb.polys]
    n = 0
    for mon in itertools.product(range(bound), repeat=len(gens)):
        if not any(all(mon[i] >= lm[i] for i in range(len(mon))) for lm in lms):
            n += 1
    return n


for s in (3, 4, 5, 6):
    # The X_{2,2} count is a five-variable saturated Groebner computation and is
    # only run where it terminates in reasonable time; the X_3 count is run for
    # every s in the list.  Where the node count is skipped this is recorded
    # explicitly and the derived value 2(s-2)(s-3) is NOT independently checked.
    do_nodes = (s <= 4)
    ncoef = s + 1
    P = [[random.randint(-9, 9) for _ in range(3)] for _ in range(ncoef)]
    co = [P[i][0] + P[i][1] * lam + P[i][2] * mu for i in range(ncoef)]

    def fu(v, co=co, s=s, ncoef=ncoef):
        return sum(co[i] * v ** (s - i) for i in range(ncoef))

    # cusps of the plane section = points of the plane on X_3
    kappa = count_zero_dim([sp.expand(fu(r)),
                            sp.expand(sp.diff(fu(r), r)),
                            sp.expand(sp.diff(fu(r), r, 2))],
                           (lam, mu, r))
    check("s=%d: #(random affine 2-plane) cap X_3 = 3(s-2) = %d"
          % (s, 3 * (s - 2)), kappa == 3 * (s - 2))

    # nodes = points on X_{2,2}; count ORDERED pairs of distinct double roots
    if s >= 4 and do_nodes:
        eqs = [sp.expand(fu(r)), sp.expand(sp.diff(fu(r), r)),
               sp.expand(fu(q)), sp.expand(sp.diff(fu(q), q)),
               sp.expand(w * (r - q) - 1)]
        ordered = count_zero_dim(eqs, (lam, mu, r, q, w), bound=10)
        delta = ordered // 2
        check("s=%d: #(random affine 2-plane) cap X_{2,2} = 2(s-2)(s-3) = %d"
              % (s, 2 * (s - 2) * (s - 3)),
              delta == 2 * (s - 2) * (s - 3))
    elif s == 3:
        delta = 0
        check("s=3: the two-double-root locus is empty, 2(s-2)(s-3) = 0",
              2 * (s - 2) * (s - 3) == 0)
    else:
        delta = 2 * (s - 2) * (s - 3)
        rec("SKIP  s=%d: the X_{2,2} count was NOT run (five-variable saturated "
            "Groebner too slow); delta = 2(s-2)(s-3) = %d is the DERIVED value, "
            "used below without independent verification" % (s, delta))

    m = 2 * (s - 1)
    pa = (m - 1) * (m - 2) // 2
    check("s=%d: p_a - delta - kappa = 0 for the degree-%d plane section, so it "
          "is rational and its normalisation is P^1" % (s, m),
          pa - delta - kappa == 0)
    rec("INFO  s=%d: m=%d, delta=%d, kappa=%d, chi_c(D) = 2 - delta - m = %d"
        % (s, m, delta, kappa, 2 - delta - m))

with open("family_disc_sections_out.txt", "w") as fh:
    fh.write("\n".join(OUT) + "\n")
print("TOTAL CHECKS:", sum(1 for o in OUT if o.startswith("PASS")))
