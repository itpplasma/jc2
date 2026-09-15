#!/usr/bin/env python3
"""R7 exact inverse-system certificates from the original residual equation.
Frozen predictions: d3 schemes as in the note; the quadratic dual transfer
is exact; d4 minimal inverse weights {12:1,13:1,14:2}, d5 {20:8,21:6},
d6 {28:31,29:28,30:1}. The d4..6 numerical pattern is NOT an induction.
Every finite-field rank is paired with a characteristic-zero upper bound
before it is used to specify an exact inverse polynomial by Cramer's rule.
No repository imports, Groebner bases, numerical tolerances, or network.
Requires SymPy and NumPy; default run has a 58-second hard cap.
"""
import argparse
import json
from pathlib import Path
import signal
from time import perf_counter
import sympy as S
import numpy as np

COUNT = 0


def require(name, condition):
    global COUNT
    if not condition:
        raise AssertionError('FAIL: '+name)
    COUNT += 1
    print('PASS: '+name, flush=True)


def original_d3(lam):
    y,u,c=S.symbols('y u c'); ac=S.symbols('a1:5'); b=S.Symbol('b')
    q=y**3+u*y**2+c
    a=lam*y**6+sum(ac[r-1]*y**(6-r) for r in range(1,5))+b*y-c**2/4
    def error(a,b,m1,m0):
        return S.Poly(S.expand(6*(a-q*q/4+c*q/4-b*y/6)**2
          -4*y*a*S.diff(a,y)-6*(c*q/4-b*y/6)**2
          +b*y*q*q-3*m1*y*y*q+6*m0*y**3),y)
    ee=error(a,b,-c*ac[-1]/3,b*ac[-1]/3); sol={}
    for r,v in enumerate((*ac,b),1):
        f=S.expand(ee.nth(12-r).subs(sol)); piv=f.coeff(v)
        assert piv and not piv.free_symbols
        sol[v]=S.expand(-f.subs(v,0)/piv)
    ee=error(S.expand(a.subs(sol)),sol[b],-c*sol[ac[-1]]/3,
             sol[b]*sol[ac[-1]]/3)
    require(f'd3 lambda={lam}: every non-residual row zero',
            all(ee.nth(k)==0 for k in range(13) if k not in (4,5,6)))
    return u,c,[ee.nth(12-e) for e in (6,7,8)]


def contraction(f,F,variables):
    """F stores divided-power coefficients, not ordinary monomials."""
    out={}
    for a,k in S.Poly(f,*variables).terms():
        for b,v in F.items():
            if all(x<=y for x,y in zip(a,b)):
                e=tuple(y-x for x,y in zip(a,b))
                out[e]=S.cancel(out.get(e,0)+k*v)
                if not out[e]: del out[e]
    return out


def closure_rank(generators,variables):
    polys=[]
    for F in generators:
        maxs=[max(a[i] for a in F) for i in range(len(variables))]
        for a in range(maxs[0]+1):
            for b in range(maxs[1]+1):
                v=contraction(variables[0]**a*variables[1]**b,F,variables)
                if v:polys.append(v)
    mm=sorted(set().union(*(set(f) for f in polys)))
    return S.Matrix([[f.get(a,0) for a in mm] for f in polys]).rank()


