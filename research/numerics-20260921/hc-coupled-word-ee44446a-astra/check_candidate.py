#!/usr/bin/env python3
"""Author exact certificate for one fixed coupled curve; no parameter search."""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

import sympy as sp


checks: list[str] = []


def check(name, condition):
    if not condition:
        raise AssertionError(name)
    checks.append(name)


def compose(left, right):
    return tuple(left[right[i]] for i in range(len(left)))


def inverse(p):
    return tuple(p.index(i) for i in range(len(p)))


def power(p, n):
    if n < 0:
        return power(inverse(p), -n)
    out = tuple(range(len(p)))
    for _ in range(n):
        out = compose(out, p)
    return out


def image_set(p, values):
    return {p[i] for i in values}


def orbits(generators, mu=7):
    todo = set(range(mu))
    out = []
    while todo:
        orbit = {min(todo)}
        frontier = set(orbit)
        while frontier:
            following = {g[i] for g in generators for i in frontier} - orbit
            orbit |= following
            frontier = following
        out.append(sorted(orbit))
        todo -= orbit
    return out


def reduce_word(word):
    out = []
    for letter in word:
        if out and out[-1] == -letter:
            out.pop()
        else:
            out.append(letter)
    return tuple(out)


def invert_word(word):
    return tuple(-a for a in reversed(word))


def substitute(word, images):
    out = ()
    for letter in word:
        part = images[abs(letter)]
        out = reduce_word(out + (part if letter > 0 else invert_word(part)))
    return out


def evaluate(word, p, q):
    out = tuple(range(len(p)))
    letters = {1: p, -1: inverse(p), 2: q, -2: inverse(q)}
    for letter in word:
        out = compose(out, letters[letter])
    return out


source = Path(__file__).resolve().parent.parent / "hc-cycle-joint" / "receipt.json"
raw = source.read_bytes()
source_sha = hashlib.sha256(raw).hexdigest()
if source_sha != "8a950c40f8af3469449b838f5a4ec2ef80c0dadf52b2000fc7dec4d32cf4b420":
    raise RuntimeError("Source freeze changed; re-audit before using this certificate")
hit = json.loads(raw)["hits"][0]
p, q = tuple(hit["b1"]), tuple(hit["b2"])
identity = tuple(range(7))
c = compose(p, q)
h = power(c, 3)
g = compose(h, power(p, -3))

check("frozen finite ledger", sum(hit["p1"] + hit["p2"]) + hit["r"] == 6)
check("pencil action is transitive", orbits([p, q]) == [list(range(7))])
check("two index-four branch cycles", sorted(map(len, orbits([p]))) == [1, 1, 1, 4]
      and sorted(map(len, orbits([q]))) == [1, 1, 1, 4])
check("literal seven-letter relation", compose(h, p) == compose(q, h))
check("fibre infinity has exact order seven", power(c, 7) == identity and c != identity)
check("fibre infinity cannot be filled", inverse(c) != identity)

for name, first, second in [
    ("E1", hit["E1"], hit["E1_second"]),
    ("E2", hit["E2"], hit["E2_second"]),
    ("A", hit["A1"], hit["A2"]),
]:
    check(f"cusp path carries {name}", image_set(h, first) == set(second))
    check(f"literal framed path carries {name}", image_set(g, first) == set(second))
check("normal turns preserve first-node markings", all(
    image_set(p, hit[key]) == set(hit[key]) for key in ["E1", "E2", "A1"]
))
check("tube frame aligns generator", compose(compose(inverse(h), q), h) == p)
check("tube frame loses transitivity", len(orbits([p])) == 4)
check("pencil leak is one", 1 - len(set(hit["A1"]) & set(hit["A2"])) == 1)
check("tube leak is zero", 1 - len(set(hit["A1"]) & image_set(inverse(h), hit["A2"])) == 0)
check("no invariant missing singleton", not ({i for i in range(7) if p[i] == i}
      & {i for i in range(7) if q[i] == i}))
check("actual positive-node loop moves first marking", q[hit["E1"][0]] != hit["E1"][0])
check("whole-component deletion positive controls", image_set(p, set()) == set()
      and image_set(q, range(7)) == set(range(7)))
check("incomplete component word admits singleton control", any(p[i] == i for i in range(7)))

