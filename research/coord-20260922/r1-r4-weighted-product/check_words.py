# usage: python3 check_words.py gap_<kind>.log  (kinds a4a4, m25).  Exact check that ALL relators of the simplified group hold in
# K1 x K2 = <f1,f4 | T(2,5)> x <f2,f3 | T(2,5)> (relators 1-6).  In K1 x K2 a word is trivial iff its
# projection to each factor is.  In the T(2,5) group <a,b | ababa=babab>, w = 1 iff w maps to 1 in
# Z2*Z5 = G/center (x = ababa, y = ab, a = y^-2 x, b = x^-1 y^3) and its exponent sum is 0.
import re, sys
LOG = sys.argv[1] if len(sys.argv) > 1 else 'gap_a4a4.log'
txt = open(LOG).read().replace('\\\n', '')
body = txt.split('G simplified:')[1].split('G1 simplified')[0]
rels = [s.strip() for s in body.split('rels [')[1].split(']')[0].replace('\n', '').replace(' ', '').replace('\n','').split(',')]
def expand(s):   # GAP word string -> list of (gen, +-1)
    out = []
    for tok in re.findall(r'\(([^()]*)\)\^(-?\d+)|f(\d)(\^-?\d+)?', s):
        if tok[0]:
            w = expand(tok[0]); e = int(tok[1])
            out += (w * e) if e > 0 else [(g, -x) for g, x in reversed(w)] * (-e)
        else:
            e = int(tok[3][1:]) if tok[3] else 1
            out += [(int(tok[2]), 1 if e > 0 else -1)] * abs(e)
    return out
def z2z5_trivial(w, a, b):
    # letters of Z2*Z5: ('x',k mod 2), ('y',k mod 5)
    img = {a: [('y', -2), ('x', 1)], b: [('x', -1), ('y', 3)]}
    st = []
    for g, e in w:
        seq = img[g] if e > 0 else [(c, -k) for c, k in reversed(img[g])]
        for c, k in seq:
            m = 2 if c == 'x' else 5
            if st and st[-1][0] == c:
                k2 = (st[-1][1] + k) % m; st.pop()
                if k2: st.append((c, k2))
            elif k % m: st.append((c, k % m))
    return not st
for i, r in enumerate(rels):
    w = expand(r)
    ok = True
    for (a, b) in [(1, 4), (2, 3)]:
        p = [(g, e) for g, e in w if g in (a, b)]
        ok &= z2z5_trivial(p, a, b) and sum(e for g, e in p) == 0
    print('relator', i + 1, 'length', len(w), 'trivial in K1 x K2:', ok)
# sanity (behavioural): the T(2,5) relator itself is trivial, a commutator [a,b] is not
print('sanity ababa(babab)^-1:', z2z5_trivial([(1,1),(4,1),(1,1),(4,1),(1,1),(4,-1),(1,-1),(4,-1),(1,-1),(4,-1)], 1, 4),
      ' [a,b]:', z2z5_trivial([(1,1),(4,1),(1,-1),(4,-1)], 1, 4))
