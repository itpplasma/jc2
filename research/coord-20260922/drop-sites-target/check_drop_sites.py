#!/usr/bin/env python3
"""Exact oracle for proof.md (drop sites in the target plane).

Oracle: Singular 4 (normal.lib normalization delta, hnoether.lib branch
count, milnor(), local standard bases in ds ordering, genus()).
Predictions use only the closed formulas of proof.md:
  (L1) 2 delta = r - d + e(m-1)          (Riemann-Hurwitz, Theorem 1)
  (L2) mu_x = 2 delta - r + 1            (Milnor)  and  chi(M) = d - e(m-1) = 1 - mu_x
  (L3) lambda_x = e m - d = (e-1) + mu_x
  (L4) cyclic sheet, contact a:  2 delta = gcd(m,a) - 1 + (m-1)(a-1)
  (G)  site list of Theorem 3, tangency count T = zeta - 1 - K,
       identity (star): mu - chi(S') - sum m chi(Z) = (m-1) K - sum mu_x^gen.
All models are non-plane controls (S' != C^2); no plane Keller pair exists
to test.  Run:  python3 check_drop_sites.py   (expected last line ALL OK)
"""
import subprocess, sys
from math import gcd

HDR = r'''LIB "normal.lib"; LIB "hnoether.lib"; LIB "sing.lib";
proc nbranch(poly f)
{ list L = hnexpansion(f);
  if (typeof(L[1])=="ring") { def HNR = L[1]; setring HNR; int n = size(hne); return(n);}
  return(size(L)); }
'''

def sing(code):
    out = subprocess.run(['Singular', '-q'], input=HDR + code + '\nquit;\n',
                         capture_output=True, text=True, timeout=600).stdout
    res = {}
    for line in out.splitlines():
        if line.startswith('RES '):
            _, k, v = line.split(None, 2)
            res[k] = v.strip()
    return res

OK = True
def check(label, cond):
    global OK
    OK = OK and cond
    print(('  ok   ' if cond else '  FAIL ') + label)

# ---------------------------------------------------------------- local
def local_model(name, vars_, xeq, P, Q, zid, m, u, curve, cvars):
    """Germ at the origin of X={xeq=0} (or C^2), pi=(P,Q), missing curve
    ideal zid, ramification m, target line u=0 (u linear in P,Q).
    curve = the fibre germ {u=0} on X written as a plane curve in cvars."""
    xe = ('%s,' % xeq) if xeq else ''
    code = '''ring Rl=0,(%s),ds;
int d = vdim(std(ideal(%s%s,%s)));
int e = vdim(std(ideal(%s%s,%s)));
print("RES d "+string(d)); print("RES e "+string(e));
ring Rc=0,(%s),ds; poly f=%s;
print("RES mu "+string(milnor(f))); print("RES r "+string(nbranch(f)));
ring Rg=0,(%s),dp; poly f=%s;
ideal sl = radical(std(ideal(f,diff(f,%s),diff(f,%s))));
print("RES nsing "+string(vdim(std(sl))));
print("RES orig "+string(reduce(%s,std(sl))==0 && reduce(%s,std(sl))==0));
list nor = normal(ideal(f),"withDelta");
print("RES delta "+string(nor[3][2]));
''' % (vars_, xe, P, Q, xe, zid, u, cvars, curve, cvars, curve,
       cvars.split(',')[0], cvars.split(',')[1],
       cvars.split(',')[0], cvars.split(',')[1])
    R = sing(code)
    d, e, mu, r, dl = (int(R[k]) for k in ('d', 'e', 'mu', 'r', 'delta'))
    print('%-34s m=%d d=%d e=%d r=%d mu=%d delta=%d' % (name, m, d, e, r, mu, dl))
    check('fibre germ has a single affine singular point (origin)',
          (R['nsing'] == '1' and R['orig'] == '1') or dl == 0)
    check('(L1) 2delta = r-d+e(m-1)', 2*dl == r - d + e*(m-1))
    check('(L2) mu = 2delta-r+1, chi(M)=d-e(m-1)=1-mu',
          mu == 2*dl - r + 1 and d - e*(m-1) == 1 - mu)
    check('(L3) lambda = em-d = (e-1)+mu', e*m - d == (e-1) + mu)
    return d, e, r, mu, dl

