"""w_inf on the orbit O containing the e-cycle of t, for every orbit size e<=|O|<=2e (covers an
intransitive end action).  Same filters as the ledger enumeration, reused via winf.classes."""
import sys
from winf import classes
e = int(sys.argv[1])
for a in (5, 7, 9):
    for n in range(e, 2*e + 1):
        cl = classes(2, 2, 3, a, n, e)
        if cl: print(f"a={a} e={e} |O|={n} classes={len(cl)} w_inf values={sorted(set(cl.values()))}")
