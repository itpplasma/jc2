#!/usr/bin/env python3
"""SI-bridge-B, script 4: Alexander polynomial of K_cap by Fox calculus from the
`ALEX` lines printed by end_covers.g (simplified presentation of pi_1(E(K_cap))
with the primitive abelianization functional phi).

Usage: python3 alexander_fox.py end_covers.out
For each line 'ALEX <tag> gens=m phi=[..] rels=[ "w1", "w2", ... ]' it computes the
gcd of the (m-1)-minors of the Fox matrix abelianized by f_i -> t^phi_i, normalized
to an integer Laurent polynomial with positive leading coefficient, and prints the
tag, the polynomial, its degree/2 (genus bound; = genus if the knot is fibred) and
a comparison with T(2,3), T(2,5), C_{2,a}(T(2,3)) candidates.
"""
import re
import sys
from itertools import combinations
import sympy as sp

t = sp.symbols('t')


def parse_word(w, names):
    """GAP word such as 'F4*(F9*F7^-1)^2*F9^-1' -> [(idx,+-1), ...], idx from names (1-based)."""
    w = w.strip()
    if w in ('<identity ...>', '<identity...>', ''):
        return []
    tokens = re.findall(r'\(|\)|\*|[A-Za-z_][A-Za-z0-9_]*|\^-?\d+', w)
    pos = 0

    def parse_seq():
        nonlocal pos
        out = []
        while pos < len(tokens) and tokens[pos] != ')':
            tok = tokens[pos]
            if tok == '*':
                pos += 1; continue
            if tok == '(':
                pos += 1
                sub = parse_seq()
                assert tokens[pos] == ')'; pos += 1
            else:
                sub = [(names.index(tok) + 1, 1)]; pos += 1
            if pos < len(tokens) and tokens[pos].startswith('^'):
                k = int(tokens[pos][1:]); pos += 1
                if k < 0:
                    sub = [(g, -e) for (g, e) in reversed(sub)]; k = -k
                sub = sub * k
            out += sub
        return out
    letters = parse_seq()
    assert pos == len(tokens), (w, pos, tokens)
    return letters


def fox_row(word, m, phi):
    """Abelianized Fox derivatives d(word)/d f_j, j=1..m, as sympy Laurent polys in t."""
    row = [sp.Integer(0)] * m
    pref = 0  # exponent of t of the abelianized prefix
    for (g, e) in word:
        if e == 1:
            row[g - 1] += t ** pref
            pref += phi[g - 1]
        else:
            pref -= phi[g - 1]
            row[g - 1] -= t ** pref
    return [sp.expand(x) for x in row]


def normalize(p):
    p = sp.expand(p)
    if p == 0:
        return p
    # make it a polynomial with nonzero constant term
    P = sp.Poly(sp.expand(p * t ** 200), t)
    coeffs = P.all_coeffs()
    while coeffs and coeffs[-1] == 0:
        coeffs.pop()
    while coeffs and coeffs[0] == 0:
        coeffs.pop(0)
    c = sp.gcd_list([sp.Rational(x) for x in coeffs]) if coeffs else 1
    coeffs = [sp.Rational(x) / c for x in coeffs]
    if coeffs and coeffs[0] < 0:
        coeffs = [-x for x in coeffs]
    return sp.expand(sum(coeffs[i] * t ** (len(coeffs) - 1 - i) for i in range(len(coeffs))))


def alexander(m, phi, rels, names):
    rows = [fox_row(parse_word(w, names), m, phi) for w in rels]
    if not rows:
        return sp.Integer(1) if m == 1 else None
    A = sp.Matrix(rows)
    r = m - 1
    if A.rows < r:
        return None
    g = sp.Integer(0)
    for ri in combinations(range(A.rows), r):
        for ci in combinations(range(m), r):
            d = A.extract(list(ri), list(ci)).det()
            d = sp.expand(d * t ** 200)
            if d != 0:
                g = sp.gcd(g, sp.Poly(d, t)) if g != 0 else sp.Poly(d, t)
                g = sp.Poly(g, t)
    if g == 0:
        return sp.Integer(0)
    return normalize(g.as_expr())


def torus(p, q):
    return normalize(sp.cancel((t ** (p * q) - 1) * (t - 1) / ((t ** p - 1) * (t ** q - 1))))


def cable_23(a):
    """Delta of C_{2,a}(T(2,3)) = Delta_{T(2,3)}(t^2) * Delta_{T(2,a)}(t)."""
    return normalize(torus(2, 3).subs(t, t ** 2) * torus(2, a))


def main():
    txt = open(sys.argv[1]).read().replace('\\\n', '')
    for line in txt.splitlines():
        if 'ALEX|' not in line:
            continue
        line = line[line.index('ALEX|'):]
        _, tag, names_s, phi_s, rels_s = line.split('|', 4)
        names = re.findall(r'"([^"]*)"', names_s)
        phi = [int(x) for x in phi_s.strip()[1:-1].replace(' ', '').split(',') if x]
        rels = re.findall(r'"([^"]*)"', rels_s)
        m = len(names)
        D = alexander(m, phi, rels, names)
        deg = sp.degree(D, t) if D not in (None, 0) else None
        ident = []
        for (p, q) in [(2, 3), (2, 5), (2, 7), (3, 4), (3, 5)]:
            if D == torus(p, q):
                ident.append("T(%d,%d) (or mirror)" % (p, q))
        for a in (1, 3, 5, 7, 9, 11):
            if D == cable_23(a):
                ident.append("C_{2,%d}(T(2,3)) (or mirror)" % a)
        if D == 1:
            ident.append("trivial polynomial (unknot?)")
        print("%s\n    presentation: gens=%d rels=%s\n    Delta(K_cap) = %s   deg/2 = %s   matches: %s"
              % (tag, m, rels, D, sp.Rational(deg, 2) if deg is not None else None, ident or "none in list"))


if __name__ == '__main__':
    main()