print('== A. cyclic sheet over a SMOOTH branch, contact a (a=1 transversal)')
for m in range(1, 7):
    for a in range(1, 5):
        d, e, r, mu, dl = local_model('A m=%d a=%d' % (m, a), 'z,w', None,
                                      'z^%d+w^%d' % (m, a), 'w', 'z', m,
                                      'z^%d+w^%d' % (m, a), 'z^%d+w^%d' % (m, a), 'z,w')
        check('(L4) closed form, d=m, e=a, r=gcd',
              d == m and e == a and r == gcd(m, a)
              and 2*dl == gcd(m, a) - 1 + (m-1)*(a-1))

print('== B. Whitney fold-cusp, X smooth, rank 1 (S_F has a cusp)')
WP, WQ, WZ = 'w', 'z^3+w*z', '3*z^2+w'
for lab, u in [('generic u=P+2Q', 'w+2*(z^3+w*z)'), ('u=P', 'w'),
               ('tangent-cone u=Q', 'z^3+w*z')]:
    d, e, r, mu, dl = local_model('B ' + lab, 'z,w', None, WP, WQ, WZ, 2, u, u, 'z,w')
    if lab != 'tangent-cone u=Q':
        check('rank-1 site is NOT a drop site in a non-tangent direction', dl == 0)
    else:
        check('same site drops only in the tangent-cone direction', dl == 1)

print('== C. rank-0 point, X smooth (Sigma_0 site)')
CP, CQ, CZ = 'z^2+w^3', 'z*w', '2*z^2-3*w^3'
for lab, u in [('generic u=P+2Q', 'z^2+w^3+2*z*w'), ('u=Q', 'z*w'),
               ('tangent-cone u=P', 'z^2+w^3')]:
    d, e, r, mu, dl = local_model('C ' + lab, 'z,w', None, CP, CQ, CZ, 2, u, u, 'z,w')
    check('Sigma_0 site drops in every direction', dl >= 1 and d == 5)

print('== D. cyclic sheet over a CUSP branch, X singular (Sigma_0 site)')
for m in range(2, 6):
    xeq = 'z^%d-y^2+x^3' % m
    for lab, u, curve, cv, a in [
            ('generic u=x+2y', 'x+2*y', 'z^%d-y^2-8*y^3' % m, 'y,z', 2),
            ('tangent-cone u=y', 'y', 'z^%d+x^3' % m, 'x,z', 3)]:
        d, e, r, mu, dl = local_model('D m=%d %s' % (m, lab), 'x,y,z', xeq, 'x', 'y',
                                      'z,y^2-x^3', m, u, curve, cv)
        check('(L4) with a = I_q(L,C)', d == m and e == a and
              2*dl == gcd(m, a) - 1 + (m-1)*(a-1) and dl >= 1)

