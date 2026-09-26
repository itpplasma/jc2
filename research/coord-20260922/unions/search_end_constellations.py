"""Search planar end constellations for Seifert-end unions (N = 1).

Data: D sheets, xb^r = 1, yb^s = 1, a_1..a_h with xb*yb*a_1*...*a_h = 1
(permutations composed left-to-right: (p*q)(i) = q(p(i))), transitive,
genus 0 (Riemann-Hurwitz), non-missing exceptional orders (short cycles of
xb, yb) pairwise coprime, every a_j nontrivial, ledger sum |supp a_j| <= D-1.
Search: enumerate xb, yb of full cycle type (plus allowed short cycles),
up to conjugacy of xb; w = (xb*yb)^-1 must split into h nontrivial commuting
pieces (disjoint cycles) -- the disjoint-splitting construction.
"""
import itertools, sys, math
from sympy.combinatorics import Permutation, PermutationGroup

def perms_of_type(D, lens):
    # all permutations of {0..D-1} with given multiset of cycle lengths
    pts = list(range(D))
    out = set()
    def rec(rem, lens, cyc):
        if not lens:
            out.add(tuple(Permutation(cyc, size=D).array_form)); return
        L = lens[0]; first = rem[0]
        for rest in itertools.permutations(rem[1:], L-1):
            c = [first]+list(rest)
            rec([p for p in rem if p not in c], lens[1:], cyc+([c] if L>1 else []))
    rec(pts, sorted(lens, reverse=True), [])
    return out

def cycles(p):
    return Permutation(list(p)).cycle_structure

def ncyc(p):
    return sum(Permutation(list(p)).cycle_structure.values())

def search(r, s, D, xlens, ylens, h, limit=3):
    P = lambda a: Permutation(list(a))
    xb = P(perms_of_type(D, xlens).pop())   # fix xb up to conjugacy
    found = []
    for yt in perms_of_type(D, ylens):
        yb = P(yt)
        w = (xb*yb)**-1
        cyc = [c for c in w.cyclic_form]
        if len(cyc) < h: continue
        # genus 0 check with a = w (splitting disjoint cycles preserves it)
        rh = (D-ncyc(xb.array_form)) + (D-ncyc(yb.array_form)) + (D - (D - sum(len(c)-1 for c in cyc)))
        if rh != 2*D-2: continue
        if not PermutationGroup([xb, yb]).is_transitive(): continue
        supp = sum(len(c) for c in cyc)
        if supp > D-1: continue
        # split: component j gets cycle j (j<h-1), last gets the rest
        parts = [Permutation([cyc[j]], size=D) for j in range(h-1)]
        parts.append(Permutation(cyc[h-1:], size=D))
        found.append((xb, yb, parts))
        if len(found) >= limit: break
    return found

if __name__ == "__main__":
    cases = [(2,3,6,[2,2,2],[3,3],2), (2,3,12,[2]*6,[3]*4,3), (3,4,10,[3,3,3,1],[4,4,2],2)]
    for (r,s,D,xl,yl,h) in cases:
        res = search(r,s,D,xl,yl,h,limit=1)
        print(f"(r,s)=({r},{s}) D={D} h={h} x:{xl} y:{yl} -> {len(res)} found")
        for xb,yb,parts in res:
            print("  xb =", xb.cyclic_form, " yb =", yb.cyclic_form)
            print("  a_j =", [p.cyclic_form for p in parts])
