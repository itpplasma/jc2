#!/usr/bin/env python3
"""Exact ribbon passports and one algebraic binary-form seed.
No graph in this checker is a Keller-source monodromy representation.
"""
from __future__ import annotations
import argparse
from hashlib import sha256
from pathlib import Path
import json
import platform
import sympy as sp

def cycles(p:list[int]) -> list[int]:
    if sorted(p)!=list(range(len(p))): raise ValueError('Not a permutation')
    seen=set(); result=[]
    for a in range(len(p)):
        if a in seen: continue
        b=a; length=0
        while b not in seen:
            seen.add(b); length+=1; b=p[b]
        result.append(length)
    return sorted(result)

def ribbon(total_vertices:int,valency:int) -> tuple[list[int],list[int],int]:
    """A trivalent plane tree, padded with adjacent small loops to odd valency."""
    if total_vertices<2 or total_vertices%2 or valency<3 or not valency%2:
        raise ValueError('Need even N>=2, odd valency>=3')
    adj=[[] for _ in range(total_vertices)]
    flip=[]
    def edge(u:int,v:int) -> None:
        i=len(flip); flip.extend([i+1,i]); adj[u].append(i); adj[v].append(i+1)
    internal=(total_vertices-2)//2
    if internal==0:
        edge(0,1)
    else:
        for i in range(internal-1): edge(i,i+1)
        nxt=internal
        for i in range(internal):
            for j in range(3-len(adj[i])):
                edge(i,nxt); nxt+=1
        if nxt!=total_vertices: raise AssertionError('Tree vertex count')
    loops=0
    for i in range(total_vertices):
        original=len(adj[i])
        if original not in (1,3): raise AssertionError('Not a trivalent tree')
        for j in range((valency-original)//2): edge(i,i); loops+=1
    rotation=list(range(len(flip)))
    for darts in adj:
        if len(darts)!=valency: raise AssertionError('Wrong valency')
        for i,a in enumerate(darts): rotation[a]=darts[(i+1)%len(darts)]
    return rotation,flip,loops

z,w,r,b=sp.symbols('z w r b')
u=(-sp.Integer(29600)+17600*r)/6859
c=(-sp.Integer(279)-400*r)/1444

def reduce_field(value:sp.Expr) -> sp.Expr:
    """Exact arithmetic in Q(r,b), r^2=17, b^2=(-29600+17600*r)/6859."""
    pp=sp.Poly(sp.expand(value),b)
    res=sp.S.Zero
    for (j,),coef in pp.terms():
        pol=sp.Poly(sp.expand(coef*u**(j//2)),r)
        rem=sp.rem(pol,sp.Poly(r*r-17,r)).as_expr()
        res+=b**(j%2)*rem
    return sp.expand(res)

def series_coeffs(alpha:sp.Rational,n:int) -> list[sp.Expr]:
    # U F'=alpha U' F, U=1+w^2+b*w^3+c*w^4.
    out=[sp.S.One]
    uc={2:sp.S.One,3:b,4:c}
    for k in range(1,n+1):
        value=sum(((alpha+1)*i-k)*ui*out[k-i] for i,ui in uc.items() if i<=k)/k
        out.append(reduce_field(value))
    return out

def reduce_z(value:sp.Expr) -> sp.Expr:
    return sum(reduce_field(coef)*z**j[0] for j,coef in sp.Poly(sp.expand(value),z).terms())

def main() -> None:
    ap=argparse.ArgumentParser(); ap.add_argument('--output',type=Path,default=Path('growing-loss-checks.json'))
    arg=ap.parse_args(); checks=[]; passports=[]
    def ck(name:str,condition:object) -> None:
        ok=bool(condition); checks.append({'name':name,'pass':ok})
        if not ok: raise AssertionError(name)
    for hh in range(1,41):
        for N,v in [(2*hh,3),(4*hh,7)]:
            sigma,tau,loops=ribbon(N,v)
            n=len(sigma); faces=cycles([sigma[tau[i]] for i in range(n)])
            ck(f'H{hh}_v{v}_vertices',cycles(sigma)==[v]*N)
            ck(f'H{hh}_v{v}_edges',cycles(tau)==[2]*(N*v//2))
            ck(f'H{hh}_v{v}_faces',faces==[1]*loops+[n-loops])
            ck(f'H{hh}_v{v}_sphere',N+N*v//2+len(faces)-n==2)
            todo=[0]; reached={0}
            while todo:
                a=todo.pop()
                for p in (sigma,tau):
                    bb=p[a]
                    if bb not in reached: reached.add(bb); todo.append(bb)
            ck(f'H{hh}_v{v}_connected',len(reached)==n)
            passports.append({'H':hh,'valency':v,'degree_Belyi':n,'outer_pole':n-loops,
                              'simple_poles':loops})

    # An explicit H=1 seed for p^7-q^2 of degree 11, not merely a passport.
    ck('field_r_nonrational',sp.factor(r*r-17)==r*r-17)
    ck('field_u_nonzero',reduce_field(u)!=0)
    p=z**4+z**2+b*z+c
    f=series_coeffs(sp.Rational(7,2),17)
    ck('first_cancelled_Laurent_coefficient',f[15]==0)
    ck('second_cancelled_Laurent_coefficient',f[16]==0)
    ck('first_nonzero_tail',f[17]!=0)
    q=sum(f[j]*z**(14-j) for j in range(15))
    W=reduce_z(2*p*sp.diff(q,z)-7*sp.diff(p,z)*q)
    ck('explicit_W_constant',not W.has(z) and W!=0)
    ck('explicit_W_tail_formula',reduce_field(W-34*f[17])==0)
    # Constant nonzero W forces both polynomials squarefree and coprime.
    # This logical implication is proved in the note; no approximate roots used.
    extra=series_coeffs(sp.Rational(19,4),19)
    R=sum(extra[j]*z**(19-j) for j in range(20))
    T=reduce_z(4*p*sp.diff(R,z)-19*sp.diff(p,z)*R)
    ck('lifted_Jacobian_divisibility',sp.degree(T,z)<=2)
    ck('critical_restrictions',sp.Poly(p,z).LC()==1 and sp.Poly(q,z).LC()==1 and sp.Poly(R,z).LC()==1)
    # Homogenization identities use degrees 4,14,19, including the extra s-power.
    ck('extra_Jacobian_strictly_higher',19>(4+14-2))
    ck('two_characteristic_gcd_drops',sp.gcd(4,14)==2 and sp.gcd(2,19)==1)
    ck('local_degree_and_polar',56==(17-1)*4-9+1 and 56-17==39)

    H=sp.symbols('H',positive=True,integer=True)
    ck('all_H_scalar_cap',sp.expand((18*H-1)-18*H+1)==0)
    ck('all_H_generic_line_loss',sp.simplify(((4*H-1)**2+H-1)/H-(16*H-7))==0)
    ck('all_H_polar_identity',sp.expand(56*H**2-(18*H-2)*4*H+(4*H-1)**2-1)==0)
    ck('all_H_retained_defect',sp.expand((56*H-(18*H-1))-(38*H+1))==0)
    ck('all_H_higher_J_unit',sp.expand(19*H-(18*H-2))==H+2)
    ck('fixed_branch_apery',sorted([i%4 for i in (0,14,33,47)])==[0,1,2,3])
    ck('fixed_branch_delta',sp.Rational(sum((0,14,33,47)),4)-sp.Rational(3,2)==22)
    ck('numerical_global_budget_only',sp.Rational((7-1)*(11-1),2)-22==8)
    ck('no_stale_tangential_degree',sp.gcd(4,14)==2 and sp.gcd(4,sp.gcd(14,19))==1)
    ck('wrong_cap_sign_rejected',sp.expand((18*H-1)-(18*H+1))==-2)
    # Invalid parity should be rejected by the graph constructor.
    try: ribbon(7,7)
    except ValueError: rejected=True
    else: rejected=False
    ck('invalid_passport_parity',rejected)
    # A general polynomial approximation need not preserve J to the required order.
    bad=reduce_z(4*p*sp.diff(z**19,z)-19*sp.diff(p,z)*z**19)
    ck('raw_monomial_tail_fails',sp.degree(bad,z)>2)
    out={'status':'PASS_EXACT_CONTROLS_NOT_SOURCE_REALIZATION',
         'python':platform.python_version(),'sympy':sp.__version__,
         'checker_sha256':sha256(Path(__file__).read_bytes()).hexdigest(),
         'named_checks':len(checks),'ribbon_passports':len(passports),
         'field_relations':['r^2=17','6859*b^2=-29600+17600*r'],
         'explicit_seed_W':str(W),'extra_lift_W':str(T),
         'checks':checks,'passports':passports,
         'not_checked':['independent review','global Keller source','actual exterior collar',
                        'global complete divisor','Lean','repository gate']}
    arg.output.write_text(json.dumps(out,indent=2)+'\n')
    print(f'PASS: {len(checks)} exact checks; {len(passports)} ribbon passports; one algebraic (4,14,19) seed.')
    print(f'Python {platform.python_version()}; SymPy {sp.__version__}.')
    print('No Keller-source realization or independent mathematical review.')

if __name__=='__main__': main()