def check_d3():
    z=S.Symbol('z')
    u,c,rows=original_d3(-S.Rational(1,4)); shift=S.Rational(59,1375)
    r6,r7,r8=[S.expand(f.subs(c,z-shift*u**3)) for f in rows]
    require('d3 negative: exact first triangular identity',
            S.expand(r6+S.Rational(33,125)*u**3*z)==0)
    require('d3 negative: exact second triangular identity',
            S.expand(r7-S.Rational(62,55)*u*r6
                     +S.Rational(246,859375)*u**7)==0)
    require('d3 negative: exact third triangular identity',
            S.expand(r8-S.Rational(9,50)*u**2*z**2
                     +S.Rational(663,34375)*u**5*z
                     +S.Rational(3228,47265625)*u**8)==0)
    J=[u**7,u**3*z,u**2*z**2]
    finite=[{(6,0):1},{(2,1):1}]
    require('d3 negative: finite inverse summands annihilated',
        all(not contraction(f,F,(u,z)) for f in J for F in finite))
    for n in range(2,9):
        F={(1,n):1}
        require(f'd3 negative: infinite-family control n={n}',
            all(not contraction(f,F,(u,z)) for f in J))
    require('d3 negative: c-axis detected by unbounded z powers',
            all(not contraction(f,{(0,9):1},(u,z)) for f in J))
    u,c,rows=original_d3(S.Rational(1,12))
    delta=S.Rational(3206051,26097856)
    alpha=-S.Rational(3309635,13048928)
    beta=S.Rational(10277733430975,681098087796736)
    r6,r7,r8=[S.expand(f.subs(c,z-delta*u**3)) for f in rows]
    phi=z**2+alpha*u**3*z+beta*u**6
    require('d3 positive: exact monic quadratic',
            S.expand(r6-S.Rational(16,25)*phi)==0)
    require('d3 positive: exact second triangular identity',
            S.expand(r7-S.Rational(33,17)*u*r6
                     -S.Rational(13446,2923235)*u**4*z)==0)
    require('d3 positive: exact third triangular identity',
            S.expand(r8-S.Rational(211368,354025)*u**2*phi
              -S.Rational(2013741,397559960)*u**5*z
              +S.Rational(2297793412143,58102590489696256)*u**8)==0)
    J=[phi,u**4*z,u**8]
    F7={(7,0):1,(1,2):-beta}; F6={(3,1):1,(0,2):-alpha}
    require('d3 positive: explicit pair annihilated by full ideal',
            all(not contraction(f,F,(u,z)) for f in J for F in (F6,F7)))
    require('d3 positive: exact derivative-span dimension twelve',
            closure_rank((F6,F7),(u,z))==12)
    require('d3 positive: neither generator redundant',
            closure_rank((F7,),(u,z))<12 and closure_rank((F6,),(u,z))<12)


def check_abstract_transfer():
    X,Z=S.symbols('X Z')
    ell=lambda f:S.diff(f,X,2)
    h=lambda f:2*S.diff(f,X,4)
    coeff=[X**11/S.factorial(11),X**9/S.factorial(9)]
    for k in range(8):coeff.append(S.expand(-ell(coeff[-1])-h(coeff[-2])))
    F=sum(f*Z**k/S.factorial(k) for k,f in enumerate(coeff))
    require('quadratic transfer: positive weights terminate the lift',
            coeff[-1]==0 and coeff[-2]==0)
    require('quadratic transfer: ordinary-differential oracle',
            S.expand(S.diff(F,Z,2)+S.diff(F,X,2,Z)+2*S.diff(F,X,4))==0)
    e=S.Symbol('ell')
    require('relative Frobenius Gram determinant is -1',
            S.Matrix([[0,1],[1,-e]]).det()==-1)


s=S
from sympy.polys.rings import ring
from sympy.polys.matrices import DomainMatrix
from functools import lru_cache
from time import perf_counter

