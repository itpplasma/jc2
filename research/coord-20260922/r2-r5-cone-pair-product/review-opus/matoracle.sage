# Independent reviewer oracle (different code path from check_mixed.py):
# faithful rep of L = <u,v|u^r=v^s> into PSL2(Q(zeta)(t)) x Z, Tietze letters -> (u,v) words,
# GAP relators parsed by sage_eval into a Sage free group.  usage: sage matoracle.sage LOG r s "i,j,k" "l,m,n" [ngens]
import sys, re
LOG, r, s = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
fac = [[int(x) for x in sys.argv[4].split(',')], [int(x) for x in sys.argv[5].split(',')]]
txt = open(LOG).read().replace('\\\n', '')
body = txt.split('G simplified:')[1].split('G1 simplified')[0]
ng = int(re.search(r'(\d+) gens', body).group(1))
inner = body[body.index('[')+1: body.rindex(']')]
parts, depth, cur = [], 0, ''
for ch in inner:
    if ch == '(': depth += 1
    if ch == ')': depth -= 1
    if ch == ',' and depth == 0: parts.append(cur); cur = ''
    else: cur += ch
parts.append(cur)
F = FreeGroup(['f%d' % i for i in range(1, ng+1)])
loc = {'f%d' % i: F.gen(i-1) for i in range(1, ng+1)}
W = [sage_eval(p.replace(' ', '').replace('\n', ''), locals=loc) for p in parts]
N = lcm(2*r, 2*s); K.<z> = CyclotomicField(N); P.<t> = K[]; Q = P.fraction_field()
zr, zs = z^(N//(2*r)), z^(N//(2*s))
X = matrix(Q, [[zr, 0], [0, zr^-1]])
a, b = (t + 1/t)/2, (t - 1/t)/2
H = matrix(Q, [[a, b], [b, a]])
Y = H * matrix(Q, [[zs, 0], [0, zs^-1]]) * H.inverse()
assert (X^r in (identity_matrix(Q,2), -identity_matrix(Q,2))) and (Y^s in (identity_matrix(Q,2), -identity_matrix(Q,2)))
def uv(word):  # word: list of (letter in 'uv', exponent)
    M = identity_matrix(Q, 2); e = 0
    for L, k in word:
        M = M * ((X if L == 'u' else Y)^k); e += k * (s if L == 'u' else r)
    return M, e
if r == 2:
    k = (s - 1) // 2
    IM = [uv([('v', -k), ('u', 1)]), uv([('u', -1), ('v', k+1)])]
elif (r, s) == (3, 4):
    IM = [uv([('v', -1), ('u', 1)]), uv([('u', -1), ('v', -1), ('u', 2)]), uv([('u', -2), ('v', 3)])]
assert all(e == 1 for _, e in IM)   # every letter is a meridian (abelianization 1)
def triv(tz, names):
    M = identity_matrix(Q, 2); e = 0
    for g in tz:
        i = abs(g)
        if i not in names: continue
        A, ea = IM[names.index(i)]
        if g < 0: A, ea = A.inverse(), -ea
        M = M * A; e += ea
    return (M == identity_matrix(Q, 2) or M == -identity_matrix(Q, 2)) and e == 0
# sanity: standard factor relator trivial, commutator and letter^r not
n0 = fac[0]
def stdrel(n):
    if r == 2:
        a_, b_ = n; k = (s-1)//2
        return [[a_, b_]*k + [a_] + [-x for x in reversed([b_] + [a_, b_]*k)]]
    a_, b_, c_ = n; w1, w2, w3 = [a_,b_,c_,a_], [b_,c_,a_,b_], [c_,a_,b_,c_]
    return [P_ + [-x for x in reversed(Q_)] for P_, Q_ in ((w1, w2), (w2, w3))]
print('sanity std', all(triv(w, n0) for w in stdrel(n0)), '| [a,b]', triv([n0[0], n0[1], -n0[0], -n0[1]], n0), '| a^r', triv([n0[0]]*r, n0))
res = [all(triv(w.Tietze(), fac[j]) for j in (0, 1)) for w in W]
print('relators', len(W), 'lengths', [len(w.Tietze()) for w in W])
print('trivial in LxL per relator', res, 'ALL', all(res))
# presence of L x L relators (cyclic/inverse, free-reduced) among the relators
def cyc(w):
    w = list(w); out = set()
    for v in (w, [-x for x in reversed(w)]):
        for i in range(len(v)): out.add(tuple(v[i:] + v[:i]))
    return out
have = set().union(*[cyc(w.Tietze()) for w in W])
need = [[x, y, -x, -y] for x in fac[0] for y in fac[1]] + stdrel(fac[0]) + stdrel(fac[1])
need = [tuple(F(n).Tietze()) for n in need]
print('LxL relators present', sum(1 for n in need if n in have), 'of', len(need))
