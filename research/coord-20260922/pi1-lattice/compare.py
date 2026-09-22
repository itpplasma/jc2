"""Compare lattice_fox.out (Method B) with lattice_gap.out (Method A) after
normalizing every abelian group to its multiset of prime powers (0 = Z).
Exit 0 iff they agree on every cover: H_1(Sigma), each single-knot quotient,
the all-knots quotient, and the multiset of (H_1(L_x), knot quotients) per cusp orbit."""
import re, sys, collections
from sympy import factorint

def norm(g):
    out = []
    for x in g:
        out += [0] if x == 0 else [p ** e for p, e in factorint(x).items()]
    return tuple(sorted(out))

def lists(s):                      # all innermost integer lists in s, in order
    return [tuple(int(v) for v in re.findall(r'-?\d+', m)) for m in re.findall(r'\[[^\[\]]*\]', s)]

def parse(path):
    glob, cusp = {}, collections.defaultdict(list)
    for L in open(path):
        n = int(L.split()[0])
        if ' cuspH1 ' in L:
            a, b = L.split(' knotquot ')
            cusp[n].append((norm(lists(a)[0]), tuple(sorted(norm(q) for q in lists(b)))))
        elif 'genmax=' in L and 'H1Sigma' not in L:
            glob.setdefault(n, {})['gm'] = norm(lists(L.split('genmax=')[1])[0])
        elif 'H1Sigma' in L:
            d = glob.setdefault(n, {})
            h = L.split('H1Sigma=')[1].split(' single=')[0]; d['H1'] = norm(lists(h)[0])
            sg = L.split(' single=')[1].split(' genmax=')
            d['single'] = [norm(q) for q in lists(sg[0])]
            if len(sg) > 1: d['gm'] = norm(lists(sg[1])[0])
    return glob, {n: sorted(v) for n, v in cusp.items()}

A, CA = parse('lattice_gap.out'); B, CB = parse('lattice_fox.out')
done = [n for n in A if 'gm' in A[n] and (n + 1 in A or n == max(B))]  # a partial last line is excluded
bad = [n for n in sorted(done) if A.get(n) != B.get(n) or CA.get(n) != CB.get(n)]
print('covers in B', len(B), 'finished in A', len(done), 'disagreements', bad[:10])
sys.exit(0 if not bad and len(done) + 1 >= len(B) else (2 if not bad else 1))
