"""Test whether rho(h)|M is trivial, h = cable-space fibre = lam_K * mu^{2a}, i.e. true w_inf = -k(Lw) == -2a mod e,
on every transitive class, for C_{2,a}(T(2,s)) and several (mu,e); reviewed-world reading w_true = -k(Lw)."""
import sys
from calib import run
from collections import Counter
s = int(sys.argv[1])
for (mu, e) in [tuple(map(int, x.split(':'))) for x in sys.argv[2].split(',')]:
    for a in range(1, 4*s, 2):
        g, cl = run(s, a, mu, e)
        if not cl: continue
        hm = Counter(((-v[0]) + 2*a) % e for v in cl.values())
        lam1 = sum(1 for v in cl.values() if v[0] == (2*g) % e)
        print(f"s={s} a={a} g={g} mu={mu} e={e} classes={len(cl)} h|M exps={dict(hm)} B=2a-2g={2*a-2*g} Lambda1-pass={lam1}")
