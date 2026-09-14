import sys, random, sympy as sp
sys.path.insert(0,'/home/ert/data/jc2-scratch/opus-review-m3')
src = open('oracle_part7_fast.py').read().split("rsym = sp.Symbol('r')")[0]
ns = {}
exec(src, ns)
params, Ns = ns['params'], ns['Ns']
rsym = sp.Symbol('r')
P = params(11)
W,U,Z,V,a,lam = P['W'][0],P['U'][0],P['Z'][0],P['V'][0],P['a'],P['lam']
E = 18*U*Z+18*V*W+2*W**3+18*a*W*Z+27*lam*Z
print("E =", E, flush=True)
N = Ns(P, rsym, True)
for i in (1,2,3,4,7):
    e = sp.cancel(sp.together(N[i]))
    num,den = sp.fraction(e)
    dp = sp.Poly(den, rsym)
    if dp.degree()!=0:
        print(f"N_{i}: NOT polynomial in r, den={sp.factor(den)}", flush=True); continue
    pp = sp.Poly(sp.expand(num/dp.LC()), rsym)
    print(f"N_{i}: deg_r={pp.degree()}", flush=True)
    for k in range(0,3):
        c = pp.nth(k)
        print(f"    [r^{k}]={c}   ratio to E = {sp.nsimplify(sp.Rational(c)/E) if c!=0 else 0}", flush=True)
