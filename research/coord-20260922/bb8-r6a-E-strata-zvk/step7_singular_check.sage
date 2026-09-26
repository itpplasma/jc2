E13 = load('E13_final.sobj')
Q = E13[0].parent(); s,m,k,X = Q.gens()
from sage.interfaces.singular import singular
singular.eval('LIB "absfact.lib";')
singular.eval('ring r = 0, (s,m,k), dp;')
for idx in [4, 9, 11]:  # the two deg-8 and the deg-12 ones (hardest / most likely to split)
    f = E13[idx]
    poly_str = str(f).replace('^','^')
    singular.eval(f'poly f = {poly_str};')
    out = singular.eval('list L = absFactorize(f); L;')
    print("=== idx", idx, "deg", f.total_degree(), "===")
    print(out[:2000])
