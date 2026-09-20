#!/usr/bin/env python3
"""S08: Euler/escape identities for the components of Sigma = F^{-1}(S).

Checked identities (notation of 00-framework.md, section 1-3):
 (H)  chi(Sigma_l^nu) = d_l * chi(h_i^nu) - E_l            [Riemann-Hurwitz]
 (G)  chi(Sigma)      = sum_l chi(Sigma_l^nu) - (Btot - Ntot)
 (St) chi(Sigma)      = sum_i d_i (chi(h_i^nu) - beta_i) + Ntot   [stratification]
 (E)  sum_l E_l       = sum_i d_i beta_i - Btot            [(H)+(G)+(St)]
 (Et) Btot            = sum_p n_p b_p                      [needs ETALE F]
 (E1) sum_p (mu-n_p)  = (mu-1) - sum_i m_i (chi(h_i^nu) - beta_i)
      [= (mu-1) + sum_i m_i(beta_i-1) when every h_i^nu = A^1, i.e. Jelonek]
"""
import sympy as sp

x, y, t = sp.symbols('x y t')


def check(passport, name, expect_etale=True):
    mu = passport['mu']
    comps = passport['components']        # per target component h_i
    Sp = passport['Sp']                   # list of dicts: n_p, b_p, on=[i,...]
    sig = passport['sigma_components']    # per source component: i, d_l, E_l, chi
    ok = {}
    Ntot = sum(p['n_p'] for p in Sp)
    Btot = passport['Btot']
    # (H) per component
    ok['H'] = all(sc['chi'] == sc['d_l']*comps[sc['i']]['chi_nu'] - sc['E_l']
                  for sc in sig)
    # d_i = sum of d_l over components above h_i
    ok['deg'] = all(comps[i]['d_i'] == sum(sc['d_l'] for sc in sig if sc['i'] == i)
                    for i in comps)
    chi_sigma = passport['chi_Sigma']
    ok['G'] = (chi_sigma == sum(sc['chi'] for sc in sig) - (Btot - Ntot))
    ok['St'] = (chi_sigma == sum(comps[i]['d_i']*(comps[i]['chi_nu']
                                 - comps[i]['beta_i']) for i in comps) + Ntot)
    ok['E'] = (sum(sc['E_l'] for sc in sig)
               == sum(comps[i]['d_i']*comps[i]['beta_i'] for i in comps) - Btot)
    ok['Et'] = (Btot == sum(p['n_p']*p['b_p'] for p in Sp))
    lhs = sum(mu - p['n_p'] for p in Sp)
    rhs = (mu - 1) - sum(comps[i]['m_i']*(comps[i]['chi_nu'] - comps[i]['beta_i'])
                         for i in comps)
    ok['E1'] = sp.simplify(lhs - rhs) == 0
    print(f'  {name}')
    for k in ['H', 'deg', 'G', 'St', 'E', 'Et', 'E1']:
        flag = 'PASS' if ok[k] else 'FAIL'
        if k == 'Et' and not expect_etale:
            flag += '  (expected: F is not etale here)'
        print(f'    {k:4s}: {flag}')
    return ok


print('=' * 68)
print('CONTROL A (non-Keller, proper): F=(x,y^2), S = discriminant {v=0}')
print('=' * 68)
print('  Sigma = V(Q)_red = {y=0} -> {v=0}, (x,0)->(x,0), iso')
A = dict(mu=2, chi_Sigma=1, Btot=0,
         components={1: dict(d_i=1, m_i=1, beta_i=0, chi_nu=1)},
         Sp=[], sigma_components=[dict(i=1, d_l=1, E_l=0, chi=1)])
check(A, 'passport A')

print('=' * 68)
print('CONTROL B (non-Keller, quasi-finite): F_2=(x, x y^2+y)')
print('=' * 68)
P2, Q2 = x, x*y**2 + y
print('  S = {u=0} u {4uv+1=0};  pullbacks:',
      sp.factor(P2), '   and', sp.factor(sp.expand(4*P2*Q2 + 1)))
