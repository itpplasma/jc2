#!/usr/bin/env python3
"""Exact finite falsifiers for the all-d witness-space theorem.

The proof in result.md, not these samples, establishes unbounded quantifiers.
Local worker processes are NOT AI agents or independent mathematical reviewers.
"""
from __future__ import annotations
import argparse, concurrent.futures, fractions, json, math, os, time
from collections import defaultdict
from pathlib import Path
import sympy as s

k, h, v = s.symbols('k h v')
NAMES = ('E0','E1','E2','E3','O0','O1','O2','O3')
EDGES = tuple((i,j) for i in range(8) for j in range(i+1,8))

def data(d: int, modulus: int|None=None):
    if d < 1:
        raise ValueError('d must be positive')
    n, c = 5*d, 2**(2*d)
    if modulus:
        p=modulus; c %= p
        if not c or p in (2,5): raise ValueError('inadmissible characteristic')
        ci=pow(c,-1,p)
        E=s.Poly.from_dict({(j,):(-1)**j*math.comb(j+2,2)*pow(ci,j+3,p)%p for j in range(n)},k,modulus=p)
        R=s.Poly.from_dict({(0,):(-1)**(n-1)*pow(ci,n,p)*math.comb(n+2,2)%p,
                           (1,):(-1)**(n-1)*pow(ci,n+1,p)*n*(n+2)%p,
                           (2,):(-1)**(n-1)*pow(ci,n+2,p)*math.comb(n+1,2)%p},k,modulus=p)
        poly=lambda z:s.Poly(z,k,modulus=p)
    else:
        E=s.Poly.from_dict({(j,):s.Rational((-1)**j*math.comb(j+2,2),c**(j+3)) for j in range(n)},k,domain=s.QQ)
        R=s.Poly.from_dict({(0,):s.Rational((-1)**(n-1)*math.comb(n+2,2),c**n),
                           (1,):s.Rational((-1)**(n-1)*n*(n+2),c**(n+1)),
                           (2,):s.Rational((-1)**(n-1)*math.comb(n+1,2),c**(n+2))},k,domain=s.QQ)
        poly=lambda z:s.Poly(z,k,domain=s.QQ)
    X=poly(k+c); T=E*X; f=X*poly(k**(2*d)); g=poly(k**(3*d)); one=poly(1)
    basis=[(0,1,one),(0,d+1,T),(0,-2*d,f),(0,-2*d,R*f),
           (1,0,one),(1,d,T),(1,-3*d,g),(1,-3*d,R*g)]
    return n,c,X,E,R,basis

def bracket(d, a, b, X):
    """Return {(parity, h exponent): exact polynomial in k}."""
    ep,alpha,f=a; fp,beta,g=b
    if ep>fp:
        return {z:-q for z,q in bracket(d,b,a,X).items()}
    A=alpha*f*g.diff()-beta*f.diff()*g
    low=alpha+beta-d-1; high=alpha+beta+5*d
    if ep==fp==0:
        out={(1,low):-2*A}
    elif ep==0:
        out={(0,low):-2*X**3*A-3*alpha*X**2*f*g,
             (0,high):(6*d+1)*f.diff()*g-2*A}
    else:
        out={(1,low):-2*X**3*A-3*(alpha-beta)*X**2*f*g,
             (1,high):-2*A-(6*d+1)*(f*g.diff()-f.diff()*g)}
    return {z:q for z,q in out.items() if not q.is_zero}

def columns(d, modulus=None):
    n,c,X,E,R,B=data(d,modulus)
    cols=[]
    for i,j in EDGES:
        col={}
        for (parity,power),q in bracket(d,B[i],B[j],X).items():
            for (degree,),coeff in q.as_dict().items():
                if coeff: col[parity,power,degree]=coeff
        cols.append(col)
    return cols,(n,c,X,E,R,B)