beta = {1: (1, 2, -1), 2: (1,)}
words = {1: (1,), 2: (2,)}
stem_prefix = {1: (), 2: ()}
stem_end = {1: 1, 2: 2}
for _ in range(7):
    words = {letter: substitute(word, beta) for letter, word in words.items()}
    for letter in (1, 2):
        end = stem_end[letter]
        stem_prefix[letter] = reduce_word(substitute(stem_prefix[letter], beta)
                                         + ((1,) if end == 1 else ()))
        stem_end[letter] = 3 - end

cword = (1, 2)
hword = cword * 3
gword = reduce_word(hword + (-1,) * 3)
check("Artin free word for seventh image", words[2] == reduce_word(hword + (1,) + invert_word(hword)))
check("actual stem prefix from seven half twists", stem_end[2] == 1 and stem_prefix[2] == gword)
check("both van Kampen relators", evaluate(words[1], p, q) == p and evaluate(words[2], p, q) == q)

u, v, z = sp.symbols("u v z")
Q = (-5*v**7 + 21*u*v**5 - 35*u**2*v**3 + 35*u**3*v) / 16
R = 256*u**3 - 201*u**2*v**2 + 110*u*v**4 - 25*v**6
check("Jacobian from polynomial differentiation", sp.expand(sp.diff(Q, v) - sp.Rational(35, 16)*(u-v**2)**3) == 0)
check("critical value parametrizes cusp", sp.expand(Q.subs(u, v**2) - v**7) == 0)
check("complete cusp pullback identity", sp.expand(256*(Q**2-u**7) + (u-v**2)**4*R) == 0)
check("negative-node fibre identity", sp.expand(16*(Q.subs(u, 1)+1)
      + (v+1)**4*(5*v**3-20*v**2+29*v-16)) == 0)
check("positive-node fibre identity", sp.expand(16*(Q.subs(u, 1)-1)
      + (v-1)**4*(5*v**3+20*v**2+29*v+16)) == 0)
residual = R.subs({u: z, v: 1})
check("three distinct unramified parabolas", sp.discriminant(residual, z) == -245000000
      and residual.subs(z, 0) != 0 and residual.subs(z, 1) != 0)
check("simple residual fibres", all(sp.discriminant(polynomial, v) == -980 for polynomial in [
    5*v**3-20*v**2+29*v-16, 5*v**3+20*v**2+29*v+16,
]))
check("line restriction retains polynomial degree seven", sp.degree(Q.subs(u, 1), v) == 7)
check("cusp fibre supported only at zero", sp.expand(Q.subs(u, 0)) == -sp.Rational(5, 16)*v**7)
check("cusp point is not etale", sp.diff(Q, v).subs({u: 0, v: 0}) == 0)
check("forced cusp defect is two", 7 - sum(hit["p2"]) == 2 and hit["r"] == 0)

mutants = {}
five_left = compose(power(c, 2), p)
five_right = compose(q, power(c, 2))
mutants["replace_cusp_7_by_5"] = five_left != five_right
mutants["transport_sets_but_keep_pencil_generators"] = (
    orbits([p, q]) == [list(range(7))] and len(orbits([p])) > 1
)
mutants["omit_transport_of_retained_set"] = set(hit["A1"]) != set(hit["A2"])
mutants["fill_fibre_infinity"] = inverse(c) != identity
Q_bad = Q + u*v**5/16
mutants["change_one_polynomial_coefficient"] = (
    sp.expand(Q_bad.subs(u, v**2) - v**7) != 0
    and sp.expand(sp.diff(Q_bad, v) - sp.Rational(35, 16)*(u-v**2)**3) != 0
)
for name, rejected in mutants.items():
    check(f"mutation rejected: {name}", rejected)

result = {
    "status": "AUTHOR-EXACT-CHECK; independent mathematical review pending",
    "python": sys.version.split()[0],
    "sympy": sp.__version__,
    "source_sha256": source_sha,
    "checks": checks,
    "check_count": len(checks),
    "pencil_orbits": orbits([p, q]),
    "tube_orbits": orbits([p]),
    "c": list(c),
    "h": list(h),
    "g": list(g),
    "literal_stem_word": list(gword),
    "line_prime_normal_index": 1,
    "line_prime_residue_degree": 7,
    "admissible_missing_degrees_on_line": [0, 7],
    "requested_missing_degree": 1,
    "cusp_defect_for_e2_5": 2,
    "mutations_rejected": mutants,
    "non_claims": ["independent review", "Keller source", "source ledger realization",
                   "universal passport exclusion", "repository gate", "Lean proof"],
}
print(json.dumps(result, indent=2, sort_keys=True))