def build(d, root=None):
    if root is None:
        K=s.QQ.algebraic_field(s.sqrt(3*d))
        lam=K.from_sympy((3+2*s.sqrt(3*d))/(12-16*d))
    else:
        K=s.QQ;lam=K.convert(root)
    rr=ring(','.join([f'q{i}' for i in range(1,d-1)]+['c']),K)
    R=rr[0];vs=rr[1:];c=vs[-1];L=4*d+1
    z=lambda:[R.zero for _ in range(L)]
    def scale(a,v):return [x*v for x in a]
    def add(*args):return [sum((a[i] for a in args),R.zero) for i in range(L)]
    def mul(a,b):
        out=z()
        for i,x in enumerate(a):
            if x:
                for j,y in enumerate(b[:L-i]):
                    if y:out[i+j]+=x*y
        return out
    def shift(a,k):return [R.zero]*k+a[:L-k]
    def error(q,a,b=R.zero,m1=R.zero,m0=R.zero):
        q2=mul(q,q);h=scale(q,c/4);h[1]-=b/6
        inner=add(a,scale(q2,-s.Rational(1,4)),h)
        der=[(i+1)*a[i+1] for i in range(L-1)]+[R.zero]
        out=add(scale(mul(inner,inner),6),scale(shift(mul(a,der),1),-4),
                scale(mul(h,h),-6),scale(shift(q2,1),b),scale(shift(q,2),-3*m1))
        out[3]+=6*m0
        return out
    q=z();q[d]=R.one;q[0]=c
    for i,qi in enumerate(vs[:-1],1):q[d-i]=qi
    a=z();a[2*d]=R.ground_new(lam);a[0]=-c*c/4
    for k in range(2*d-1,1,-1):
        e0=error(q,a)[2*d+k];aa=list(a);aa[k]+=1
        pivot=error(q,aa)[2*d+k]-e0
        assert pivot.is_ground and pivot
        a[k]=-e0.quo_ground(pivot.get((0,)*len(vs)))
    e0=error(q,a)[2*d+1];aa=list(a);aa[1]+=1
    pivot=error(q,aa,R.one)[2*d+1]-e0
    b=-e0.quo_ground(pivot.get((0,)*len(vs)));a[1]=b
    m1=-c*a[2]/3;m0=b*a[2]/3
    ee=error(q,a,b,m1,m0)
    assert all(v==0 for k,v in enumerate(ee) if not (4<=k<=2*d))
    return R,vs,{e:ee[4*d-e] for e in range(2*d,4*d-3)},b

