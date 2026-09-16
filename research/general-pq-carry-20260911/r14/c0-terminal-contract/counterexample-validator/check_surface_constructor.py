#!/usr/bin/env python3
"""Independent review of X2/04's surface-to-native-plane sufficient arrow."""
import hashlib,json,platform
from pathlib import Path
from itertools import product
import sympy as s
from surface_validator import q,w,r,x,y,phi,normal_form,surface_bracket,validate_surface,bounded_coefficient_system
from validate import Field,parse_poly,native_jacobian,expression
checks=[]

def check(name,test):
    checks.append({'name':name,'pass':bool(test)})
    if not test:raise AssertionError(name)

def jac(F,G):return s.expand(s.diff(F,x)*s.diff(G,y)-s.diff(F,y)*s.diff(G,x))

def qq_rows(expr):
    return [{'powers':list(m),'coefficient':str(c)} for m,c in s.Poly(expr,x,y).terms()]

def term(p,c='1'):return {'powers':list(p),'coefficient':c}

def main():
    k=Field({'type':'QQ'})
    for n in (2,3,4,5):
        image=phi(n)
        rel=q**n*r-w*(w-1)
        check(f'polynomial surface relation n={n}',s.expand(rel.subs(image,simultaneous=True))==0)
        for v in (q,w,r):
            check(f'relation Poisson central {v} n={n}',s.expand(surface_bracket(rel,v,n))==0)
        for F,G,expected in [(q,w,q**n),(q,r,2*w-1),(w,r,n*r*q**(n-1))]:
            target=s.expand(n*expected.subs(image,simultaneous=True))
            pp,qq=image[F],image[G]
            check(f'bracket pullback symbolic {F},{G} n={n}',s.expand(jac(pp,qq)-target)==0)
            jmanual=native_jacobian(parse_poly(qq_rows(pp),k),parse_poly(qq_rows(qq),k),k)
            check(f'bracket pullback sparse {F},{G} n={n}',s.expand(expression(jmanual,k,x,y)-target)==0)
        sum_brackets=surface_bracket(q,r*(2*w-1),n)-s.Rational(6,n-1)*surface_bracket(w,r*q,n)
        check(f'unit is sum not assumed single n={n}',normal_form(sum_brackets-1,k,n)==0)
    for point in [(1,0),(-1,-2)]:
        image=phi(4)
        values=tuple(f.subs({x:point[0],y:point[1]}) for f in image.values())
        check(f'fixed native collision {point}',values==(1,1,0))
    D=1+x**4*y
    image=phi(4)
    check('birational field recovery x',s.cancel(image[q]/D-x)==0)
    check('birational field recovery y',s.cancel((D-1)*D**4/image[q]**4-y)==0)
    payload={'field':{'type':'QQ'},'F':[term((1,0,0))],'G':[term((0,0,1))]}
    result=validate_surface(payload)
    check('q,r gives collision but is not bracket one',not result['bracket_one'] and not result['terminal_certificate'] and result['native_validation']['equal_images'])
    check('q,r nonconstant native Jacobian independently rejected',not result['native_validation']['constant_nonzero_jacobian'] and result['native_validation']['jacobian_evaluators_agree'])
    zero=validate_surface({'field':{'type':'QQ'},'F':[],'G':[]})
    check('zero pair rejected without parser failure',not zero['terminal_certificate'] and not zero['bracket_one'])
    # General mixed normal-form polynomials: the chain rule must retain all terms.
    FF=q+w*r+q*r;GG=r-w*q+r*r
    residual=normal_form(surface_bracket(FF,GG),k)
    pp=FF.subs(image,simultaneous=True);qq=GG.subs(image,simultaneous=True)
    check('mixed full chain rule',s.expand(jac(pp,qq)-4*residual.subs(image,simultaneous=True))==0)
    algebraic={'field':{'type':'number_field','minimal_polynomial':['-2','0','1']},
               'F':[term((1,0,0),['0','1'])],'G':[term((0,0,1),['0','1/2'])]}
    out=validate_surface(algebraic)
    check('number field native decoder independently checked',out['native_validation']['jacobian_evaluators_agree'] and out['native_validation']['collision_evaluators_agree'] and not out['terminal_certificate'])
    # Construct the entire finite support system, without solving or imposing
    # restrictions borrowed from corner/H9. All bilinear coefficient rows kept.
    support=list(product(range(2),range(2),range(2)))
    F,G,fc,gc,rows=bounded_coefficient_system(support,support)
    check('surface constant source coefficient retained',(0,0,0) in rows)
    check('normal form has no w squared',all(p[1]<=1 for p in rows))
    check('all equations bilinear-or-constant',all(s.Poly(c,*fc,*gc).total_degree()<=2 for c in rows.values()))
    reconstructed=sum(c*q**i*w**j*r**l for (i,j,l),c in rows.items())
    raw=surface_bracket(F,G)-1
    # Independent monic reduction by explicit recurrence w^k=w^(k-1)+q^4*r*w^(k-2).
    wp={0:s.Integer(1),1:w}
    for j in range(2,int(s.degree(raw,w))+1):wp[j]=s.expand(wp[j-1]+q**4*r*wp[j-2])
    reduced=sum(s.Poly(raw,w).nth(j)*wp[j] for j in range(int(s.degree(raw,w))+1))
    check('every bounded surface coefficient kept',s.expand(reconstructed-reduced)==0)
    out={'passed':len(checks),'failed':0,'source_commit':'a4a52d98d2058675f488e89827dcbbd79e2d388f',
         'source_path':'r14/x2-plane-construction/04-native-poisson-producer.md',
         'scope':'Sufficient polynomial decoder/bracket/collision arrow, not an actual bracket-one pair',
         'fixed_collision':[[1,0],[-1,-2]],'bounded_example_variables':len(fc)+len(gc),
         'bounded_example_equations':len(rows),'bounded_example_solved':False,
         'terminal_certificate':False,'python':platform.python_version(),'sympy':s.__version__,
         'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
         'validator_sha256':hashlib.sha256(Path(__file__).with_name('surface_validator.py').read_bytes()).hexdigest()}
    print(json.dumps(out,indent=2,sort_keys=True))

if __name__=='__main__':main()
