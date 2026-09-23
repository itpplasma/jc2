import sys
from calib import run
from collections import Counter
s, a, mu, e = map(int, sys.argv[1:5])
g, cl = run(s, a, mu, e)
hm = Counter(((-v[0]) + 2*a) % e for v in cl.values())
print(f"s={s} a={a} g={g} mu={mu} e={e} classes={len(cl)} h|M exps={dict(hm)} B={2*a-2*g} Lambda1-pass={sum(1 for v in cl.values() if v[0]==(2*g)%e)}")
