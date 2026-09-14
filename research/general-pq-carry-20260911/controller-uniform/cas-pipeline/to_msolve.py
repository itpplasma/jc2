#!/usr/bin/env python3
"""to_msolve.py -- msolve input files with INTEGER coefficients for the m=3 systems.

Technical package T9 (PLAN section 4).  SymPy's Groebner engine is not the tool
for these systems; msolve and Singular are.  This script is the single converter
from the saved coefficient systems and from the collapsed endgame family to the
msolve input format, plus an independent re-parsing verifier.

msolve input format written here

    <v1>,<v2>,...,<vk>        variables, comma separated
    <characteristic>          0 or a prime
    <poly1>,                  one polynomial per line, comma separated,
    <poly2>,                  expanded, integer coefficients, `^` for powers
    <polyk>                   no trailing comma on the last one

Targets
    full_m3n4              formal/m3/full_m3n4.json          168 eqs, 62 vars
    reduced_m3n4           formal/m3/reduced_m3n4.json        91 eqs, 35 vars
    final_reduced_m3n4     formal/m3/final_reduced_m3n4.json  84 eqs, 32 vars
    reduced_m3n5_formulas  formal/m3/reduced_m3n5_formulas.json, row level:
                           the eight residual rows N_i - rhs_i in the abstract
                           variables r,A0,A1,A2,W,Y,U,Z,X,V,lambda4,lambda1
                           plus eta*kappa-1 (16 variables).  The coefficient
                           budgets of the file are NOT imposed in this target.
    reduced_m3n5           the same file with the coefficient budgets of its
                           `coefficient_budgets` field substituted and the rows
                           expanded in r: the (3,5) analogue of full_m3n4.
                           Slow (minutes); use --expand-timeout to bound it.
    collapsed_m3n<N>       the collapsed endgame family of
                           s-coordinate-reduction.md section 4 for m=3 and the
                           given n, rebuilt here from the definitions (an
                           independent implementation of
                           controller-uniform/collapsed_endgame_m3.py); with
                           --cross-check the result is compared, generator by
                           generator up to nonzero rational factors, against
                           that script's own output in ~/data/jc2-scratch/m3.

Usage

    python3 to_msolve.py <target> [--char 0|<prime>] [--out FILE] [--verify]
    python3 to_msolve.py collapsed_m3n4 --char 0 --out /tmp/x.ms --verify
    python3 to_msolve.py final_reduced_m3n4 --char 32003 --verify
    python3 to_msolve.py --verify-only FILE.ms --target <target>

    --char          characteristic line of the output (default 0).  The written
                    polynomials always have integer coefficients and are the
                    same for every characteristic; only the second line changes.
    --out           output file (default ~/data/jc2-scratch/m3/t9/<target>_<char>.ms)
    --normalize     primitive (default: integer coefficients, content 1) or lcm
                    (multiply by the lcm of the denominators only)
    --verify        after writing, re-read the file with the independent parser
                    below and check it against the source system
    --verify-points K  additional random-point checks per polynomial (default 1)
    --no-index      do not write the <out>.index.json sidecar (tags, multipliers)

Verification (--verify).  The written file is read back by `parse_ms_file`,
a self-contained scanner that knows only the msolve grammar and shares no data
structure, dictionary or code path with the writer: it re-reads the variable
line, the characteristic line and every polynomial as a plain
{monomial exponent tuple: int} map.  For every polynomial it then checks

  1. all coefficients are integers and, under --normalize primitive, the
     content is 1 and the multiplier is positive;
  2. parsed_i == lambda_i * source_i exactly as elements of QQ[vars], with
     lambda_i recomputed from the parsed data alone, never taken from the
     writer, and lambda_i equal to the cleared denominator recorded for the
     writer's own bookkeeping;
  3. parsed_i and lambda_i * source_i agree at --verify-points random integer
     points, evaluated through SymPy's own expression arithmetic on the source
     side and through plain Python integer arithmetic on the parsed side.

A failure of any of these aborts with a nonzero exit status.

Scope note.  This converter changes no mathematics.  Emptiness reported by
msolve for one of these files is a statement about that fixed system only
(AGENTS.md, Evidence discipline).
"""

