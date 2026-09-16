#!/usr/bin/env python3
"""QQ/even-n exact witness audit: SymPy quotient; independent Fraction native J.

Input JSON: {"field":"Q", "n":4, "F":[[i,j,k,"a/b"],...], "G":[...]}.
Exponents are q,w,r powers. Negative exponents and inexact coefficients are
rejected. Unsupported fields/odd n require another verifier, not a no-pair verdict.
No equation solver, finite support claim, or universal theorem is implemented.
"""
from __future__ import annotations
import argparse, hashlib, json, math, platform, random
from fractions import Fraction as R
from pathlib import Path
import sympy as s
q,w,r=s.symbols('q w r')
Poly=dict[tuple[int,int],R]

def add(a:Poly,b:Poly)->Poly:
    out=a.copy()
    for e,c in b.items(): out[e]=out.get(e,R(0))+c
    return {e:c for e,c in out.items() if c}
def scale(a:Poly,c:R)->Poly: return {e:v*c for e,v in a.items() if v*c}
def mul(a:Poly,b:Poly)->Poly:
    out:Poly={}
    for (i,j),c in a.items():
        for (k,l),d in b.items():
            e=(i+k,j+l); out[e]=out.get(e,R(0))+c*d
    return {e:c for e,c in out.items() if c}
def power(a:Poly,n:int)->Poly:
    out={(0,0):R(1)}
    while n:
        if n&1: out=mul(out,a)
        n//=2
        if n: a=mul(a,a)
    return out
def diff(a:Poly,k:int)->Poly:
    out:Poly={}
    for e,c in a.items():
        if e[k]:
            f=list(e); f[k]-=1; out[tuple(f)]=c*e[k]
    return out
def jac(a:Poly,b:Poly)->Poly:
    return add(mul(diff(a,0),diff(b,1)),scale(mul(diff(a,1),diff(b,0)),R(-1)))
def at(a:Poly,x:R,y:R)->R: return sum((c*x**i*y**j for (i,j),c in a.items()),R(0))
def phi(n:int)->tuple[Poly,Poly,Poly]:
    D={(0,0):R(1),(n,1):R(1)}
    qn=mul({(1,0):R(1)},D)
    wn=power(D,n)
    rn={(n*(j-1),j):R(math.comb(n,j)) for j in range(1,n+1)}
    return qn,wn,rn

def parse_terms(rows)->s.Expr:
    if not isinstance(rows,list): raise ValueError('polynomial term array required')
    ans=s.Integer(0)
    for row in rows:
        if not isinstance(row,list) or len(row)!=4: raise ValueError('term is [i,j,k,"a/b"]')
        i,j,k,c=row
        if any(type(e) is not int or e<0 for e in (i,j,k)):
            raise ValueError('negative/noninteger exponent: localization not allowed')
        if not isinstance(c,str): raise ValueError('exact rational STRING required')
        v=R(c)
        ans+=s.Rational(v.numerator,v.denominator)*q**i*w**j*r**k
    return s.expand(ans)

def normal(e:s.Expr,n:int)->s.Expr:
    return s.groebner([w*w-w-q**n*r],w,r,q,domain=s.QQ).reduce(s.expand(e))[1]
def bracket(a:s.Expr,b:s.Expr,n:int)->s.Expr:
    e=q**n*(s.diff(a,q)*s.diff(b,w)-s.diff(a,w)*s.diff(b,q))
    e+=(2*w-1)*(s.diff(a,q)*s.diff(b,r)-s.diff(a,r)*s.diff(b,q))
    e+=n*r*q**(n-1)*(s.diff(a,w)*s.diff(b,r)-s.diff(a,r)*s.diff(b,w))
    return normal(e,n)
def compose(e:s.Expr,n:int)->Poly:
    native=phi(n); out:Poly={}; cache={}
    for powers,c in s.Poly(e,q,w,r,domain=s.QQ).terms():
        term={(0,0):R(int(c.p),int(c.q))}
        for axis,exponent in enumerate(powers):
            key=(axis,exponent)
            if key not in cache: cache[key]=power(native[axis],exponent)
            term=mul(term,cache[key])
        out=add(out,term)
    return out
def serial(a:Poly): return [[i,j,str(c)] for (i,j),c in sorted(a.items())]

