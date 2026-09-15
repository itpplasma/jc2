#!/usr/bin/env python3
"""Predictions: full right kernel is span(1,F,...,F^q), and gauge kills it.
Every matrix is rebuilt from monomial derivatives, including all rows.
Modular regressions are NOT characteristic-zero or uniform proofs.
No Groebner basis; SymPy is used for independent characteristic-zero controls.
"""
from collections import defaultdict
from time import perf_counter
from math import comb
import sympy as sp
P=1009
checks=0

def require(ok,msg):
    global checks
    checks+=1
    if not ok: raise AssertionError(msg)
def addto(out,mon,c):
    c=(out.get(mon,0)+c)%P
    if c:out[mon]=c
    else:out.pop(mon,None)
def mul(f,g):
    out={}
    for (i,h),c in f.items():
        for (j,k),d in g.items():addto(out,(i+j,h+k),c*d)
    return out
def diff(f,j):
    return {(i-(j==0),h-(j==1)):c*(i if j==0 else h)%P
            for (i,h),c in f.items() if c*(i if j==0 else h)%P}
def jac(f,g):
    out=mul(diff(f,0),diff(g,1))
    for mon,c in mul(diff(f,1),diff(g,0)).items():addto(out,mon,-c)
    return out
def series(A,nu,N):
    # Binomial convolution, independent of the profile differential recurrence.
    out=[0]*(N+1); power=[1]+[0]*N; bc=1
    for j in range(N+1):
        out=[(x+bc*y)%P for x,y in zip(out,power)]
        power=[sum(power[k-h]*A[h] for h in range(1,min(k,len(A)-1)+1))%P for k in range(N+1)]
        bc=bc*(nu-j)*pow(j+1,-1,P)%P
    return out
def rank(columns):
    # Sparse column echelon reduction; chooses actual monomial pivot rows.
    piv={}
    for col in columns:
        z={m:c%P for m,c in col.items() if c%P}
        while z:
            key=max(z)
            if key not in piv:
                c=pow(z[key],-1,P);piv[key]={m:a*c%P for m,a in z.items()};break
            c=z[key]
            for mon,a in piv[key].items():addto(z,mon,-c*a)
    return len(piv)
def bounded(b,p,q,d,zero_ties=True):
    R=b*q+p
    return [(i,h) for i in range(d)
            for h in range(max(0,(R*i-p*d+q-1)//q),b*d)
            if not zero_ties or p*d-R*i+q*h>0]
def run_fixture(b,p,q,m,n,A):
    R=b*q+p;N=(b*(b-1)-1)//p;L=N-len(A)+1
    B=series(A,n*pow(m,-1,P)%P,N)
    require(all(B[j]==0 for j in range(L+1,N)),'all profile gap rows')
    require(A[-1]*B[L]*B[N]%P!=0,'profile endpoints and source')
    F0={(m-j*q,b*m-j*R):a for j,a in enumerate(A) if a}
    G0={(n-j*q,b*n-j*R):a for j,a in enumerate(B[:L+1]) if a}
    require(set(jac(F0,G0))=={(b-2,0)},'full face source')
    require(P>b*(m+n),'no high-degree Frobenius calibration')
    gm=bounded(b,p,q,n); fm=bounded(b,p,q,m); qg=(n-1)//m
    gauge={(j*m,b*j*m) for j in range(qg+1)}
    for perturbed in (False,True):
        F=F0.copy()
        if perturbed:
            # A few separated, permitted, nonconstant lower coefficients.
            for j in {1,len(fm)//3,len(fm)//2,len(fm)-1}:
                if fm[j]!=(0,0):addto(F,fm[j],7*j+3)
        columns=[jac(F,{mon:1}) for mon in gm]
        rr=rank(columns)
        require(len(gm)-rr==qg+1,'exact raw right-kernel dimension')
        kept=[col for mon,col in zip(gm,columns) if mon not in gauge]
        require(rank(kept)==len(kept),'full sliced right-column rank')
        H={(0,0):1}
        for j in range(qg+1):
            require(set(H)<=set(gm),'every F-power support bound')
            require(jac(F,H)=={},'direct derivative of every kernel generator')
            require(H.get((j*m,b*j*m))==1,'unit gauge pivot')
            H=mul(H,F)
        print('PASS rank fixture',b,p,q,m,n,'perturbed',perturbed,
              'raw',len(gm),'kernel',qg+1,'sliced',len(kept),flush=True)
def controls():
    r,v,u=sp.symbols('r v u')
    J=lambda f,g:sp.expand(sp.diff(f,r)*sp.diff(g,v)-sp.diff(f,v)*sp.diff(g,r))
    for root in (sp.Rational(1,5),sp.Rational(2,5)):
        A=1+u+root*u**2
        beta=sp.Poly(sp.expand(sum(sp.binomial(sp.Rational(7,5),k)*(A-1)**k for k in range(6))),u)
        require(beta.nth(4)==0 and beta.nth(5)!=0,'both exact b3 roots retained')
        F=sum(c*r**(5-2*h)*v**(15-7*h) for h,c in enumerate([1,1,root]))
        G=sum(beta.nth(h)*r**(7-2*h)*v**(21-7*h) for h in range(4))
        require(sp.Poly(J(F,G),r,v).monoms()==[(1,0)],'exact rational full face')
        for j in range(4):require(J(F,F**j)==0,'char-zero centralizer inclusion')
    H=r+v;require(J(H**2,H)==0,'repeated-face countercontrol')
    require(sp.Poly(H,r,v).total_degree()<sp.Poly(H**2,r,v).total_degree(),
            'extra commuting H cannot be a polynomial in H squared')
    C=r**2*v*(v+1)**3;D=r*v*(v+1)
    require(J(C,D)==sp.expand(C),'Abhyankar exact source')
    F=r+v**3;require(J(F,v+F**2)==1,'automorphism exact source')
    require(J(F**2,F**3)==0,'Jacobian-zero composition')
    # The theorem does not infer inconsistency from an injective matrix.
    mat=sp.Matrix([[1],[r]])
    require(mat.rank()==1 and mat*sp.Matrix([2])==sp.Matrix([2,2*r]),
            'injective map with a consistent right-hand side')
def main():
    start=perf_counter()
    for row in [(4,1,2,7,18,[1,1,313,115]),(8,5,1,5,13,[1,1,224,856])]:run_fixture(*row)
    controls();elapsed=perf_counter()-start
    require(elapsed<60,'60 second cap')
    print(f'PASS {checks} exact checks in {elapsed:.3f} seconds; no Groebner basis')
if __name__=='__main__':main()
