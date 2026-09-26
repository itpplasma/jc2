E13 = load('E13_final.sobj')
Q = E13[0].parent(); s,m,k,X = Q.gens()
from sage.interfaces.singular import singular
singular.eval('LIB "absfact.lib";')
for idx in [4, 9, 11, 2, 3]:
    f = E13[idx]
    singular.eval('ring r = 0, (s,m,k), dp;')
    poly_str = str(f)
    singular.eval(f'poly f = {poly_str};')
    singular.eval('def S = absFactorize(f);')
    singular.eval('setring S;')
    out = singular.eval('absolute_factors;')
    print("=== idx", idx, "deg", f.total_degree(), "===")
    print(out[:1500])
    singular.eval('setring r;')
    singular.eval('kill S;')