def rank_sparse(cols, modulus=None):
    pivots={}
    for col in cols:
        if modulus:
            a={r:int(c)%modulus for r,c in col.items() if int(c)%modulus}
        else:
            a={r:fractions.Fraction(int(c.p),int(c.q)) for r,c in col.items() if c}
        while a:
            pivot=min(a)
            if pivot not in pivots:
                z=a[pivot]
                zi=pow(z,-1,modulus) if modulus else 1/z
                pivots[pivot]={r:(c*zi)%modulus if modulus else c*zi for r,c in a.items()}
                break
            z=a[pivot]
            for r,c in pivots[pivot].items():
                val=a.get(r,0)-z*c
                if modulus: val%=modulus
                if val: a[r]=val
                else: a.pop(r,None)
    return len(pivots)

def combination(cols, weights):
    out=defaultdict(lambda:s.S.Zero)
    for ij,c in weights.items():
        for key,val in cols[EDGES.index(ij)].items(): out[key]+=c*val
    return {z:s.cancel(q) for z,q in out.items() if q}

def witness(d):
    return {(0,5):s.Rational(-(6*d+1),5),(1,4):s.Rational(-2,5),
            (3,6):s.Rational(-2,5),(2,7):s.Rational(-3,5)}

def group_symbolic():
    a,b,d,c=s.symbols('a b d c',integer=True); f=s.Function('f')(k); g=s.Function('g')(k)
    F=(k+c)**3+h**(6*d+1)
    # Differentiate in the quadratic function field, reducing v^2=F.
    def dh(z): return s.diff(z,h)+s.diff(z,v)*s.diff(F,h)/(2*v)
    def dk(z): return s.diff(z,k)+s.diff(z,v)*s.diff(F,k)/(2*v)
    assertions=0
    for ep,fp in [(0,0),(0,1),(1,1)]:
        P=h**a*f*v**ep; Q=h**b*g*v**fp
        actual=s.expand(-2*v*h**(-d)*(dh(P)*dk(Q)-dk(P)*dh(Q)))
        A=a*f*s.diff(g,k)-b*s.diff(f,k)*g
        low=h**(a+b-d-1); high=h**(a+b+5*d)
        if ep==fp==0: predicted=-2*v*low*A
        elif ep==0:
            predicted=low*(-2*(k+c)**3*A-3*a*(k+c)**2*f*g)+high*((6*d+1)*s.diff(f,k)*g-2*A)
        else:
            predicted=v*low*(-2*(k+c)**3*A-3*(a-b)*(k+c)**2*f*g)+v*high*(-2*A-(6*d+1)*(f*s.diff(g,k)-s.diff(f,k)*g))
        # Powers of h have formal integer exponents. Expand/powsimp before v reduction.
        diff=s.powsimp(s.expand((actual-predicted)/low),force=True)
        numerator=s.together(diff).as_numer_denom()[0]
        remainder=s.rem(s.Poly(numerator,v),s.Poly(v*v-F,v)).as_expr()
        assert s.simplify(s.powsimp(s.expand(remainder),force=True))==0
        assertions+=1
    x,y,dd=s.symbols('x y dd',integer=True,positive=True)
    HH=y*y-x*x*x; KK=x*HH**(2*dd)-c
    assert s.simplify(s.diff(HH,x)*s.diff(KK,y)-s.diff(HH,y)*s.diff(KK,x)+2*y*HH**(2*dd))==0
    return {'name':'symbolic_field_brackets','assertions':assertions+1,'pid':os.getpid()}

def group_rank_small():
    results=[]
    for d in [1,2,3]:
        cols,_=columns(d); r=rank_sparse(cols)
        assert r==28
        assert combination(cols,witness(d))=={(0,0,0):1}
        results.append({'d':d,'rank_over_Q':r,'rows':len(set().union(*(set(c) for c in cols)))})
    return {'name':'exact_rank_small','assertions':6,'results':results,'pid':os.getpid()}

