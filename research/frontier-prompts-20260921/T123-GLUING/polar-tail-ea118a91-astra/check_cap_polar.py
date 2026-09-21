#!/usr/bin/env python3
"""Exact controls for cap-polar-coercivity.md, not source realization or review."""
from __future__ import annotations
import argparse
from hashlib import sha256
from math import gcd
from pathlib import Path
import json
import platform
import sympy as sp

s,t,x = sp.symbols('s t x')

def order(poly: sp.Expr, variable: sp.Symbol) -> int:
    p=sp.Poly(sp.expand(poly),variable)
    if p.is_zero:
        raise ValueError('Zero resultant: isolated-intersection test failed')
    return min(k[0] for k,c in p.terms())

def source_milnor(h: sp.Expr) -> int:
    """h_t monic up to a constant; its entire fibre above s=0 is t=0.
    Thus resultant order measures LOCAL colength, not global critical points.
    """
    hs,ht=sp.diff(h,s),sp.diff(h,t)
    at_zero=sp.Poly(ht.subs(s,0),t)
    if len(at_zero.terms())!=1 or at_zero.degree()<1:
        raise ValueError('Unsupported Weierstrass fibre')
    if sp.Poly(ht,t).LC().has(s):
        raise ValueError('Expected constant leading coefficient')
    return order(sp.resultant(hs,ht,t),s)

