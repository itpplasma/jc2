from oracle import *
import json
for d in (2, 3):
    D = json.load(open(f'../reps_d{d}.json')); N = D['N']; n = d + 2; I = tuple(range(n))
    R, A, B, Lc = rels(d, N, -2*N)
    for key, rho in D['reps'].items():
        P = {g: tuple(tuple(v).index(i) for i in range(n)) for g, v in rho.items()}  # functional -> right action
        hom = all(act(r, P, n) == I for r in R)
        b1, _ = b1_cover(P, list(P), R, n, True)
        tube = [P['m'], act(Lc, P, n)] + [act(A(j), P, n) for j in range(N)] + [act(B(j), P, n) for j in range(N)]
        c = orbits(tube, range(2, n), n)
        out = [b1]
        for w in ([('m',1),('s0',1)], [('s0',1),('m',1)], [('m',1),('s0',1),('m',1)]):
            Q = dict(P); Q['s0'] = act(w, P, n)
            assert all(act(r, Q, n) == I for r in R)
            out.append(b1_cover(Q, list(Q), R, n)[0])
        print(f"d={d} author key {key}: hom={hom} c={c} b1={b1} dev={b1-(2*c-D['chiSigma'])} sym-variants b1={out[1:]}")