print('  Sigma_1={x=0}~A^1 -> h_1={u=0}~A^1 iso;  Sigma_2={2xy+1=0}~C* -> h_2~C* iso')
B = dict(mu=2, chi_Sigma=1 + 0, Btot=0,
         components={1: dict(d_i=1, m_i=1, beta_i=0, chi_nu=1),
                     2: dict(d_i=1, m_i=1, beta_i=0, chi_nu=0)},
         Sp=[], sigma_components=[dict(i=1, d_l=1, E_l=0, chi=1),
                                  dict(i=2, d_l=1, E_l=0, chi=0)])
check(B, 'passport B')
print('  independent check chi(X-Sigma) = mu*chi(T-S):',
      1 - (1 + 0), '=', 2*(1 - (1 + 0)))

print('=' * 68)
print('CONTROL C (non-Keller, NOT etale over S): F=(x, y^3+xy), S = cusp')
print('=' * 68)
P3, Q3 = x, y**3 + x*y
A3 = sp.expand(4*P3**3 + 27*Q3**2)
print('  a(P,Q) =', sp.factor(A3), '  (non-reduced)')
print('  Sigma_red = {x+3y^2=0} u {4x+3y^2=0}: two smooth parabolas,')
print('  both mapping isomorphically onto the cusp normalization A^1,')
print('  meeting only at the origin (tacnode), which lies over the cusp point.')
C = dict(mu=3, chi_Sigma=1, Btot=2,
         components={1: dict(d_i=2, m_i=1, beta_i=1, chi_nu=1)},
         Sp=[dict(n_p=1, b_p=1)],
         sigma_components=[dict(i=1, d_l=1, E_l=0, chi=1),
                           dict(i=1, d_l=1, E_l=0, chi=1)])
check(C, 'passport C', expect_etale=False)
print('  -> (Et) fails exactly as it must: Sigma has 2 branches over the cusp')
print('     point while n_p*b_p = 1. F is not etale at the origin (J=3y^2+x).')

print('=' * 68)
print('HYPOTHETICAL KELLER PASSPORT: k=1, S irreducible with a single node')
print('=' * 68)
mu = sp.Symbol('mu', positive=True, integer=True)
m, n_p = sp.symbols('m n_p', integer=True)
lhs = mu - n_p
rhs = (mu - 1) - m*(1 - 2)
print('  (E1) with k=1, chi_nu=1, beta_1=2:  mu - n_p =', sp.expand(rhs))
print('  =>  n_p =', sp.solve(sp.Eq(lhs, rhs), n_p)[0],
      '  and n_p >= 0, m >= 1  =>  m = 1, n_p = 0')
for MU in [2, 5, 17]:
    K1 = dict(mu=MU, chi_Sigma=-(MU - 1), Btot=0,
              components={1: dict(d_i=MU - 1, m_i=1, beta_i=2, chi_nu=1)},
              Sp=[dict(n_p=0, b_p=2)],
              sigma_components=[dict(i=1, d_l=1, E_l=2, chi=-1)]*(MU - 1))
    check(K1, f'node passport, mu={MU}, all d_l=1')
K1b = dict(mu=5, chi_Sigma=-4, Btot=0,
           components={1: dict(d_i=4, m_i=1, beta_i=2, chi_nu=1)},
           Sp=[dict(n_p=0, b_p=2)],
           sigma_components=[dict(i=1, d_l=4, E_l=8, chi=-4)])
check(K1b, 'node passport, mu=5, one component of degree 4')

print('=' * 68)
print('MUTATION CONTROLS (each must FAIL the identity it breaks)')
print('=' * 68)
import copy
M1 = copy.deepcopy(K1b); M1['Sp'] = [dict(n_p=1, b_p=2)]; M1['Btot'] = 2
check(M1, 'M1: n_p = 1 instead of 0  (breaks E1, and G/St)')
M2 = copy.deepcopy(K1b); M2['sigma_components'][0]['E_l'] = 9
check(M2, 'M2: E_l off by one        (breaks H and E)')
M3 = copy.deepcopy(K1b); M3['sigma_components'][0]['d_l'] = 2
check(M3, 'M3: d_l = 2 instead of 4  (breaks deg and H)')
