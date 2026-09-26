#!/usr/bin/env python3
"""Bounded exact controls; never a source-existence or universal-exclusion test."""
from pathlib import Path
import hashlib
import json
import math
import platform
import time
import sympy as sp

OUT = Path(__file__).resolve().parent
DATA = OUT / "data"
DATA.mkdir(exist_ok=True)
s, t, k, X, Y = sp.symbols("s t k X Y")
started = time.monotonic()


def partitions(n, ceiling=None):
    if n == 0:
        yield ()
        return
    for a in range(min(n, ceiling or n), 0, -1):
        for tail in partitions(n - a, a):
            yield (a,) + tail


def exactness_record(parts):
    # Poles away from roots are impossible. At a root of multiplicity m,
    # the leading coefficient (m/2-k) bounds pole order k by m-1.
    # At infinity a polynomial part of positive degree is impossible.
    R = sp.prod((s - a) ** m for a, m in enumerate(parts))
    den = sp.prod((s - a) ** (m - 1) for a, m in enumerate(parts))
    dn = sp.degree(den, s)
    aa = sp.symbols(f"a0:{dn + 1}")
    num = sum(a * s ** i for i, a in enumerate(aa))
    # Multiplying the ODE by 2*den^2 produces this exact polynomial.
    eq = sp.Poly(sp.expand(2 * R * (sp.diff(num, s) * den - num * sp.diff(den, s))
                          + sp.diff(R, s) * num * den - 2 * den ** 2), s)
    M, b = sp.linear_eq_to_matrix(eq.all_coeffs(), aa)
    rank, aug = int(M.rank()), int(M.row_join(b).rank())
    witness = None
    if rank == aug:
        sol = next(iter(sp.linsolve((M, b), aa)))
        free = set().union(*(z.free_symbols for z in sol))
        sol = [z.subs({a: 0 for a in free}) for z in sol]
        witness = sp.cancel(num.subs(dict(zip(aa, sol))) / den)
        assert sp.cancel(R * sp.diff(witness, s) + sp.diff(R, s) * witness / 2 - 1) == 0
    odd = sum(m % 2 for m in parts)
    rstar = 1 if odd == 0 else 2
    allowed = [delta for delta in range(1, 9) if (9 - delta) % rstar == 0]
    return dict(parts=list(parts), roots=list(range(len(parts))), R=str(R),
                degree=sum(parts), odd_roots=odd, genus=max(0, (odd - 1) // 2),
                rstar=rstar, unknowns=len(aa), equations=M.rows, rank=rank,
                augmented_rank=aug, exact=rank == aug,
                witness=None if witness is None else str(witness),
                allowed_delta=allowed, oracle="exact substituted rational ODE")


profiles = []
for degree in range(1, 7):
    for parts in partitions(degree):
        profiles.append(exactness_record(parts))
        (DATA / "exactness-profiles.json").write_text(json.dumps(profiles, indent=2) + "\n")
print(f"Profiles: {len(profiles)}, exact: {sum(z['exact'] for z in profiles)}", flush=True)

controls = []
for m in range(2, 7):
    trial_start = time.monotonic()
    pk = k * (3 * k - 2)
    v = k ** 2 * (k - 1)
    a = -sp.Rational(4, 27)
    Sm = sp.expand((3 * k + 1) / 4 * sum((v / a) ** r for r in range(m)))
    qk = sp.expand((k - 1) * Sm)
    # Independent direct differentiation in the original source variables.
    P = sp.expand(s * pk.subs(k, 1 + s ** 2 * t))
    Q = sp.expand(t * Sm.subs(k, 1 + s ** 2 * t))
    J = sp.Poly(sp.diff(P, s) * sp.diff(Q, t) - sp.diff(P, t) * sp.diff(Q, s), s, t)
    claimed = 1 - (m + 1) * (v / a) ** m
    assert sp.expand(J.as_expr() - claimed.subs(k, 1 + s ** 2 * t)) == 0
    j_support = sorted({power[0] for power, coeff in sp.Poly(J.as_expr() - 1, s, t).terms() if coeff})
    H = sp.Poly(sp.resultant(X - pk, Y - qk, k), X, Y).clear_denoms()[1].primitive()[1]
    D = 3 * m - 1
    assert H.degree(X) == D
    assert sp.expand(H.as_expr().subs({X: pk, Y: qk})) == 0
    terms = []
    for (ix, iy), coeff in H.terms():
        terms.append(dict(s=D - ix + 2 * iy, X=ix, Y=iy, coefficient=str(coeff)))
    assert min(z["s"] for z in terms) == 0
    on_gamma = sorted({z["s"] for z in terms if z["X"] == 0})
    assert min(on_gamma) == D
    boundary = sp.factor(H.as_expr().subs(X, 0))
    quotient = sp.cancel(boundary / ((Y + sp.Rational(1, 4)) * (Y + sp.Rational(m, 4))))
    assert not quotient.free_symbols and quotient != 0
    row = dict(m=m, D=D, first_J_defect=min(j_support), first_boundary_coefficient=min(on_gamma),
               J_support=j_support, boundary_support=on_gamma, Phi_support=terms,
               H=str(H.as_expr()), boundary_factor=str(boundary),
               seconds=round(time.monotonic() - trial_start, 3),
               oracles=["source derivative Jacobian", "eliminant substitution", "boundary factorization"])
    controls.append(row)
    (DATA / "coefficient-controls.json").write_text(json.dumps(controls, indent=2) + "\n")
    print(f"m={m}: J defect {min(j_support)}, boundary coefficient {min(on_gamma)}, terms={len(terms)}", flush=True)

metadata = dict(python=platform.python_version(), sympy=sp.__version__,
                arithmetic="QQ exact", profile_count=len(profiles), control_m=[2, 3, 4, 5, 6],
                seconds=round(time.monotonic() - started, 3),
                script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                scope="Bounded profiles/controls only; the all-m proof belongs to the reviewed input packet.")
(DATA / "trial-metadata.json").write_text(json.dumps(metadata, indent=2) + "\n")
print(json.dumps(metadata), flush=True)