# ---------------------------------------------------------------- global
def global_model(name, v, fib, mu_code, phi, beta, m, pred, s0mu, chiS, chiZ,
                 generic=True):
    """Finite polynomial control pi, S' = X minus Z.  fib = equation of the
    affine fibre {u=c} as a plane curve in variables v (placeholder C).
    pred = {c: predicted total affine delta}; s0mu = generic Milnor numbers
    at Sigma_0.  Checks: drop values, delta per value, genus drop,
    tangency count T = zeta-1-K, and the identity (star)."""
    v1, v2 = v.split(',')
    prod = '*'.join('(c-(%s))' % c for c in pred) or '1'
    code = '''ring Re=0,(%s,c),dp; poly g=%s;
ideal I=std(radical(eliminate(ideal(g,diff(g,%s),diff(g,%s)),%s*%s)));
ideal Pr=std(ideal(%s));
print("RES dropset "+string(size(reduce(I,Pr))==0 && size(reduce(Pr,I))==0));
%s
ring Rs=0,(s),dp; poly U=%s; poly V=%s; poly h=U+(%s)*V;
print("RES zeta "+string(deg(h))); print("RES K "+string(deg(gcd(diff(U,s),diff(V,s)))));
''' % (v, fib.replace('C', 'c'), v1, v2, v1, v2, prod, mu_code, phi[0], phi[1], beta)
    for i, c in enumerate(list(pred) + ['7/5']):
        code += '''ring G%d=0,(%s),dp; poly g=%s; list nor=normal(ideal(g),"withDelta");
print("RES delta%d "+string(nor[3][2])); list F=factorize(g);
print("RES irr%d "+string(size(F[1])==2 && F[2][2]==1));
print("RES genus%d "+string(genus(ideal(g))));
''' % (i, v, fib.replace('C', '(%s)' % c), i, i, i)
    R = sing(code)
    print('%-30s mu=%s zeta=%s K=%s dropset_ok=%s' % (name, R['mu'], R['zeta'], R['K'], R['dropset']))
    n = len(pred)
    gg = int(R['genus%d' % n])
    check('generic fibre smooth (delta=0), genus %d' % gg, R['delta%d' % n] == '0')
    check('drop values = predicted sites %s' % list(pred), R['dropset'] == '1')
    for i, c in enumerate(pred):
        dl, irr, gc = int(R['delta%d' % i]), R['irr%d' % i] == '1', int(R['genus%d' % i])
        check('c=%s total delta %d = predicted %d' % (c, dl, pred[c]), dl == pred[c])
        if irr and R['irr%d' % n] == '1':
            check('c=%s genus drop %d = delta (irreducible)' % (c, gg - gc), gg - gc == dl)
        else:
            print('       c=%s fibre reducible: Euler form only' % c)
    mu, zeta, K = int(R['mu']), int(R['zeta']), int(R['K'])
    if generic:
        check('tangency count zeta-1-K = %d = #tangency sites' % (zeta - 1 - K),
              zeta - 1 - K == len(pred) - len(s0mu) and zeta - 1 - K >= 1)
    check('(star) mu-chi(S\')-m chi(Z) = (m-1)K - sum mu_x^gen',
          mu - chiS - m*chiZ == (m-1)*K - sum(s0mu))

MU2 = 'ring Rm=0,(z,w),dp; print("RES mu "+string(vdim(std(ideal(%s-3/7,%s-5/11)))));'
print('== G1 Whitney pi=(w,z^3+wz), generic u=P+2Q: cusp line c=0 is NOT a site')
global_model('G1', 'z,w', 'w+2*(z^3+w*z)-C', MU2 % ('w', 'z^3+w*z'),
             ('-3*s^2', '-2*s^3'), '2', 2, {'-1/4': 1}, [], 0, 1)
print('== G1\' same map, tangent-cone direction u=Q: the cusp site switches on')
global_model('G1t', 'z,w', 'z^3+w*z-C', MU2 % ('w', 'z^3+w*z'),
             ('-3*s^2', '-2*s^3'), '0', 2, {'0': 1}, [], 0, 1, generic=False)
print('== G2 rank-0 pi=(z^2+w^3,zw), u=P+2Q: one Sigma_0 site + one tangency')
global_model('G2', 'z,w', 'z^2+w^3+2*z*w-C', MU2 % ('z^2+w^3', 'z*w'),
             ('540*s^6', '108*s^5'), '2', 2, {'0': 1, '-4/27': 1}, [1], 0, 1)
print('== G3 cyclic pi=(z^3+w^2,w) over a smooth parabola, u=P+2Q')
global_model('G3', 'z,w', 'z^3+w^2+2*w-C', MU2 % ('z^3+w^2', 'w'),
             ('s^2', 's'), '2', 3, {'-1': 1}, [], 0, 1)
for m in (2, 3, 4):
    print('== G4 X={z^%d=y^2-x^3} singular, pi=(x,y), u=x+2y' % m)
    mu3 = ('ring Rm=0,(x,y,z),dp; print("RES mu "+string(vdim(std(ideal('
           'z^%d-y^2+x^3,x-3/7,y-5/11)))));' % m)
    global_model('G4 m=%d' % m, 'y,z', 'z^%d-y^2+(C-2*y)^3' % m, mu3,
                 ('s^2', 's^3'), '2', m,
                 {'0': (gcd(m, 2) - 1 + (m - 1)) // 2, '1/27': m // 2}, [m - 1], 0, 1)

print('ALL OK' if OK else 'SOME CHECK FAILED')
sys.exit(0 if OK else 1)