import argparse
import json
import math
import random
import re
import sys
import time
from fractions import Fraction
from pathlib import Path

import sympy as S
from sympy.polys.rings import ring

HERE = Path(__file__).resolve().parent
M3 = HERE.parent.parent / "formal" / "m3"
SCRATCH = Path.home() / "data" / "jc2-scratch" / "m3"
DEFAULT_OUT = SCRATCH / "t9"

JSON_TARGETS = {
    "full_m3n4": "full_m3n4.json",
    "reduced_m3n4": "reduced_m3n4.json",
    "final_reduced_m3n4": "final_reduced_m3n4.json",
}


# --------------------------------------------------------------------------
# source systems
# --------------------------------------------------------------------------

def sympify_over(text, names):
    """Parse one stored polynomial string over the declared variable names."""
    expr = S.sympify(text, locals={n: S.Symbol(n) for n in names})
    extra = {str(s) for s in expr.free_symbols} - set(names)
    if extra:
        raise ValueError(f"undeclared symbols {sorted(extra)} in {text[:60]!r}")
    return expr


def load_json_system(target):
    data = json.loads((M3 / JSON_TARGETS[target]).read_text())
    names = list(data["variables"])
    polys = [(tag, sympify_over(text, names))
             for tag, text in data["polynomials"].items()]
    return names, polys, data.get("scope", "")


def load_m3n5_formulas():
    """Row level: N_i - rhs_i in the abstract variables, plus eta*kappa-1."""
    data = json.loads((M3 / "reduced_m3n5_formulas.json").read_text())
    names = list(data["variables"]) + ["eta"]
    polys = []
    for i, (row, rhs) in enumerate(zip(data["N"], data["shifted_rhs"]), 1):
        expr = S.expand(sympify_over(row, names) - sympify_over(rhs + "+0", names + ["a"]))
        polys.append((f"N{i}", expr))
    polys.append(("nonzero", sympify_over("eta*kappa-1", names)))
    extra = set()
    for _, e in polys:
        extra |= {str(s) for s in e.free_symbols}
    missing = sorted(extra - set(names))
    if missing:                      # rhs row 8 carries the budget symbol a
        names = names + missing
    return names, polys, data["scope"] + " [row level, coefficient budgets not imposed]"


def m3n5_budget_names():
    """Coefficient variables of the (3,5) system, in the (3,4) naming convention."""
    names = ["a", "b", "d", "e", "f", "g", "h"]
    for pre, count in (("w", 5), ("y", 6), ("u", 8), ("z", 9), ("x", 10), ("v", 12)):
        names += [f"{pre}{i}" for i in range(count)]
    names += ["lambda4", "lambda1", "nu1", "nu2", "kappa", "eta"]
    return names