def group_rank_larger():
    results=[]
    for d in [4,5,6]:
        cols,_=columns(d); r=rank_sparse(cols); assert r==28
        assert combination(cols,witness(d))=={(0,0,0):1}
        results.append({'d':d,'rank_over_Q':r})
    return {'name':'exact_rank_larger','assertions':6,'results':results,'pid':os.getpid()}

def group_modular():
    results=[]
    for d in [7,11,19,31,64]:
        for p in [1000003,1000033]:
            cols,_=columns(d,p); r=rank_sparse(cols,p); assert r==28
            results.append({'d':d,'prime':p,'rank':r})
    return {'name':'large_parameter_mutation_checks','assertions':len(results),'results':results,'pid':os.getpid()}

def group_core():
    assertions=0
    for d in range(1,9):
        cols,(n,c,X,E,R,B)=columns(d)
        assert (E*X**3-R*s.Poly(k**n,k,domain=s.QQ)).as_expr()==1; assertions+=1
        D=combination(cols,{(0,5):-(6*d+1),(1,4):-2})
        U=combination(cols,{(3,6):2,(2,7):3})
        assert all(key[:2]==(0,0) for key in D); assertions+=1
        assert all(key[:2]==(0,0) for key in U); assertions+=1
        delta=defaultdict(lambda:s.S.Zero,D)
        for key,val in U.items(): delta[key]-=val
        assert {z:q for z,q in delta.items() if q}=={(0,0,0):5}; assertions+=1
        assert max(z[2] for z in D)==5*d+2; assertions+=1
        S=cols[EDGES.index((2,6))]
        assert max(z[2] for z in S)==5*d; assertions+=1
        # Wrong sign is a real mutation, not another valid primitive identity.
        assert combination(cols,{(0,5):-(6*d+1),(1,4):-2,(3,6):2,(2,7):3})!={(0,0,0):5}; assertions+=1
    cols,(_,_,X,E,R,_)=columns(1)
    exceptions=[
        ([(0,6),(2,4),(0,7),(3,4)],[(0,-4,7),(0,3,4),(0,-4,5),(0,3,2)],s.Integer(60435)*R.LC()**2),
        ([(1,6),(2,5),(1,7),(3,5)],[(0,-3,12),(0,4,9),(0,-3,10),(0,4,7)],s.Integer(6299200)*(E*X).LC()**4*R.LC()**2),
    ]
    for edges,rows,expected in exceptions:
        matrix=s.Matrix([[cols[EDGES.index(ij)].get(row,0) for ij in edges] for row in rows])
        assert matrix.det()==expected and expected!=0; assertions+=1
    return {'name':'six_column_core_and_sign_mutation','assertions':assertions,'pid':os.getpid()}

class Jet:
    """Independent exact first-order source dual numbers."""
    def __init__(self,value,dx=0,dy=0):
        self.z,self.x,self.y=map(fractions.Fraction,(value,dx,dy))
    def __add__(self,b):
        if not isinstance(b,Jet): b=Jet(b)
        return Jet(self.z+b.z,self.x+b.x,self.y+b.y)
    __radd__=__add__
    def __neg__(self): return Jet(-self.z,-self.x,-self.y)
    def __sub__(self,b): return self+-b if isinstance(b,Jet) else self+(-b)
    def __rsub__(self,b): return -self+b
    def __mul__(self,b):
        if not isinstance(b,Jet): b=Jet(b)
        return Jet(self.z*b.z,self.x*b.z+self.z*b.x,self.y*b.z+self.z*b.y)
    __rmul__=__mul__
    def __pow__(self,n):
        if n==0:return Jet(1)
        return Jet(self.z**n,n*self.z**(n-1)*self.x,n*self.z**(n-1)*self.y)

def evalpoly(poly,xx):
    z=Jet(0)
    for coeff in poly.all_coeffs(): z=z*xx+fractions.Fraction(int(coeff.p),int(coeff.q))
    return z

