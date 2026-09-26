"""Independent full-solution-space oracle via layer-by-layer LINEAR
elimination. Different method and code from
research/coord-20260922/cas-2k3k-cascade/cascade.py (which took the
canonical/zero particular solution at each layer). Here every layer's
free parameters are kept fully symbolic; we never branch-pick a value
for them. Constraints that are "pure" in already-existing free
parameters (i.e. do not involve the new unknowns introduced at that
layer -- these arise because two EARLIER, already-solved layers can
multiply into the current graded piece) are collected untouched into
`extra_constraints`. At the very end we hand the (typically small)
extra_constraints system, in the free parameters and c only, to a
Groebner-basis engine (both Singular and sympy, as an independent
two-engine cross-check) and test c!=0 solvability by the Rabinowitsch
trick (adjoin t, require c*t=1; 1 in the ideal <=> only c=0 survives).

Grading fact (direct computation, proved inline by construction):
write A = S^2 + sum_{l=1}^{2k} A_l, B = S^3 + sum_{l=1}^{3k} B_l with
A_l, B_l homogeneous of degree (2k-l), (3k-l). In J(A,B)=A_x B_y-A_y B_x
the degree-(5k-2-l) graded piece is
  F_l = D(S^2,B_l) + D(A_l,S^3) + sum_{l'=1}^{l-1} D(A_l', B_{l-l'})
with D(P,Q)=P_x Q_y-P_y Q_x. Only the first two terms involve the NEW
layer-l unknowns, and they do so LINEARLY (S^2, S^3 are fixed data); the
sum over l'<l involves only earlier (already-parametrized) layers.
"""
import sympy as sp
import sys, time

x, y, c = sp.symbols('x y c')

def shape(name, k):
    if name == 'xk': return x**k
    if name == 'yk': return y**k
    if name == 'ykm1_ymx': return y**(k-1)*(y-x)
    if name == 'y_ymxkm1': return y*(y-x)**(k-1)
    if name == 'xykm1': return x*y**(k-1)
    if name == 'y3_ymx_km3':
        assert k >= 4
        return y**3*(y-x)**(k-3)
    if name == 'ymxk': return (y-x)**k
    raise ValueError(name)

def D(P, Q):
    return sp.expand(sp.diff(P, x)*sp.diff(Q, y) - sp.diff(P, y)*sp.diff(Q, x))

def homog_unknowns(deg, tag):
    if deg < 0:
        return sp.Integer(0), []
    syms = [sp.Symbol(f'{tag}_{i}_{deg-i}') for i in range(deg+1)]
    poly = sum(s*x**i*y**(deg-i) for i, s in zip(range(deg+1), syms))
    return sp.expand(poly), syms

def coeff_vector(poly, deg):
    p = sp.Poly(poly, x, y)
    return [p.coeff_monomial(x**i*y**(deg-i)) for i in range(deg+1)]

def run(name, k, verbose=True):
    t0 = time.time()
    S = sp.expand(shape(name, k))
    A_top, B_top = sp.expand(S**2), sp.expand(S**3)
    dA, dB = 2*k, 3*k
    Ltot = 5*k - 2
    l_c = 5*k - 3

    A_layers = {0: A_top}
    B_layers = {0: B_top}
    free_params = []
    subs_final = {}
    extra_constraints = []
    tau_counter = [0]

    for l in range(1, Ltot+1):
        degA, degB = dA - l, dB - l
        newA, symsA = homog_unknowns(degA, f'a{l}') if degA >= 0 else (sp.Integer(0), [])
        newB, symsB = homog_unknowns(degB, f'b{l}') if degB >= 0 else (sp.Integer(0), [])
        A_layers[l], B_layers[l] = newA, newB
        new_syms = symsA + symsB

        F = D(A_layers[0], newB) if degB >= 0 else sp.Integer(0)
        F += D(newA, B_layers[0]) if degA >= 0 else sp.Integer(0)
        for lp in range(1, l):
            Al, Bm = A_layers.get(lp, sp.Integer(0)), B_layers.get(l-lp, sp.Integer(0))
            if Al != 0 and Bm != 0:
                F += D(Al, Bm)
        F = sp.expand(F)
        deg_here = dA + dB - 2 - l
        if deg_here < 0:
            continue
        target = c*x if l == l_c else sp.Integer(0)
        eqpoly = sp.expand(F - target)
        eqs = [e for e in coeff_vector(eqpoly, deg_here) if e != 0]

        pure = [e for e in eqs if not (set(new_syms) & e.free_symbols)]
        mixed = [e for e in eqs if (set(new_syms) & e.free_symbols)]
        extra_constraints.extend(pure)

        if not mixed:
            continue

        sol = sp.linsolve(mixed, new_syms)
        if len(sol) == 0:
            # genuinely inconsistent even allowing the new unknowns freely
            extra_constraints.append(sp.Integer(1))
            break
        sol = list(sol)[0]
        extra = set()
        for sym, expr in zip(new_syms, sol):
            if expr == sym:
                # linsolve left this new unknown completely unconstrained:
                # it is itself a genuine free parameter, not "solved".
                extra.add(sym)
            else:
                extra |= (expr.free_symbols - set(new_syms) - {c} - set(free_params))
        free_params.extend(sorted(extra, key=str))
        for sym, expr in zip(new_syms, sol):
            subs_final[sym] = sp.expand(expr)
        A_layers[l] = sp.expand(newA.subs(dict(zip(symsA, [subs_final[s] for s in symsA])))) if symsA else newA
        B_layers[l] = sp.expand(newB.subs(dict(zip(symsB, [subs_final[s] for s in symsB])))) if symsB else newB

    dt = time.time() - t0
    extra_constraints = [sp.expand(e) for e in extra_constraints]
    extra_constraints = [e for e in extra_constraints if e != 0]
    if verbose:
        print(f"shape={name} k={k} S={S}  free_params={len(free_params)} "
              f"extra_constraints={len(extra_constraints)} time={dt:.1f}s")
    return dict(name=name, k=k, S=S, free_params=free_params,
                extra_constraints=extra_constraints, subs_final=subs_final,
                A_layers=A_layers, B_layers=B_layers, time=dt)

if __name__ == '__main__':
    name, k = sys.argv[1], int(sys.argv[2])
    r = run(name, k)
    print("free params:", r['free_params'])
    print("extra constraints:")
    for e in r['extra_constraints']:
        print(" ", e)