def load_m3n5_expanded(timeout=None):
    """Substitute the coefficient budgets and expand the rows in r."""
    data = json.loads((M3 / "reduced_m3n5_formulas.json").read_text())
    names = m3n5_budget_names()
    CR, *gens = ring(",".join(names), S.QQ)
    by = dict(zip(names, gens))
    RR, rr = ring("r", CR)

    def budget(prefix, deg):
        return sum((RR(by[f"{prefix}{i}"]) * rr ** i for i in range(deg + 1)), RR.zero)

    values = {
        "r": rr,
        "A2": RR(by["a"]) * rr - RR.one,
        "A1": RR(by["b"]) * rr ** 2 + RR(by["d"]) * rr + RR(by["a"]),
        "A0": RR(by["e"]) * rr ** 3 + RR(by["f"]) * rr ** 2 + RR(by["g"]) * rr + RR(by["h"]),
        "W": budget("w", 4), "Y": budget("y", 5), "U": budget("u", 7),
        "Z": budget("z", 8), "X": budget("x", 9), "V": budget("v", 11),
        "lambda4": RR(by["lambda4"]), "lambda1": RR(by["lambda1"]),
        "nu1": RR(by["nu1"]), "nu2": RR(by["nu2"]), "kappa": RR(by["kappa"]),
        "a": RR(by["a"]),
    }
    gen_syms = [S.Symbol(k) for k in values]

    def evaluate(expr):
        num, den = S.fraction(S.together(expr))
        if not den.is_Integer:
            raise ValueError(f"non-integer denominator {den}")
        out = RR.zero
        poly = S.Poly(S.expand(num), *gen_syms)
        cache = {k: [RR.one] for k in values}
        for mon, coeff in poly.terms():
            term = RR(S.Rational(coeff))
            for k, power in zip(values, mon):
                pw = cache[k]
                while len(pw) <= power:
                    pw.append(pw[-1] * values[k])
                term *= pw[power]
            out += term
        return out / S.Rational(den)

    started = time.time()
    polys = []
    for i, (row, rhs) in enumerate(zip(data["N"], data["shifted_rhs"]), 1):
        expr = sympify_over(row, list(values)) - sympify_over(rhs + "+0", list(values))
        val = evaluate(expr)
        for mon, coeff in sorted(val.items()):
            if coeff:
                polys.append((f"N{i}_r{mon[0]}", coeff.as_expr()))
        print(f"  row {i}: r-degree {val.degree()}, "
              f"{len(val)} coefficient equations, {time.time() - started:.1f}s",
              file=sys.stderr, flush=True)
        if timeout and time.time() - started > timeout:
            raise TimeoutError(f"budget expansion exceeded {timeout}s at row {i}")
    polys.append(("nonzero", (by["eta"] * by["kappa"] - CR.one).as_expr()))
    return names, polys, data["scope"] + " [coefficient budgets substituted, expanded in r]"


# --------------------------------------------------------------------------
# the collapsed endgame family, rebuilt from its definition
# --------------------------------------------------------------------------