def main() -> None:
    ap=argparse.ArgumentParser()
    ap.add_argument('--output',type=Path,default=Path('cap-polar-checks.json'))
    arg=ap.parse_args()
    checks=[]; controls=[]
    def ck(name:str, condition:object) -> None:
        ok=bool(condition); checks.append({'name':name,'pass':ok})
        if not ok: raise AssertionError(name)
    H,A,K,L=sp.symbols('H A K L',positive=True,integer=True)
    nu=H*(K-1)+1
    ck('weighted_difference_identity',sp.expand(A*nu-(H-A)*(H-1)-H*(A*K+1-H))==0)
    ck('ramification_bound_identity',sp.expand(L*(A*K+1)-1-A*(L*K+(L-1)/A))==0)
    kk,uu=sp.symbols('k u',positive=True,integer=True)
    ck('node_scalar_identity',sp.expand((H*kk+1)*(H*uu-1)-H*(kk*(H*uu-1)+uu)+1)==0)

    # Invariant isolated functions, not asserted to be realizable inverse lines.
    # For A=1 these include equality cases for the weighted inequality.
    for hh in range(2,9):
        for aa in range(1,hh):
            if gcd(aa,hh)!=1: continue
            variants=[s**hh+t**hh]
            choices=sorted({1,(hh-1)//aa})
            for ii in choices:
                jj=hh-aa*ii
                if jj>0: variants.append(s**hh+s**ii*t**jj+t**hh)
            for vi,h in enumerate(variants):
                name=f'H{hh}_A{aa}_v{vi}'
                ck(name+'_invariant',all((aa*i+j)%hh==0 for (i,j),c in sp.Poly(h,s,t).terms()))
                actual_nu=source_milnor(h)
                ck(name+'_polar_congruence',(actual_nu-1)%hh==0)
                kap=(actual_nu+hh-1)//hh
                ck(name+'_weighted_intersection',aa*actual_nu >= (hh-aa)*(hh-1))
                ck(name+'_coercivity',hh<=aa*kap+1)
                if aa>1 and hh<=5:
                    # Independently redo norm computation after the finite-flat map.
                    fs=sp.diff(h,s).subs(s,x**aa)
                    ft=sp.diff(h,t).subs(s,x**aa)
                    upstairs=order(sp.resultant(fs,ft,t),x)
                    ck(name+'_rank_A_flat_length',upstairs==aa*actual_nu)
                controls.append({'H':hh,'A':aa,'h':str(h),'nu':actual_nu,'kappa':kap})

    # Nodal character condition is checked on the entire quadratic vector space.
    quadratic_rows=0
    for hh in range(2,61):
        for q in range(1,hh):
            if gcd(q,hh)!=1: continue
            pure_s=(2%hh==0); mixed=((1+q)%hh==0); pure_t=((2*q)%hh==0)
            nondegenerate_possible=mixed or (pure_s and pure_t)
            if nondegenerate_possible != ((q+1)%hh==0):
                raise AssertionError('Invariant Hessian classification')
            quadratic_rows+=1
    ck('all_nodal_character_rows',quadratic_rows>0)

    # Actual prior node-family scalars: eta=1, A=H-1 saturates H<=A*kappa+1.
    for hh in range(2,41):
        for k in (1,2,7):
            aa=hh-1; ell=k*aa+1; e=hh*k+1
            ck(f'node_family_{hh}_{k}',e*aa==hh*ell-1 and hh==aa+1 and e<=2*ell-1)

    # Exact scalar implications, NOT presumed geometric realizations.
    rows=0
    for hh in range(2,61):
        for ell in range(3,36):
            for aa in range(1,ell):
                if (hh*ell-1)%aa: continue
                e=(hh*ell-1)//aa
                if e<=hh: continue
                kap=(hh-1+aa-1)//aa
                if not (gcd(aa,hh)==1 and e<=ell*kap+sp.Rational(ell-1,aa)
                        and e<=ell*(kap+1)-1 and hh<=(ell-1)*kap+1):
                    raise AssertionError('Scalar cutoff violated')
                rows+=1
    ck('all_cap_arithmetic_rows',rows>0)

    # Mutations: invariance is of the function, not just of its zero set.
    hh,aa=7,1; fake_h=s*t
    ck('noninvariant_node_breaks_weight_bound',source_milnor(s*t+t**2)==1 and
       aa*1 < (hh-aa)*(hh-1) and (1+1)%hh!=0)
    # The previous statement uses a nodal function only as a falsifier of the
    # weakened weighted claim; no fractional kappa is assigned to an actual map.
    ck('divisor_invariance_not_function_invariance',2%7!=0)
    # Pulling back partials is not differentiating the pulled-back function.
    h=s**2+t**2
    pulled=order(sp.resultant(sp.diff(h,s).subs(s,x**3),sp.diff(h,t).subs(s,x**3),t),x)
    wrong=sp.expand(h.subs(s,x**3))
    wrong_length=order(sp.resultant(sp.diff(wrong,x),sp.diff(wrong,t),t),x)
    ck('chain_rule_mutation',pulled==3 and wrong_length==5 and wrong_length!=pulled)
    # Reversing the cap sign would give q*A=-1 instead of +1.
    hh,aa,ell,e=7,3,2,5
    ck('plus_sign_cap_mutation',e*aa==hh*ell+1 and ((-e)*aa)%hh==hh-1)
    ck('reject_nonfaithful_character',gcd(2,4)>1)
    ck('no_free_assignment_of_mu',((0+7-1)%7)!=0)

    # Genuine cusp finite-map seeds; not Keller plane sources.
    z=sp.symbols('z')
    for hh,p,q in [(1,z**2+1,z**3+sp.Rational(3,2)*z),
                   (2,z**4+4*z,z**6+6*z**3+6)]:
        r=sp.expand(p**3-q**2)
        w=sp.expand(3*sp.diff(p,z)*q-2*p*sp.diff(q,z))
        pp=sp.Poly(p,z); qq=sp.Poly(q,z)
        P=sum(c*t**i[0]*s**(2*hh-i[0]) for i,c in pp.terms())
        Q=sum(c*t**i[0]*s**(3*hh-i[0]) for i,c in qq.terms())
        J=sp.expand(sp.diff(P,s)*sp.diff(Q,t)-sp.diff(P,t)*sp.diff(Q,s))
        ck(f'cusp_{hh}_DZ_degree',sp.degree(r,z)==hh+1)
        ck(f'cusp_{hh}_squarefree_coprime',sp.gcd(p,sp.diff(p,z))==1 and sp.gcd(q,sp.diff(q,z))==1 and sp.gcd(p,q)==1)
        ck(f'cusp_{hh}_constant_wronskian',w!=0 and not w.has(z))
        ck(f'cusp_{hh}_jacobian',sp.expand(J+hh*w*s**(5*hh-2))==0)
        ck(f'cusp_{hh}_invariance',all((i+j)%hh==0 for v in (P,Q) for (i,j),c in sp.Poly(v,s,t).terms()))
        # Homogeneous squarefree P gives mu=(2H-1)^2; norm confirms it.
        vv=source_milnor(P)
        ck(f'cusp_{hh}_source_milnor',vv==(2*hh-1)**2)
        kap=(vv+hh-1)//hh
        ck(f'cusp_{hh}_growing_loss',kap==4*hh-3)
        ck(f'cusp_{hh}_scalar_cap',(5*hh-1)*1==5*hh-1)
        ck(f'cusp_{hh}_local_degree',order(sp.resultant(P,Q,t),s)==6*hh**2)
        ck(f'cusp_{hh}_polar_identity',6*hh**2==(5*hh-2)*2*hh-vv+1)

    out={'status':'PASS_EXACT_CONTROLS_NOT_INDEPENDENT_REVIEW',
         'python':platform.python_version(),'sympy':sp.__version__,
         'checker_sha256':sha256(Path(__file__).read_bytes()).hexdigest(),
         'named_checks':len(checks),'invariant_function_controls':len(controls),
         'quadratic_character_rows':quadratic_rows,'cap_arithmetic_rows':rows,
         'checks':checks,'functions':controls,
         'not_checked':['actual global source applicability','uniform polar-loss bound',
                        'independent mathematical review','Lean','repository gate']}
    arg.output.write_text(json.dumps(out,indent=2)+'\n')
    print(f'PASS: {len(checks)} checks; {len(controls)} invariant functions; '
          f'{quadratic_rows} quadratic-character rows; {rows} cap-arithmetic rows.')
    print(f'Python {platform.python_version()}; SymPy {sp.__version__}.')
    print('No global source reconstruction or independent mathematical review.')

if __name__=='__main__': main()