def group_source_oracle():
    assertions=0
    for d in [1,2,4]:
        cols,(_,c,_,E,R,_)=columns(d)
        for xx,yy in [(0,1),(1,0),(1,2),(-1,1)]:
            x=Jet(xx,1,0); y=Jet(yy,0,1); H=y**2-x**3
            K=x*H**(2*d)-c; C=K+c; V=y*H**(3*d)
            T=evalpoly(E,K)*C; RR=evalpoly(R,K)
            P=x*K**(2*d); Q=y*K**(3*d)
            vals=[H,T*H**(d+1),P,RR*P,V,T*H**d*V,Q,RR*Q]
            total=fractions.Fraction(0)
            for ij,col in zip(EDGES,cols):
                i,j=ij; exact=vals[i].x*vals[j].y-vals[i].y*vals[j].x
                pred=fractions.Fraction(0)
                for (par,powh,powk),coef in col.items():
                    pred+=fractions.Fraction(int(coef.p),int(coef.q))*V.z**par*H.z**powh*K.z**powk
                assert exact==pred; assertions+=1
                if ij in witness(d):
                    coef=witness(d)[ij]; total+=fractions.Fraction(int(coef.p),int(coef.q))*exact
            assert total==1; assertions+=1
    return {'name':'independent_source_dual_number_oracle','assertions':assertions,'pid':os.getpid()}

def group_nonlinear():
    assertions=0
    for d in [1,2,3,7,31]:
        mat=s.zeros(8)
        for (i,j),a in witness(d).items():mat[i,j]=a;mat[j,i]=-a
        assert mat.rank()==8; assertions+=1
        assert mat.det()==s.Rational(144*(6*d+1)**2,5**8); assertions+=1
        # One explicit Pluecker equation is already violated by the unique lift.
        p=lambda i,j:mat[i,j]
        pf=p(0,1)*p(4,5)-p(0,4)*p(1,5)+p(0,5)*p(1,4)
        assert pf==s.Rational(2*(6*d+1),25); assertions+=1
    x,y=s.symbols('x y'); H=y*y-x*x*x
    J=lambda f,g:s.expand(s.diff(f,x)*s.diff(g,y)-s.diff(f,y)*s.diff(g,x))
    assert J(H,H**2)==0 and H**2!=H; assertions+=1
    # This decomposable kernel in the larger ring invalidates any automatic
    # extension of injectivity from W to the entire intersection I.
    assert J(x,y)==1; assertions+=1
    P=x*x;Q=y;A=P+Q**3;B=Q
    assert J(A,B)==2*x; assertions+=1
    return {'name':'nonlinear_rank_pluecker_and_scope_controls','assertions':assertions,'pid':os.getpid()}

GROUPS=[group_symbolic,group_rank_small,group_rank_larger,group_modular,group_core,group_source_oracle,group_nonlinear]

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--group',type=int);parser.add_argument('--output',default='checks.json');args=parser.parse_args()
    start=time.monotonic()
    if args.group is not None:
        print(json.dumps(GROUPS[args.group](),indent=2));return
    with concurrent.futures.ProcessPoolExecutor(max_workers=7) as pool:
        results=list(pool.map(run_group,range(len(GROUPS))))
    report={'status':'PASS','groups':results,'assertions':sum(x['assertions'] for x in results),
            'parallel_local_processes_observed':len({x['pid'] for x in results}),
            'ai_agents_launched':0,'independent_mathematical_reviews':0,'full_repository_ci':False,
            'elapsed_seconds':round(time.monotonic()-start,3),'sympy_version':s.__version__,
            'scope':'Finite exact falsifiers; all-d theorem is proved in result.md. No full-I or JC2 closure.'}
    Path(args.output).write_text(json.dumps(report,indent=2)+'\n'); print(json.dumps(report,indent=2))

def run_group(i):return GROUPS[i]()
if __name__=='__main__':main()