@lru_cache(None)
def mons(ws,t):
    if t<0:return ()
    if not ws:return ((),) if t==0 else ()
    return tuple((i,)+a for i in range(t//ws[0]+1) for a in mons(ws[1:],t-i*ws[0]))

def macaulay(ws,polys,t):
    mm=mons(tuple(ws),t);pos={a:i for i,a in enumerate(mm)};rows=[]
    for e,f in sorted(polys.items()):
        for a in mons(tuple(ws),t-e):
            row={}
            for b,k in f.items():row[pos[tuple(x+y for x,y in zip(a,b))]]=k
            rows.append(row)
    K=next(iter(polys.values())).ring.domain
    return mm,DomainMatrix({i:r for i,r in enumerate(rows)},(len(rows),len(mm)),K)

def contract(f,dual):
    """Primal polynomial f acting on divided-power polynomial dictionary."""
    out={}
    for a,k in f.items():
        for b,v in dual.items():
            if all(x<=y for x,y in zip(a,b)):
                e=tuple(y-x for x,y in zip(a,b))
                out[e]=out.get(e,0)+k*v
                if not out[e]:del out[e]
    return out

def dual_basis(ws,polys,t):
    mm,M=macaulay(ws,polys,t)
    if M.shape[0]==0:
        return [{m:M.domain.one} for m in mm]
    N=M.nullspace().to_dod()
    return [{mm[j]:v for j,v in row.items()} for i,row in sorted(N.items())]


P = 30071
TOP = {4:14,5:21,6:30}
EXPECTED = {4:{12:1,13:1,14:2},5:{20:8,21:6},6:{28:31,29:28,30:1}}


def finite_coeff(v, root):
    out=0
    for a in v.to_list():
        # A noninvertible denominator raises rather than being discarded.
        out=(out*root+int(a.numerator)*pow(int(a.denominator),-1,P))%P
    return out


def rref_mod(arr):
    """Deterministic first-pivot elimination; records original row indices."""
    A=np.array(arr,dtype=np.int64,copy=True)
    m,n=A.shape; piv=[]; ids=list(range(m)); chosen=[]; r=0
    for j in range(n):
        nz=np.flatnonzero(A[r:,j])
        if not len(nz):continue
        i=r+int(nz[0]);A[[r,i]]=A[[i,r]];ids[r],ids[i]=ids[i],ids[r]
        chosen.append(ids[r]);A[r]=(A[r]*pow(int(A[r,j]),-1,P))%P
        f=A[:,j].copy();f[r]=0
        A=(A-f[:,None]*A[r][None,:])%P
        piv.append(j);r+=1
        if r==m:break
    return A,piv,chosen


def modular_matrix(M,root):
    A=np.zeros(M.shape,dtype=np.int64)
    for i,row in M.to_dod().items():
        for j,v in row.items():A[i,j]=finite_coeff(v,root)
    return A


def koszul_rows(ws,rs,t,root):
    """Independent upper-rank witnesses, from R_f e_e - R_e e_f."""
    eq=[(e,a) for e in sorted(rs) for a in mons(ws,t-e)]
    pos={a:i for i,a in enumerate(eq)}; out=[]
    for e in sorted(rs):
        for f in sorted(rs):
            if f<=e:continue
            for a in mons(ws,t-e-f):
                row=np.zeros(len(eq),dtype=np.int64)
                for g,poly,sign in ((e,rs[f],1),(f,rs[e],-1)):
                    for b,v in poly.items():
                        j=pos[g,tuple(x+y for x,y in zip(a,b))]
                        row[j]=(row[j]+sign*finite_coeff(v,root))%P
                out.append(row)
    return np.array(out,dtype=np.int64).reshape((len(out),len(eq)))


def check_finite(d,emit):
    """Exact Cramer specifications, NOT mere finite-field inverse systems."""
    root=int(S.sqrt_mod(3*d,P,all_roots=True)[0])
    R,vs,rs,b=build(d);ws=tuple(range(1,d-1))+(d,)
    B={};H={};spec={};actual={}
    for t in range(TOP[d]+d,-1,-1):
        mm,M=macaulay(ws,rs,t);A=modular_matrix(M,root)
        RE,piv,eqs=rref_mod(A);r=len(piv);n=len(mm)
        KZ=koszul_rows(ws,rs,t,root) if t<=TOP[d] else np.zeros((0,A.shape[0]),dtype=np.int64)
        if t<=TOP[d]:
            kr=len(rref_mod(KZ)[1])
            require(f'd{d} wt{t}: exact rank sandwich via Koszul witnesses',
                kr==len(KZ) and r==A.shape[0]-kr
                and not np.any((KZ@A)%P))
        else:
            require(f'd{d} wt{t}: complete dual component vanishes',r==n)
        free=[j for j in range(n) if j not in piv]
        N=np.zeros((len(free),n),dtype=np.int64)
        for i,j in enumerate(free):
            N[i,j]=1
            for k,col in enumerate(piv):N[i,col]=-RE[k,j]%P
        # This also tests the exact formula's reduction with every equation.
        require(f'd{d} wt{t}: Cramer dual basis pairs to zero',not np.any((N@A.T)%P))
        B[t]=N;H[t]=len(free)
        der=[];pos={a:i for i,a in enumerate(mm)}
        for i,w in enumerate(ws):
            for v in B.get(t+w,[]):
                dv=np.zeros(n,dtype=np.int64)
                for a,c0 in zip(mons(ws,t+w),v):
                    if a[i]:
                        aa=list(a);aa[i]-=1;dv[pos[tuple(aa)]]=c0
                # Keep zero images: source dimensions matter in the proof.
                der.append(dv)
        D=np.array(der,dtype=np.int64).reshape((len(der),n))
        full=np.vstack((D,N));_,selected,_=rref_mod(full.T)
        chosen=[i-len(der) for i in selected if i>=len(der)]
        dr=sum(i<len(der) for i in selected)
        require(f'd{d} wt{t}: derivative image has certified exact rank',
                dr==min(H[t],sum(H.get(t+w,0) for w in ws))
                and len(selected)==H[t])
        if chosen:actual[t]=len(chosen)
        spec[t]={'equations':eqs,'pivot_monomials':piv,
            'free_monomials':free,'selected_duals':chosen,'hilbert':H[t],
            'koszul_witnesses':len(KZ),'derivative_rank':dr}
    require(f'd{d}: minimal inverse-generator weights',actual==EXPECTED[d])
    require(f'd{d}: derivative closure has full expected length',
            sum(H.values())=={4:66,5:338,6:1709}[d])
    # Selected minors are nonsingular in the quadratic FIELD, hence BOTH
    # characteristic-zero embeddings, even though one split prime suffices.
    record={'d':d,'prime':P,'root':root,'degrees':spec,
      'formula':'For j free: X^[a_j] - sum_k (M[E,P]^-1 M[E,j])_k X^[a_Pk]. '
                'Keep only the free-column indices selected_duals.',
      'status':'EXACT determinantal specification; finite d only'}
    if emit:
        (emit/f'd{d}-inverse-spec.json').write_text(json.dumps(record,indent=2)+'\n')
    return R,vs,rs,spec


def cpart(poly,k):
    R=poly.ring
    return R.from_dict({a[:-1]+(0,):v for a,v in poly.items() if a[-1]==k})


def dadd(*items):
    out={}
    for f in items:
        for a,v in f.items():
            out[a]=out.get(a,0)+v
            if not out[a]:del out[a]
    return out


def check_exact_d4(R,vs,rs,spec,emit):
    """Expand the actual selected K-duals and replay the seed equations."""
    ws=(1,2,4);K=R.domain;c=vs[-1];ng=len(vs)
    eta=rs[8].get((0,0,2));phi=rs[8].quo_ground(eta)
    ell=cpart(phi,1);h=cpart(phi,0);remainders=[]
    for e,f in rs.items():
        if e==8:continue
        g=f
        while g and max(a[-1] for a in g)>=2:
            k=max(a[-1] for a in g);g-=cpart(g,k)*c**(k-2)*phi
        remainders.append((cpart(g,0),cpart(g,1)))
    expanded=[]
    for t in sorted(EXPECTED[4]):
        mm,M=macaulay(ws,rs,t);st=spec[t]
        E,PV=st['equations'],st['pivot_monomials']
        square=M.extract(E,PV)
        # Exact rational algebraic inverse, independently of modular RREF.
        inv=square.inv()
        for i in st['selected_duals']:
            j=st['free_monomials'][i]
            sol=inv.matmul(M.extract(E,[j])).to_dod()
            F={mm[j]:K.one}
            for k,pv in enumerate(PV):
                v=sol.get(k,{}).get(0,K.zero)
                if v:F[mm[pv]]=-v
            require(f'd4 wt{t} dual{i}: full exact residual annihilator',
                    all(not contract(f,F) for f in rs.values()))
            slices=[{a[:-1]+(0,):v for a,v in F.items() if a[-1]==k}
                    for k in range(t//4+3)]
            require(f'd4 wt{t} dual{i}: actual quadratic seed recurrence',
                all(not dadd(slices[k+2],contract(ell,slices[k+1]),
                             contract(h,slices[k])) for k in range(len(slices)-2)))
            U,V=slices[:2]
            require(f'd4 wt{t} dual{i}: both actual residual seed equations',
                all(not dadd(contract(sig,U),contract(rho,V))
                    and not dadd(contract(-h*rho,U),contract(sig-ell*rho,V))
                    for sig,rho in remainders))
            expanded.append({'weight':t,'dual_index':i,
                'terms':[{'exponent':list(a),'coefficient':str(K.to_sympy(v))}
                         for a,v in sorted(F.items())]})
    if emit:(emit/'d4-expanded-inverse.json').write_text(json.dumps(expanded,indent=2)+'\n')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--emit',type=Path,help='write exact determinant specifications')
    parser.add_argument('--degrees',type=int,nargs='+',choices=(4,5,6),default=[4,5,6])
    args=parser.parse_args()
    if args.emit:args.emit.mkdir(parents=True,exist_ok=True)
    signal.signal(signal.SIGALRM,lambda *_:(_ for _ in ()).throw(TimeoutError('58s cap')))
    signal.alarm(58);start=perf_counter()
    check_d3();check_abstract_transfer()
    for d in args.degrees:
        R,vs,rs,spec=check_finite(d,args.emit)
        if d==4:check_exact_d4(R,vs,rs,spec,args.emit)
    signal.alarm(0)
    print(f'{COUNT} PASS; {perf_counter()-start:.3f}s',flush=True)


if __name__=='__main__':main()
