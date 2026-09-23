E13 = load('E13_final.sobj')
Q = E13[0].parent(); s,m,k,X = Q.gens()
from sage.interfaces.singular import singular
singular.eval('LIB "absfact.lib";')
for idx in range(13):
    f = E13[idx]
    singular.eval('ring r = 0, (s,m,k), dp;')
    poly_str = str(f)
    singular.eval(f'poly f = {poly_str};')
    singular.eval('def S = absFactorize(f);')
    singular.eval('setring S;')
    nfac = singular.eval('size(absolute_factors[1]);')
    mult = singular.eval('absolute_factors[2];')
    print("idx", idx, "deg", f.total_degree(), "n_abs_factors(incl const)=", nfac, "mult=", mult)
    singular.eval('setring r;')
    singular.eval('kill S;')
