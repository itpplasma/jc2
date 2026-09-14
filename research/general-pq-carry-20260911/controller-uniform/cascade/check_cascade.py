#!/usr/bin/env python3
"""check_cascade.py: SymPy-only re-verification of a cascade.py transcript.

No flint.  The residual system is rebuilt from the system definition named in
the transcript (the m=3 collapsed family of s-coordinate-reduction.md section 6
retyped below, or the generic symbolic D_j), with sympy.polys ring arithmetic
for the Laurent coefficients and sympy.series for the fractional powers; the
moments I_j are computed by the direct u-series product -[u^1] T F_s F^{-j/m}
(not by the closed double sum used in laurent_flint.py).  Then every step of
the transcript is re-derived on the checker's own polynomials:

  radical    the cited equation (after the earlier substitutions) is one term
             c * U * x^e with U a monomial in the units, x the cited unknown,
             e the cited exponent                        => x = 0
  linear     the cited equation has degree 1 in x, its x-coefficient A is
             c * U, and -B/A agrees with the transcript   => x = -B/A
  resultant  the two cited equations have the same non-unit support {x, y}
             and Res_y(E1, E2) (sympy.resultant) is c * U * x^e
             (Res_y(E1,E2) = P E1 + Q E2 vanishes on V(E1,E2))  => x = 0
  end        the final equation is c * U with c != 0     => contradiction

Substitution of a linear pivot is kept polynomial as A^d E(x -> -B/A) =
sum_e P_e (-B)^e A^(d-e), a unit multiple of the substituted equation.  All
structural claims are invariant under multiplication by a nonzero rational
times a unit monomial, so the checker never needs cascade.py's normalisation.

A transcript that passes with status "empty" is an exact emptiness proof for
that fixed (m, n) with the listed units nonzero, and nothing more.  A transcript
that passes with another status is a verified partial reduction, not a proof
of anything.

--oracle runs the independent moment oracle: for (m,n) = (3,4), (4,5), (5,6)
with symbolic D_j(w) the identity  d/dw I_j = sum_i K_i W^{(-j)}_{i-j+1}, K =
J_{s,w}(F, [F^{n/m}]_+), is checked by direct differentiation of the actual
Jacobian, i.e. equations (3)+(5) of finite-moment-coordinates-all-m.md against
the object they describe, with the moments computed as in this checker.
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from fractions import Fraction
from pathlib import Path

import sympy as S
from sympy import QQ
from sympy.polys.rings import ring

# --------------------------------------------------------------------------
# Laurent elements over a sympy ring: (poly, k) meaning poly / v^k
# --------------------------------------------------------------------------
class LR:
    def __init__(self, R):
        self.R = R
        self.v = R.gens[0]
        self.names = [str(s) for s in R.symbols]

    def lau(self, p, k=0):
        return (p, k)

    def add(self, x, y):
        (p, k), (q, l) = x, y
        m = max(k, l)
        return (p * self.v ** (m - k) + q * self.v ** (m - l), m)

    def sub(self, x, y):
        return self.add(x, self.neg(y))

    def neg(self, x):
        return (-x[0], x[1])

    def mul(self, x, y):
        return (x[0] * y[0], x[1] + y[1])

    def scal(self, c, x):
        return (x[0] * self.R(c), x[1])

    def shift(self, x, d):
        return (x[0] * self.v**d, x[1]) if d >= 0 else (x[0], x[1] - d)

    def v_coeffs(self, x):
        p, k = x
        out = {}
        for mon, c in p.terms():
            j = mon[0] - k
            out.setdefault(j, {})[(0,) + tuple(mon[1:])] = c
        return {j: self.R(d) for j, d in out.items()}

    def v_coeff(self, x, j):
        return self.v_coeffs(x).get(j, self.R(0))

    def primitive(self, x):
        p, k = x
        d = {}
        for mon, c in p.terms():
            j = mon[0] - k
            if j == -1:
                raise ValueError("nonzero residue")
            d[(mon[0] + 1,) + tuple(mon[1:])] = c / (j + 1)
        return (self.R(d), k)


# --------------------------------------------------------------------------
# generic fractional-power series and moments (sympy.series, symbolic D_j)
# --------------------------------------------------------------------------
def generic_series(m, q, upto):
    """{w: Poly in D_0..D_{m-2}} = [u^w] (1 + sum_j D_j u^{m-j})^q, w <= upto."""
    u = S.Symbol("u")
    D = [S.Symbol(f"D{j}") for j in range(m - 1)]
    inner = 1 + sum(D[j] * u ** (m - j) for j in range(m - 1))
    ser = S.series(inner**q, u, 0, upto + 1).removeO()
    ser = S.expand(ser)
    return {w: S.Poly(ser.coeff(u, w), *D) for w in range(upto + 1)}, D


def moment_generic(m, j):
    """I_j = -[u^1] (T F_s F^{-j/m}) as a polynomial in t_1..t_{m-1}, D_0..D_{m-2}."""
    u = S.Symbol("u")
    D = [S.Symbol(f"D{jj}") for jj in range(m - 1)]
    t = {l: S.Symbol(f"t{l}") for l in range(1, m)}
    T = sum(t[l] * u**l for l in range(1, m))
    Fs = m * u ** (1 - m) + sum(i * D[i] * u ** (1 - i) for i in range(1, m - 1))
    inner = 1 + sum(D[jj] * u ** (m - jj) for jj in range(m - 1))
    W = S.series(inner ** S.Rational(-j, m), u, 0, m + 1).removeO()
    prod = S.expand(T * Fs * u**j * W)
    return S.expand(-prod.coeff(u, 1)), D, t


# --------------------------------------------------------------------------
# system rebuild
# --------------------------------------------------------------------------
def m3_collapsed_definition(n):
    """Retyped from s-coordinate-reduction.md section 6 / collapsed_endgame_m3.py."""
    modes = [k for k in range(1, n) if k % 3]
    names = (["v", "alpha", "H", "z", "p1", "p0", "c0", "q2", "q1", "q0", "z0", "r1", "r0", "e0"]
             + [f"c{k}" for k in modes] + ["a1", "a2", "kappa"])
    R, *g = ring(names, QQ)
    G = dict(zip(names, g))
    v = G["v"]
    al, H, z, p1, p0, c0 = (G[x] for x in ("alpha", "H", "z", "p1", "p0", "c0"))
    q2, q1, q0, z0, r1, r0, e0 = (G[x] for x in ("q2", "q1", "q0", "z0", "r1", "r0", "e0"))
    M = -v**3
    N = -v**2 + al * v + H
    B1 = z * v**2 + p1 * v + p0
    B0 = z * v + c0
    C2 = q2 * v**2 + q1 * v + q0
    C1 = z0 * v**2 + r1 * v + r0
    C0 = z0 * v + e0
    F2 = 3 * M**2 * N + M * B1 + C2
    F1 = 3 * M * N**2 + M * B0 + N * B1 + C1
    F0 = N**3 + N * B0 + C0
    L = LR(R)
    third = S.Rational(1, 3)
    D1 = L.add(L.lau(-F1, 3), L.lau(F2 * F2 * R(-third), 12))
    D0 = L.add(L.add(L.lau(F0, 0), L.lau(F1 * F2 * R(third), 9)), L.lau(F2**3 * R(S.Rational(2, 27)), 18))
    T0 = L.lau(F2 * R(third), 6)
    return dict(R=R, L=L, names=names, m=3, n=n, modes=modes, D={1: D1, 0: D0}, T0=T0,
                a_names=["a1", "a2"], G=G)


def generic_definition(m, n, pole_bounds, t0_bounds):
    modes = [k for k in range(1, n) if k % m]
    names = ["v"]
    for j in range(m - 1):
        lo, hi = pole_bounds[j]
        names += [f"d{j}_{i}".replace("-", "m") for i in range(lo, hi + 1)]
    if t0_bounds:
        lo, hi = t0_bounds
        names += [f"T0_{i}".replace("-", "m") for i in range(lo, hi + 1)]
    names += [f"c{k}" for k in modes] + [f"a{l}" for l in range(1, m)] + ["alpha", "kappa"]
    R, *g = ring(names, QQ)
    G = dict(zip(names, g))
    L = LR(R)
    D = {}
    for j in range(m - 1):
        lo, hi = pole_bounds[j]
        acc = (R(0), 0)
        for i in range(lo, hi + 1):
            acc = L.add(acc, L.shift((G[f"d{j}_{i}".replace("-", "m")], 0), i))
        D[j] = acc
    T0 = (R(0), 0)
    if t0_bounds:
        lo, hi = t0_bounds
        for i in range(lo, hi + 1):
            T0 = L.add(T0, L.shift((G[f"T0_{i}".replace("-", "m")], 0), i))
    return dict(R=R, L=L, names=names, m=m, n=n, modes=modes, D=D, T0=T0,
                a_names=[f"a{l}" for l in range(1, m)], G=G)


def eval_dpoly(defn, poly, Dsyms, dpow):
    """Polynomial in the D symbols -> Laurent element with the explicit D_j."""
    L, R = defn["L"], defn["R"]
    acc = (R(0), 0)
    for mon, c in poly.terms():
        term = (R(S.Rational(c)), 0)
        for j, e in enumerate(mon):
            if e:
                term = L.mul(term, dpow[j][e])
        acc = L.add(acc, term)
    return acc


def build_system(defn):
    m, n, R, L, G = defn["m"], defn["n"], defn["R"], defn["L"], defn["G"]
    ks = list(defn["modes"]) + [n]
    gen = {k: generic_series(m, S.Rational(k, m), k + m - 1)[0] for k in ks}
    maxdeg = [0] * (m - 1)
    for k in ks:
        for l in range(1, m):
            for mon in gen[k][k + l].monoms():
                for j, e in enumerate(mon):
                    maxdeg[j] = max(maxdeg[j], e)
    Wgen = {j: generic_series(m, S.Rational(-j, m), m)[0] for j in range(1, m)}
    for j in Wgen:
        for w in Wgen[j]:
            for mon in Wgen[j][w].monoms():
                for jj, e in enumerate(mon):
                    maxdeg[jj] = max(maxdeg[jj], e)
    dpow = {}
    for j in range(m - 1):
        lst = [(R(1), 0)]
        for _ in range(maxdeg[j]):
            lst.append(L.mul(lst[-1], defn["D"][j]))
        dpow[j] = lst
    tails = {}
    for l in range(1, m):
        acc = eval_dpoly(defn, gen[n][n + l], None, dpow)
        for k in defn["modes"]:
            part = eval_dpoly(defn, gen[k][k + l], None, dpow)
            acc = L.add(acc, (part[0] * G[f"c{k}"], part[1]))
        tails[l] = acc
    # sources: a = -kappa v^-6, b = -kappa (w/M - T0/M^2), M = -v^3, w = v + alpha
    kap, al, v = G["kappa"], G["alpha"], G["v"]
    a_src = (-kap, 6)
    wM = (-(v + al), 3)
    b_src = L.scal(-1, L.mul((kap, 0), L.sub(wM, L.shift(defn["T0"], -6))))
    src = {1: b_src, 2: a_src}
    eqs = {}
    for l in range(1, m):
        j = m - l
        Ij, Dsy, tsy = moment_generic(m, j)
        # substitute t_l -> tails, D_i -> D
        Ipoly = S.Poly(Ij, *[tsy[ll] for ll in range(1, m)], *Dsy)
        I = (R(0), 0)
        for mon, c in Ipoly.terms():
            term = (R(S.Rational(c)), 0)
            for ll in range(1, m):
                for _ in range(mon[ll - 1]):
                    term = L.mul(term, tails[ll])
            for jj in range(m - 1):
                e = mon[m - 1 + jj]
                if e:
                    term = L.mul(term, dpow[jj][e])
            I = L.add(I, term)
        s = src.get(j, (R(0), 0))
        res = L.v_coeff(s, -1)
        if res != 0:
            eqs[(l, "res")] = res
            s = L.sub(s, (res, 1))
        P = L.primitive(s)
        E = L.scal(S.Rational(-1, m), L.sub(I, P))
        E = L.sub(E, (G[defn["a_names"][l - 1]], 0))
        for vp, co in L.v_coeffs(E).items():
            if co != 0:
                eqs[(l, vp)] = co
    return eqs, tails


# --------------------------------------------------------------------------
# structural tests on ring polynomials
# --------------------------------------------------------------------------
class Verifier:
    def __init__(self, defn, eqs, units, sets):
        self.defn = defn
        self.R = defn["R"]
        self.names = defn["names"]
        self.idx = {nm: i for i, nm in enumerate(self.names)}
        self.units = list(units)
        self.unit_idx = {self.idx[u] for u in self.units}
        self.cur = dict(eqs)
        for nm, val in sets.items():
            x = self.R.gens[self.idx[nm]]
            for key in self.cur:
                self.cur[key] = self.cur[key].subs(x, self.R(S.Rational(val)))

    def nonunit_support(self, E):
        degs = E.degrees()
        return tuple(i for i in range(1, len(self.names)) if degs[i] and i not in self.unit_idx)

    def is_unit_monomial(self, A):
        return len(A.terms()) == 1 and not self.nonunit_support(A)

    def sub_zero(self, i):
        x = self.R.gens[i]
        for key in list(self.cur):
            E = self.cur[key]
            if E and E.degrees()[i]:
                self.cur[key] = E.subs(x, 0)

    def sub_linear(self, i, A, B):
        x = self.R.gens[i]
        negB = -B
        for key in list(self.cur):
            E = self.cur[key]
            if not E:
                continue
            d = E.degrees()[i]
            if d == 0:
                continue
            P = {}
            for mon, c in E.terms():
                e = mon[i]
                mm = list(mon)
                mm[i] = 0
                P.setdefault(e, {})[tuple(mm)] = c
            acc = self.R(0)
            for e, dct in P.items():
                acc += self.R(dct) * negB**e * A ** (d - e)
            self.cur[key] = acc

    def as_expr(self, E):
        return E.as_expr()


def canonical_hash(terms):
    """Same normalized-polynomial hash as cascade.canonical_hash (duplicated on
    purpose: the checker imports nothing from the flint side)."""
    import hashlib
    from math import gcd, lcm
    d = {tuple(m)[1:]: Fraction(int(c.numerator), int(c.denominator)) for m, c in terms}
    L = 1
    for c in d.values():
        L = lcm(L, c.denominator)
    g = 0
    for c in d.values():
        g = gcd(g, (c * L).numerator)
    lead = max(d)
    sgn = 1 if d[lead] > 0 else -1
    txt = ";".join(f"{','.join(map(str, k))}:{(c * L * sgn) // g}" for k, c in sorted(d.items()))
    return hashlib.sha256(txt.encode()).hexdigest()


def parse_key(k):
    return (int(k[0]), k[1] if k[1] == "res" else int(k[1]))


def check_transcript(path, log=print, oracle=False, transcript=None):
    t0 = time.time()
    T = transcript if transcript is not None else json.loads(Path(path).read_text())
    sysdef = T["system"]
    units = sysdef.get("units", [])
    sets = {k: Fraction(v) for k, v in sysdef.get("sets", {}).items()}
    if sysdef.get("preset") == "m3-collapsed":
        defn = m3_collapsed_definition(sysdef["n"])
    elif sysdef.get("generic"):
        pb = {int(j): tuple(b) for j, b in sysdef["pole_bounds"].items()}
        t0b = tuple(sysdef["t0_bounds"]) if sysdef.get("t0_bounds") else None
        defn = generic_definition(sysdef["m"], sysdef["n"], pb, t0b)
    else:
        raise SystemExit("unknown system definition in transcript")
    m, n = defn["m"], defn["n"]
    log(f"== check_cascade: {path}")
    log(f"   system (m,n)=({m},{n}); units {units}; sets {dict(sets) or '-'}")
    if defn["names"][1:] != sysdef["unknowns"]:
        log(f"   FAIL: unknown names differ: {defn['names'][1:]} vs {sysdef['unknowns']}")
        return False
    eqs, tails = build_system(defn)
    tb = time.time() - t0
    ids_mine = sorted((parse_key(k) for k in eqs), key=lambda k: (k[0], -(10**9) if k[1] == "res" else k[1]))
    ids_tr = sorted((parse_key(k) for k in T["equations"]["ids"]), key=lambda k: (k[0], -(10**9) if k[1] == "res" else k[1]))
    log(f"   rebuilt {len(eqs)} coefficient equations in {tb:.1f}s (SymPy rings); "
        f"equation ids {'MATCH' if ids_mine == ids_tr else 'DIFFER'} the transcript's {len(ids_tr)}")
    if ids_mine != ids_tr:
        log(f"   FAIL: id sets differ: only mine {set(ids_mine) - set(ids_tr)}, only transcript {set(ids_tr) - set(ids_mine)}")
        return False
    hashes = T["equations"].get("hashes")
    if hashes:
        bad = [k for k, p in eqs.items() if hashes.get(f"{k[0]},{k[1]}") != canonical_hash(p.terms())]
        log(f"   normalized coefficient hashes of all {len(eqs)} equations {'MATCH' if not bad else 'DIFFER: ' + str(bad[:5])} the transcript's")
        if bad:
            return False
    V = Verifier(defn, {parse_key(list(k)) if not isinstance(k, tuple) else k: p for k, p in eqs.items()}, units, sets)
    ok = True
    for rec in T["steps"]:
        key = parse_key(rec["eq"])
        kind = rec["type"]
        x = rec["unknown"]
        ix = V.idx[x]
        E = V.cur[key]
        if kind == "radical":
            terms = E.terms()
            good = (len(terms) == 1 and V.nonunit_support(E) == (ix,) and terms[0][0][ix] == rec["exponent"])
            log(f"   step {rec['step']:3d} radical   {key}: {'ok' if good else 'FAIL'}  {E.as_expr() if len(terms) <= 3 else str(len(terms)) + ' terms'} => {x} = 0")
            if not good:
                ok = False
                break
            V.sub_zero(ix)
        elif kind == "linear":
            d = E.degrees()[ix]
            xg = V.R.gens[ix]
            B = E.subs(xg, 0)
            A = (E - B)
            good = d == 1 and A != 0
            if good:
                # A = coefficient of x: divide the monomials by x
                Ad = {}
                for mon, c in A.terms():
                    mm = list(mon)
                    assert mm[ix] == 1
                    mm[ix] = 0
                    Ad[tuple(mm)] = c
                A = V.R(Ad)
                good = V.is_unit_monomial(A)
            if good:
                # compare -B/A with the transcript's value: B_t * A == B * A_t
                loc = {nm: S.Symbol(nm) for nm in V.names}
                At = V.R(S.sympify(rec["coefficient"], locals=loc))
                Bt = V.R(S.sympify(rec["rest"], locals=loc))
                good = (Bt * A - B * At) == 0
            log(f"   step {rec['step']:3d} linear    {key}: {'ok' if good else 'FAIL'}  degree_{x} = {d}, "
                f"coefficient {A.as_expr() if good else '?'}, value agrees with transcript: {good}")
            if not good:
                ok = False
                break
            V.sub_linear(ix, A, B)
        elif kind == "resultant":
            key2 = parse_key(rec["eq2"])
            E2 = V.cur[key2]
            iy = V.idx[rec["eliminated_var"]]
            sup = tuple(sorted((ix, iy)))
            good = V.nonunit_support(E) == sup and V.nonunit_support(E2) == sup
            Rr = None
            if good:
                ysym = S.Symbol(V.names[iy])
                Rr = S.expand(S.resultant(E.as_expr(), E2.as_expr(), ysym))
                Rp = V.R(Rr)
                terms = Rp.terms()
                good = (len(terms) == 1 and V.nonunit_support(Rp) == (ix,) and terms[0][0][ix] == rec["exponent"])
            log(f"   step {rec['step']:3d} resultant {key} & {key2}: {'ok' if good else 'FAIL'}  "
                f"support {[V.names[i] for i in sup]}, Res_{V.names[iy]} = {Rr} => {x} = 0")
            if not good:
                ok = False
                break
            V.sub_zero(ix)
        else:
            log(f"   step {rec['step']}: unknown type {kind}")
            ok = False
            break
    status = T["result"]["status"]
    if ok and status == "empty":
        fk = parse_key(T["result"]["final"]["eq"])
        E = V.cur[fk]
        terms = E.terms()
        good = len(terms) == 1 and not V.nonunit_support(E) and terms[0][1] != 0
        log(f"   final {fk}: {E.as_expr()} = 0 is {'a contradiction with units ' + str(units) + ' nonzero: ok' if good else 'NOT a contradiction: FAIL'}")
        ok = ok and good
    elif ok:
        live = [k for k, E in V.cur.items() if E != 0]
        log(f"   transcript status {status!r}: {len(live)} equations remain nonzero on the checker's side; "
            "the verified steps are a partial reduction, NOT an emptiness proof")
    dt = time.time() - t0
    if ok and status == "empty":
        log(f"   PASS ({dt:.1f}s). This transcript is an exact emptiness proof for the fixed (m,n) = ({m},{n}) "
            f"system with {units} nonzero" + (f" and {dict(sets)}" if sets else "") + ", and nothing more.")
    elif ok:
        log(f"   PASS-PARTIAL ({dt:.1f}s): every step verified; no emptiness claim.")
    else:
        log(f"   FAIL ({dt:.1f}s)")
    if oracle:
        ok = moment_oracle(log) and ok
    return ok


# --------------------------------------------------------------------------
# independent moment oracle: d/dw I_j against the actual Jacobian rows
# --------------------------------------------------------------------------
def moment_oracle(log=print, cases=((3, 4), (4, 5), (5, 6))):
    w, s, u = S.symbols("w s u")
    allok = True
    for m, n in cases:
        t0 = time.time()
        D = {j: S.Function(f"D{j}")(w) for j in range(m - 1)}
        F = s**m + sum(D[j] * s**j for j in range(m - 1))
        inner = 1 + sum(D[j] * u ** (m - j) for j in range(m - 1))
        N = n + m + 2
        ser = S.series(inner ** S.Rational(n, m), u, 0, N + 1).removeO()
        Sfull = S.expand(ser * u ** (-n))
        Gp = sum(Sfull.coeff(u, -k) * s**k for k in range(0, n + 1))
        tails = {l: S.expand(Sfull.coeff(u, l)) for l in range(1, m)}
        J = S.Poly(S.expand(S.diff(F, s) * S.diff(Gp, w) - S.diff(F, w) * S.diff(Gp, s)), s)
        assert J.degree() <= m - 2
        K = {i: J.coeff_monomial(s**i) for i in range(m - 1)}
        ok = True
        for j in range(1, m):
            Ij, Dsy, tsy = moment_generic(m, j)
            Ij = Ij.subs({tsy[l]: tails[l] for l in range(1, m)}).subs({Dsy[jj]: D[jj] for jj in range(m - 1)})
            lhs = S.diff(Ij, w)
            Wj = S.series(inner ** S.Rational(-j, m), u, 0, m + 1).removeO()
            rhs = sum(K[i] * Wj.coeff(u, i - j + 1) for i in range(j - 1, m - 1))
            ok = ok and S.simplify(S.expand(lhs - rhs)) == 0
        log(f"   oracle (m,n)=({m},{n}): d/dw I_j == sum_i K_i W_(i-j+1) for j=1..{m-1}: {'ok' if ok else 'FAIL'} ({time.time()-t0:.1f}s)")
        allok = allok and ok
    return allok


def selftest(path, log=print):
    """Behavioural oracle for the checker itself: tampered copies of a passing
    transcript must FAIL.  Returns True when every tampered copy fails."""
    import copy
    base = json.loads(Path(path).read_text())
    quiet = lambda *a, **k: None
    assert check_transcript(path, log=quiet, transcript=copy.deepcopy(base)), "base transcript must pass"
    muts = []
    steps = base["steps"]
    rad = next(i for i, r in enumerate(steps) if r["type"] == "radical")
    other = next(u for u in base["system"]["unknowns"] if u != steps[rad]["unknown"] and u not in base["system"]["units"])
    t = copy.deepcopy(base); t["steps"][rad]["unknown"] = other; muts.append(("radical step names another unknown", t))
    t = copy.deepcopy(base); t["steps"][rad]["exponent"] += 1; muts.append(("radical step cites a wrong exponent", t))
    t = copy.deepcopy(base); t["steps"][rad]["eq"] = [t["steps"][rad]["eq"][0], t["steps"][rad]["eq"][1] + 1]; muts.append(("radical step cites the wrong equation", t))
    lin = [i for i, r in enumerate(steps) if r["type"] == "linear"]
    if lin:
        t = copy.deepcopy(base); t["steps"][lin[0]]["rest"] = "(" + t["steps"][lin[0]]["rest"] + ")+1"; muts.append(("linear step with a tampered value", t))
    res = [i for i, r in enumerate(steps) if r["type"] == "resultant"]
    if res:
        i = res[0]
        t = copy.deepcopy(base); t["steps"] = steps[:rad + 1] + [steps[i]] + steps[rad + 1:i] + steps[i + 1:]
        muts.append(("resultant step moved before its enabling substitutions", t))
    if base["result"]["status"] == "empty":
        t = copy.deepcopy(base); t["steps"] = steps[:-1]; muts.append(("last step dropped, emptiness still claimed", t))
        t = copy.deepcopy(base); t["result"]["final"]["eq"] = steps[-1]["eq"]; muts.append(("final equation replaced by an already used one", t))
    allok = True
    for name, t in muts:
        try:
            r = check_transcript(path, log=quiet, transcript=t)
        except Exception as e:  # a tampered transcript may also crash the checker: counts as rejection
            r = False
        log(f"   selftest: {name}: {'rejected (ok)' if not r else 'ACCEPTED (checker defect)'}")
        allok = allok and not r
    return allok


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("transcripts", nargs="*")
    ap.add_argument("--oracle", action="store_true", help="run the symbolic moment oracle for (3,4),(4,5),(5,6)")
    ap.add_argument("--selftest", action="store_true", help="tampered copies of each given transcript must be rejected")
    args = ap.parse_args(argv)
    allok = True
    if args.oracle and not args.transcripts:
        allok = moment_oracle()
    for p in args.transcripts:
        if args.selftest:
            print(f"== selftest on {p}")
            allok = selftest(p) and allok
        else:
            allok = check_transcript(p, oracle=args.oracle) and allok
    print("ALL PASS" if allok else "SOME FAIL")
    return 0 if allok else 1


if __name__ == "__main__":
    sys.exit(main())