def collapsed_system(n):
    """The collapsed m=3 endgame system of s-coordinate-reduction.md section 4.

    v = w - alpha, M = -v^3, A = rM + N with N = -v^2 + alpha v + H,
    B = r B1 + B0, B1 = z v^2 + p1 v + p0, B0 = z v + c0,
    C = r^2 C2 + r C1 + C0, C2 = q2 v^2 + q1 v + q0, C1 = z0 v^2 + r1 v + r0,
    C0 = z0 v + e0.  With F = A^3 + A B + C = M^3 r^3 + F2 r^2 + F1 r + F0 and
    the Tschirnhaus shift s = M r + F2/(3 M^2), F = s^3 + D1 s + D0 where
        D1 = Dh1 / (3 v^12),   Dh1 = -3 F1 v^9 - F2^2,
        D0 = Dh0 / (27 v^18),  Dh0 = 27 F0 v^18 + 9 F1 F2 v^9 + 2 F2^3.
    The two residual equations are t_l = rhs_l, l = 1, 2, where
        t_l = [s^-l] ( F^(n/3) + sum_{k<n, 3 not| k} c_k F^(k/3) ),
    3 t_1' = kappa v^-6 and 3 t_2' = kappa (w/M - T0/M^2), w = v + alpha.
    Every coefficient of every power of v in t_l - rhs_l is one generator;
    eta*kappa - 1 is appended.

    The tail coefficients are taken here from the exact multinomial expansion
    (1 + D1 u^2 + D0 u^3)^(k/3) = sum_i binom(k/3,i) sum_{a+b=i} binom(i,a)
    D1^a D0^b u^(2a+3b), i.e. [u^(k+l)] = sum_{2a+3b=k+l} binom(k/3,a+b)
    binom(a+b,a) D1^a D0^b, rather than from a series expansion.
    """
    modes = [k for k in range(1, n) if k % 3]
    names = (["v", "alpha", "H", "z", "p1", "p0", "c0", "q2", "q1", "q0",
              "z0", "r1", "r0", "e0"] + [f"c{k}" for k in modes]
             + ["a1", "a2", "kappa"])
    R, *gens = ring(",".join(names), S.QQ)
    g = dict(zip(names, gens))
    v = g["v"]

    # Laurent elements are pairs (p, k) standing for p / v^k with p in R.
    def ladd(x, y):
        (p, k), (q, l) = x, y
        m = max(k, l)
        return (p * v ** (m - k) + q * v ** (m - l), m)

    def lmul(x, y):
        return (x[0] * y[0], x[1] + y[1])

    def lscale(c, x):
        return (x[0] * R(S.Rational(c)), x[1])

    al, H, z = g["alpha"], g["H"], g["z"]
    p1, p0, c0 = g["p1"], g["p0"], g["c0"]
    q2, q1, q0 = g["q2"], g["q1"], g["q0"]
    z0, r1, r0, e0 = g["z0"], g["r1"], g["r0"], g["e0"]
    a1, a2, kap = g["a1"], g["a2"], g["kappa"]

    M = -v ** 3
    N = -v ** 2 + al * v + H
    B1 = z * v ** 2 + p1 * v + p0
    B0 = z * v + c0
    C2 = q2 * v ** 2 + q1 * v + q0
    C1 = z0 * v ** 2 + r1 * v + r0
    C0 = z0 * v + e0
    F2 = 3 * M ** 2 * N + M * B1 + C2
    F1 = 3 * M * N ** 2 + M * B0 + N * B1 + C1
    F0 = N ** 3 + N * B0 + C0
    Dh1 = -3 * F1 * v ** 9 - F2 ** 2
    Dh0 = 27 * F0 * v ** 18 + 9 * F1 * F2 * v ** 9 + 2 * F2 ** 3
    D1 = (Dh1 * R(S.Rational(1, 3)), 12)
    D0 = (Dh0 * R(S.Rational(1, 27)), 18)

    def tail(k, l):
        """[s^-l] F^(k/3) as a Laurent element in v, F monic of degree 3 in s."""
        acc = (R.zero, 0)
        for b in range(0, (k + l) // 3 + 1):
            rest = k + l - 3 * b
            if rest < 0 or rest % 2:
                continue
            a = rest // 2
            coeff = S.binomial(S.Rational(k, 3), a + b) * S.binomial(a + b, a)
            if coeff == 0:
                continue
            term = (R(S.Rational(coeff)), 0)
            for _ in range(a):
                term = lmul(term, D1)
            for _ in range(b):
                term = lmul(term, D0)
            acc = ladd(acc, term)
        return acc

    t1 = tail(n, 1)
    t2 = tail(n, 2)
    for k in modes:
        ck = g[f"c{k}"]
        x = tail(k, 1)
        t1 = ladd(t1, (x[0] * ck, x[1]))
        y = tail(k, 2)
        t2 = ladd(t2, (y[0] * ck, y[1]))

    # 3 t_1' = kappa v^-6  =>  t_1 = a1 - kappa v^-5 / 15
    rhs1 = ladd((a1, 0), (kap * R(S.Rational(-1, 15)), 5))
    # 3 t_2' = kappa (w/M - T0/M^2), w = v + alpha, T0 = F2/(3 M^2)
    #  => t_2 = a2 + kappa/(3 v) + kappa alpha/(6 v^2)
    #           - (kappa/9) sum_j [v^j] F2 * v^(j-11)/(j-11)
    rhs2 = ladd((a2, 0), (kap * R(S.Rational(1, 3)), 1))
    rhs2 = ladd(rhs2, (kap * al * R(S.Rational(1, 6)), 2))
    for mon, coeff in F2.terms():
        j = mon[0]
        if j == 11:
            raise AssertionError("resonant v^11 term in F2")
        stripped = R({tuple([0] + list(mon[1:])): coeff})
        rhs2 = ladd(rhs2, (stripped * kap * R(S.Rational(-1, 9))
                           * R(S.Rational(1, j - 11)), 11 - j))

    polys = []
    for label, E in (("E1", ladd(t1, lscale(-1, rhs1))),
                     ("E2", ladd(t2, lscale(-1, rhs2)))):
        p, _k = E
        by_v = {}
        for mon, coeff in p.terms():
            by_v.setdefault(mon[0], {})[tuple([0] + list(mon[1:]))] = coeff
        for j in sorted(by_v):
            polys.append((f"{label}_v{j}", R(by_v[j]).as_expr()))
    out_names = names[1:] + ["eta"]
    eta, kappa = S.Symbol("eta"), S.Symbol("kappa")
    polys.append(("nonzero", eta * kappa - 1))
    scope = (f"collapsed m=3 endgame, n={n}, s-coordinate-reduction.md section 4; "
             f"{len(polys)} generators in {len(out_names)} variables")
    return out_names, polys, scope


def load_system(target, expand_timeout=None):
    if target in JSON_TARGETS:
        return load_json_system(target)
    if target == "reduced_m3n5_formulas":
        return load_m3n5_formulas()
    if target == "reduced_m3n5":
        return load_m3n5_expanded(expand_timeout)
    m = re.fullmatch(r"collapsed_m3n(\d+)", target)
    if m:
        return collapsed_system(int(m.group(1)))
    raise SystemExit(f"unknown target {target!r}")


# --------------------------------------------------------------------------
# writer
# --------------------------------------------------------------------------

def as_int_terms(expr, names, normalize):
    """(list of (exponent tuple, int), multiplier) for one source polynomial."""
    poly = S.Poly(expr, *[S.Symbol(n) for n in names])
    terms = [(mon, S.Rational(coeff)) for mon, coeff in poly.terms() if coeff]
    if not terms:
        return [], S.Integer(1)
    lcm = 1
    for _, c in terms:
        lcm = math.lcm(lcm, int(c.q))
    ints = [(mon, int(c * lcm)) for mon, c in terms]
    mult = S.Integer(lcm)
    if normalize == "primitive":
        content = 0
        for _, c in ints:
            content = math.gcd(content, abs(c))
        if content > 1:
            ints = [(mon, c // content) for mon, c in ints]
            mult = S.Rational(lcm, content)
    return ints, mult


def term_string(mon, coeff, names):
    factors = []
    for name, e in zip(names, mon):
        if e == 1:
            factors.append(name)
        elif e > 1:
            factors.append(f"{name}^{e}")
    if not factors:
        return str(coeff)
    if coeff == 1:
        return "*".join(factors)
    if coeff == -1:
        return "-" + "*".join(factors)
    return str(coeff) + "*" + "*".join(factors)


def poly_string(ints, names):
    if not ints:
        return "0"
    out = []
    for mon, coeff in sorted(ints, key=lambda t: t[0], reverse=True):
        s = term_string(mon, coeff, names)
        out.append(s if (not out or s.startswith("-")) else "+" + s)
    return "".join(out)


def write_ms(path, names, polys, char, normalize):
    lines, index = [], []
    for tag, expr in polys:
        ints, mult = as_int_terms(expr, names, normalize)
        if not ints:
            print(f"  note: generator {tag} is identically zero, dropped",
                  file=sys.stderr)
            continue
        lines.append(poly_string(ints, names))
        index.append({"tag": tag, "multiplier": str(mult), "terms": len(ints)})
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(",".join(names) + "\n" + str(char) + "\n"
                    + ",\n".join(lines) + "\n")
    return index


# --------------------------------------------------------------------------
# independent re-parser (shares nothing with the writer above)
# --------------------------------------------------------------------------

TERM_SPLIT = re.compile(r"[+-][^+-]*|^[^+-]+")
FACTOR = re.compile(r"^([A-Za-z_][A-Za-z_0-9]*)(?:\^(\d+))?$")


def parse_ms_file(path):
    """Read an msolve input file into (variables, characteristic, polynomials).

    Each polynomial is a plain dict {exponent tuple: int}.  The scanner knows
    only the msolve grammar: a comma separated variable line, a characteristic
    line, then comma separated sums of signed products of integers and
    name^exponent factors.  It imports nothing from the writer.
    """
    raw = Path(path).read_text().strip().split("\n")
    variables = [v.strip() for v in raw[0].split(",")]
    char = int(raw[1].strip())
    body = "".join(x.strip() for x in raw[2:])
    slot = {v: i for i, v in enumerate(variables)}
    polys = []
    for chunk in body.split(","):
        if not chunk:
            raise ValueError("empty polynomial slot")
        mons = {}
        for piece in TERM_SPLIT.findall(chunk):
            piece = piece.strip()
            if not piece:
                continue
            sign = 1
            if piece[0] in "+-":
                sign = -1 if piece[0] == "-" else 1
                piece = piece[1:]
            coeff, exps = sign, [0] * len(variables)
            for factor in piece.split("*"):
                factor = factor.strip()
                if factor.isdigit():
                    coeff *= int(factor)
                    continue
                m = FACTOR.match(factor)
                if not m or m.group(1) not in slot:
                    raise ValueError(f"bad factor {factor!r} in {chunk[:60]!r}")
                exps[slot[m.group(1)]] += int(m.group(2) or 1)
            key = tuple(exps)
            mons[key] = mons.get(key, 0) + coeff
            if mons[key] == 0:
                del mons[key]
        polys.append(mons)
    return variables, char, polys


def source_terms(expr, names):
    poly = S.Poly(expr, *[S.Symbol(n) for n in names])
    return {mon: Fraction(int(S.Rational(c).p), int(S.Rational(c).q))
            for mon, c in poly.terms() if c}


def verify(path, names, polys, char, index, normalize, points, rng):
    variables, got_char, parsed = parse_ms_file(path)
    if variables != list(names):
        raise AssertionError(f"variable line mismatch: {variables} != {names}")
    if got_char != char:
        raise AssertionError(f"characteristic mismatch: {got_char} != {char}")
    live = [(tag, expr) for tag, expr in polys
            if any(e["tag"] == tag for e in index)]
    if len(parsed) != len(live):
        raise AssertionError(f"{len(parsed)} polynomials parsed, {len(live)} expected")
    checked = 0
    for (tag, expr), mons, entry in zip(live, parsed, index):
        if entry["tag"] != tag:
            raise AssertionError(f"index tag mismatch {entry['tag']} != {tag}")
        if not mons:
            raise AssertionError(f"{tag}: parsed to zero")
        if any(not isinstance(c, int) for c in mons.values()):
            raise AssertionError(f"{tag}: non-integer coefficient in the file")
        src = source_terms(expr, names)
        if set(mons) != set(src):
            raise AssertionError(f"{tag}: support mismatch "
                                 f"({len(mons)} vs {len(src)} monomials)")
        pivot = min(mons)
        lam = Fraction(mons[pivot]) / src[pivot]
        if lam <= 0:
            raise AssertionError(f"{tag}: non-positive multiplier {lam}")
        for mon in mons:
            if Fraction(mons[mon]) != lam * src[mon]:
                raise AssertionError(f"{tag}: coefficient mismatch at {mon}")
        if str(S.Rational(lam.numerator, lam.denominator)) != entry["multiplier"]:
            raise AssertionError(f"{tag}: multiplier {lam} != recorded "
                                 f"{entry['multiplier']}")
        if normalize == "primitive":
            content = 0
            for c in mons.values():
                content = math.gcd(content, abs(c))
            if content != 1:
                raise AssertionError(f"{tag}: content {content} != 1")
        for _ in range(points):
            pt = {S.Symbol(nm): S.Integer(rng.randint(-4, 4)) for nm in names}
            ints = {nm: int(pt[S.Symbol(nm)]) for nm in names}
            lhs = 0
            for mon, c in mons.items():
                val = c
                for nm, e in zip(names, mon):
                    if e:
                        val *= ints[nm] ** e
                lhs += val
            rhs = S.Rational(lam.numerator, lam.denominator) * expr.xreplace(pt)
            if S.nsimplify(lhs) != S.expand(rhs):
                raise AssertionError(f"{tag}: random-point mismatch")
        checked += 1
    return checked


def cross_check_collapsed(names, polys, n, normalize):
    """Compare the rebuilt collapsed system with collapsed_endgame_m3.py output."""
    legacy = SCRATCH / f"collapsed_m3n{n}_Q.ms"
    if not legacy.exists():
        return f"no legacy file {legacy}, cross-check skipped"
    lvars, _lchar, lpolys = parse_ms_file(legacy)
    if lvars != list(names):
        return f"FAIL: legacy variable line {lvars} != {names}"
    mine = []
    for _tag, expr in polys:
        ints, _m = as_int_terms(expr, names, normalize)
        mine.append({mon: c for mon, c in ints})
    if len(mine) != len(lpolys):
        return f"FAIL: {len(mine)} generators here, {len(lpolys)} in the legacy file"

    def key(d):
        pivot = min(d)
        lead = Fraction(d[pivot])
        return tuple(sorted((mon, Fraction(c) / lead) for mon, c in d.items()))

    a = sorted(key(d) for d in mine)
    b = sorted(key(d) for d in lpolys)
    if a != b:
        return "FAIL: generator sets differ up to nonzero rational factors"
    return (f"cross-check PASS: {len(mine)} generators agree with "
            f"{legacy.name} up to nonzero rational factors")


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("target", nargs="?", help="system to convert")
    ap.add_argument("--char", default="0")
    ap.add_argument("--out")
    ap.add_argument("--normalize", choices=("primitive", "lcm"), default="primitive")
    ap.add_argument("--verify", action="store_true")
    ap.add_argument("--verify-only", help="verify an existing .ms file against --target")
    ap.add_argument("--verify-points", type=int, default=1)
    ap.add_argument("--cross-check", action="store_true",
                    help="collapsed targets: compare with collapsed_endgame_m3.py")
    ap.add_argument("--expand-timeout", type=float, default=None)
    ap.add_argument("--seed", type=int, default=20260914)
    ap.add_argument("--no-index", action="store_true")
    args = ap.parse_args()
    if not args.target:
        ap.error("a target is required")
    rng = random.Random(args.seed)

    t0 = time.time()
    names, polys, scope = load_system(args.target, args.expand_timeout)
    print(f"{args.target}: {len(polys)} generators, {len(names)} variables, "
          f"{time.time() - t0:.1f}s", file=sys.stderr)
    print(f"  scope: {scope}", file=sys.stderr)

    if args.verify_only:
        path = Path(args.verify_only)
        index = json.loads(Path(str(path) + ".index.json").read_text())["generators"]
        char = int(parse_ms_file(path)[1])
        n = verify(path, names, polys, char, index, args.normalize,
                   args.verify_points, rng)
        print(f"VERIFY PASS: {n} polynomials of {path} match {args.target}")
        return

    out = Path(args.out) if args.out else \
        DEFAULT_OUT / f"{args.target}_{'Q' if args.char == '0' else args.char}.ms"
    index = write_ms(out, names, polys, args.char, args.normalize)
    size = out.stat().st_size
    print(f"wrote {out} ({size} bytes, {len(index)} polynomials, "
          f"characteristic {args.char})")
    if not args.no_index:
        Path(str(out) + ".index.json").write_text(json.dumps(
            {"target": args.target, "scope": scope, "variables": names,
             "characteristic": args.char, "normalize": args.normalize,
             "generators": index}, indent=1) + "\n")

    if args.cross_check:
        m = re.fullmatch(r"collapsed_m3n(\d+)", args.target)
        if not m:
            print("  --cross-check applies to collapsed targets only", file=sys.stderr)
        else:
            print("  " + cross_check_collapsed(names, polys, int(m.group(1)),
                                               args.normalize))

    if args.verify:
        t1 = time.time()
        n = verify(out, names, polys, int(args.char), index, args.normalize,
                   args.verify_points, rng)
        print(f"VERIFY PASS: {n} polynomials re-parsed and identical to the "
              f"source up to the cleared denominators ({time.time() - t1:.1f}s)")


if __name__ == "__main__":
    main()