def validate(data:dict)->dict:
    if data.get('field')!='Q': raise ValueError('UNSUPPORTED exact field; no mathematical rejection implied')
    n=data.get('n')
    if type(n) is not int or n<2 or n%2:
        raise ValueError('this collision verifier supports even integers n>=2 only')
    F0=parse_terms(data.get('F')); G0=parse_terms(data.get('G'))
    F=normal(F0,n); G=normal(G0,n)
    # Independent checks of representatives before using their normal forms.
    if compose(F0,n)!=compose(F,n) or compose(G0,n)!=compose(G,n):
        raise AssertionError('quotient-to-native representative inconsistency')
    B=bracket(F,G,n)
    P=scale(compose(F,n),R(1,n)); Q=compose(G,n)
    J=jac(P,Q)  # independent sparse Fraction differentiation in x,y
    if J!=compose(B,n): raise AssertionError('independent native chain rule failure')
    a=(R(1),R(0)); b=(R(-1),R(-2))
    image_a=(at(P,*a),at(Q,*a)); image_b=(at(P,*b),at(Q,*b))
    collision=(a!=b and image_a==image_b)
    passed=(B==1 and J=={(0,0):R(1)} and collision)
    return {'status':'EXACT-CANDIDATE-PASS' if passed else 'NOT-A-COUNTEREXAMPLE',
            'field':'Q','characteristic':0,'n':n,'polynomial_input':True,
            'normal_F':str(F),'normal_G':str(G),'bracket':str(B),
            'jacobian_is_one':J=={(0,0):R(1)},'distinct_collision':collision,
            'points':[['1','0'],['-1','-2']],
            'common_image':[str(v) for v in image_a] if collision else None,
            'P':serial(P),'Q':serial(Q),'J':serial(J)}

def selftest()->dict:
    names=[]
    def require(name,p):
        if not p: raise AssertionError(name)
        names.append(name)
    one={(0,0):R(1)}
    for n in (2,4,6):
        a,b,c=phi(n)
        require(f'phi relation n={n}',mul(power(a,n),c)==mul(b,add(b,scale(one,R(-1)))))
        require(f'J(q,w) n={n}',jac(a,b)==scale(power(a,n),R(n)))
        require(f'J(q,r) n={n}',jac(a,c)==scale(add(scale(b,R(2)),scale(one,R(-1))),R(n)))
        require(f'J(w,r) n={n}',jac(b,c)==scale(mul(c,power(a,n-1)),R(n*n)))
        for k,p in enumerate((a,b,c)):
            require(f'phi collision n={n} component={k}',at(p,R(1),R(0))==at(p,R(-1),R(-2)))
        for F,G in [([],[]),([[1,0,0,'1']],[[0,0,1,'1']]),
                    ([[1,0,0,'1']],[[0,1,1,'2'],[0,0,1,'-1']])]:
            result=validate({'field':'Q','n':n,'F':F,'G':G})
            require(f'false witness rejected n={n} F={F} G={G}',result['status']=='NOT-A-COUNTEREXAMPLE')
        rng=random.Random(1700+n)
        for trial in range(6):
            rows=lambda:[[rng.randrange(2),rng.randrange(3),rng.randrange(2),str(rng.randrange(-3,4))] for _ in range(4)]
            result=validate({'field':'Q','n':n,'F':rows(),'G':rows()})
            require(f'independent chain rule n={n} trial={trial}',result['status']=='NOT-A-COUNTEREXAMPLE')
    bad=[{'field':'F_5','n':4,'F':[],'G':[]},
         {'field':'Q','n':3,'F':[],'G':[]},
         {'field':'Q','n':4,'F':[[1,0,0,1.0]],'G':[]},
         {'field':'Q','n':4,'F':[[1,0,0,'1']],'G':[[-4,1,0,'1']]},
         {'field':'Q','n':4,'F':[[True,0,0,'1']],'G':[]}]
    for i,data in enumerate(bad):
        try: validate(data)
        except ValueError: names.append(f'unsafe or unsupported input rejected {i}')
        else: raise AssertionError(('accepted unsafe input',data))
    # Genuine automorphism control: all four inverse identities by sparse composition.
    x={(1,0):R(1)}; y={(0,1):R(1)}
    P=add(x,power(y,3)); Q=add(y,power(P,2))
    def sub2(f,a,b):
        out={}
        for (i,j),c in f.items(): out=add(out,scale(mul(power(a,i),power(b,j)),c))
        return out
    inv_y=add(y,scale(power(x,2),R(-1))); inv_x=add(x,scale(power(inv_y,3),R(-1)))
    require('automorphism J=1',jac(P,Q)==one)
    for name,lhs,rhs in [('g1(P,Q)',sub2(inv_x,P,Q),x),('g2(P,Q)',sub2(inv_y,P,Q),y),
                         ('P(g1,g2)',sub2(P,inv_x,inv_y),x),('Q(g1,g2)',sub2(Q,inv_x,inv_y),y)]:
        require(name,lhs==rhs)
    return {'status':'PASS','checks':len(names),'scope':'finite exact verifier calibrations only',
            'python':platform.python_version(),'sympy':s.__version__,
            'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'names':names}

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('candidate',nargs='?',type=Path)
    args=ap.parse_args()
    if args.candidate:
        result=validate(json.loads(args.candidate.read_text()))
        result['candidate_sha256']=hashlib.sha256(args.candidate.read_bytes()).hexdigest()
    else: result=selftest()
    print(json.dumps(result,indent=2))
if __name__=='__main__': main()
