#!/usr/bin/env python3
"""R8 MR certificates. Frozen predictions: actual d4 lengths 90,70,66;
control lengths 90,72,66 and central rank 3 rather than 4.
All residuals are built from the original GGV E.
No repository imports or Groebner bases. Positive finite-field minors
are used only as characteristic-zero lower bounds, with stated upper bounds.
"""
import signal
from time import perf_counter
from functools import lru_cache
import sympy as sp
from sympy.polys.rings import ring

START = perf_counter()
COUNT = 0


def check(name, ok):
    global COUNT
    if not ok:
        raise AssertionError(name)
    COUNT += 1
    print('PASS:', name, flush=True)


def deadline(signum, frame):
    raise TimeoutError('58-second checker cap')


signal.signal(signal.SIGALRM, deadline)
signal.alarm(58)


def original_rows(d):
    """Solve highest coefficients using finite differences of ORIGINAL E.
    This does not import, evaluate, or assume the miner's pivot formula.
    """
    K = sp.QQ.algebraic_field(sp.sqrt(3*d))
    data = ring(','.join([f'q{i}' for i in range(1,d-1)]+['c']), K)
    R, xs = data[0], data[1:]
    c = xs[-1]
    lam = K.from_sympy((3+2*sp.sqrt(3*d))/(12-16*d))
    N = 4*d+1
    def zero(): return [R.zero for _ in range(N)]
    def plus(*ps): return [sum((p[i] for p in ps),R.zero) for i in range(N)]
    def scale(p,s): return [s*a for a in p]
    def times(p,q):
        v=zero()
        for i,a in enumerate(p):
            if a:
                for j,b in enumerate(q[:N-i]):
                    if b:v[i+j]+=a*b
        return v
    def shift(p,s): return [R.zero]*s+p[:N-s]
    q=zero();q[d]=R.one;q[0]=c
    for i,x in enumerate(xs[:-1],1):q[d-i]=x
    q2=times(q,q)
    def error(A,b=R.zero):
        m1=-c*A[2]/3; m0=b*A[2]/3
        h=scale(q,c/4); h[1]-=b/6
        inner=plus(A,scale(q2,-sp.Rational(1,4)),h)
        derivative=A[1:]+[R.zero]
        derivative=[(i+1)*v for i,v in enumerate(derivative)]
        E=plus(scale(times(inner,inner),6),
          scale(shift(times(A,derivative),1),-4),scale(times(h,h),-6),
          scale(shift(q2,1),b),scale(shift(q,2),-3*m1))
        E[3]+=6*m0
        return E
    A=zero();A[2*d]=R.ground_new(lam);A[0]=-c*c/4
    for j in range(2*d-1,0,-1):
        e=error(A)[2*d+j]
        trial=A.copy();trial[j]+=1
        pivot=error(trial,R.one if j==1 else R.zero)[2*d+j]-e
        assert pivot.is_ground and pivot
        A[j]=-e.quo_ground(pivot.get((0,)*len(xs)))
    E=error(A,A[1]); weights=tuple(range(1,d-1))+(d,)
    check(f'd={d}: all high and origin rows, not just selected rows',
          all(not v for j,v in enumerate(E) if j not in range(4,2*d+1)))
    rows={e:E[4*d-e] for e in range(2*d,4*d-3)}
    check(f'd={d}: exact row weights',all(
      sum(w*a for w,a in zip(weights,m))==e
      for e,f in rows.items() for m in f))
    return K, xs, rows


@lru_cache(None)
def monomials(w,t):
    if t<0:return ()
    if not w:return ((),) if t==0 else ()
    return tuple((a,)+b for a in range(t//w[0]+1)
                 for b in monomials(w[1:],t-a*w[0]))


def series(w,es,N):
    h=[1]+[0]*N
    for a in w:
        for t in range(a,N+1):h[t]+=h[t-a]
    for e in es:
        for t in range(N,e-1,-1):h[t]-=h[t-e]
    return h


P=30071
W=14122 # a square root of 12 modulo P


def residue(a):
    z=0
    for u in a.to_list():
        z=(z*W+int(u.numerator)*pow(int(u.denominator),-1,P))%P
    return z


def matrix_at(rows,w,t):
    mm=monomials(w,t);pos={a:i for i,a in enumerate(mm)}
    M=[];labels=[]
    for e,f in sorted(rows.items()):
        for a in monomials(w,t-e):
            v=[0]*len(mm)
            for b,k in f.items():
                v[pos[tuple(x+y for x,y in zip(a,b))]]=residue(k)
            M.append(v); labels.append((e,a))
    return M,mm,labels


def minor(M):
    """Exact mod-p Gaussian elimination, original row and column witnesses."""
    A=[r.copy() for r in M];m=len(A);n=len(A[0]) if m else 0
    ids=list(range(m));r=0;cols=[];chosen=[]
    for j in range(n):
        pivot=next((i for i in range(r,m) if A[i][j]),None)
        if pivot is None:continue
        A[r],A[pivot]=A[pivot],A[r];ids[r],ids[pivot]=ids[pivot],ids[r]
        chosen.append(ids[r]);cols.append(j)
        inv=pow(A[r][j],-1,P)
        A[r]=[(x*inv)%P for x in A[r]]
        for i in range(r+1,m):
            a=A[i][j]
            if a:A[i]=[(x-a*y)%P for x,y in zip(A[i],A[r])]
        r+=1
        if r==m:break
    B=[[M[i][j] for j in cols] for i in chosen]
    det=determinant(B)
    return r,chosen,cols,det


def determinant(A):
    A=[row.copy() for row in A];n=len(A);det=1
    for j in range(n):
        k=next((i for i in range(j,n) if A[i][j]),None)
        if k is None:return 0
        if k!=j:A[k],A[j]=A[j],A[k];det=-det
        v=A[j][j];det=det*v%P;inv=pow(v,-1,P)
        for i in range(j+1,n):
            r=A[i][j]*inv%P
            if r:
                for l in range(j+1,n):A[i][l]=(A[i][l]-r*A[j][l])%P
    return det%P


def finite_d4():
    global W
    check('prime and chosen embedding',sp.isprime(P) and W*W%P==12)
    K,xs,rows=original_rows(4);w=(1,2,4)
    check('two characteristic-zero roots lie in one quadratic field',
          K.ext.minpoly.degree()==2)
    ci={e:f for e,f in rows.items() if e<=10}
    # Calibration of inherited CI4, not an all-d CI argument.
    for t in range(21,25):
        M,mm,_=matrix_at(ci,w,t);r,rs,cs,det=minor(M)
        check(f'inherited CI4 finite-window certificate weight {t}',
              r==len(mm) and det=={21:18675,22:15995,23:4570,24:15252}[t])
        print('CERT CI4',t,'shape',(len(M),len(mm)),'det',det)
    H=series(w,range(8,11),24)
    check('CI4 length and socle',sum(H)==90 and H[20]==1 and not any(H[21:]))
    check('CI4 low-half dimensions',all(H[i]<=H[i+11] for i in range(5)))
    first={e:f for e,f in rows.items() if e<=11}
    M,mm,_=matrix_at(first,w,15);r,rs,cs,det=minor(M)
    check('R11 central block: original 20 by 20 determinant',
          len(M)==len(mm)==20 and r==20 and det==25687)
    check('R11 independent integer determinant replay',
          int(sp.Matrix([[M[i][j] for j in cs] for i in rs]).det())%P==det)
    print('CERT R11',{'weight':15,'rows':rs,'columns':cs,'det_mod_p':det})
    H1=[max(0,H[t]-(H[t-11] if t>=11 else 0)) for t in range(len(H))]
    check('first-step length 70 and top weight 14',sum(H1)==70 and not any(H1[15:]))
    M,mm,_=matrix_at(rows,w,14);r,rs,cs,det=minor(M)
    check('R12 top block: original 18 by 18 minor',
          len(M)==18 and len(mm)==20 and r==18 and det==28394)
    check('R12 independent integer determinant replay',
          int(sp.Matrix([[M[i][j] for j in cs] for i in rs]).det())%P==det)
    print('CERT R12',{'weight':14,'rows':rs,'columns':cs,'det_mod_p':det})
    H2=[max(0,H1[t]-(H1[t-12] if t>=12 else 0)) for t in range(len(H1))]
    check('66 = 90 - 20 - 4 = 90 - 24',sum(H2)==66 and sum(H)-sum(H1)==20
          and sum(H1)-sum(H2)==4)
    raw=series(w,range(8,13),24);stop=next(i for i,x in enumerate(raw) if x<=0)
    check('actual stepwise result equals first-sign truncation at d4',
          H2==[x if i<stop else 0 for i,x in enumerate(raw)])
    print('HILBERT d4 CI=',H[:21]);print('HILBERT d4 after R11=',H1[:15])
    print('HILBERT d4 full=',H2[:15])
    W=15949
    for es,t,witness in ((range(8,12),15,216),(range(8,13),14,8519)):
        M,mm,_=matrix_at({e:rows[e] for e in es},w,t)
        r,rs,cs,det=minor(M)
        check(f'conjugate residue embedding, weight {t}',det==witness)
    W=14122
    check('actual c-axis is not silently discarded',bool(rows[8].get((0,0,2))))


@lru_cache(None)
def control_basis(t):
    return tuple((a,b,j) for a in range(9) for b in range(5) for j in range(2)
                 if a+2*b+4*j==t)


def control_matrix(f,t,vars):
    terms=sp.Poly(f,*vars).terms();deg=sum(a*w for a,w in zip(terms[0][0],(1,2,4)))
    bs=control_basis(t);pos={a:i for i,a in enumerate(bs)};columns=[]
    for a in control_basis(t-deg):
        column=[0]*len(bs)
        for b,z in terms:
            m=tuple(x+y for x,y in zip(a,b))
            if m in pos:column[pos[m]]+=z
        columns.append(column)
    return sp.Matrix(len(bs),len(columns),lambda i,j:columns[j][i])


def check_froberg_control_and_defect():
    u,v,c=sp.symbols('u v c');vs=(u,v,c)
    f=c*u*(u*u+v)**3;g=u**4*v**4+c*u**8
    N=43;H=[];H1=[];H2=[];r1=[];r2=[]
    for t in range(N+1):
        M=control_matrix(f,t,vs);Q=control_matrix(g,t,vs)
        a=M.rank();b=M.row_join(Q).rank()
        H.append(len(control_basis(t)));H1.append(H[t]-a);H2.append(H[t]-b)
        r1.append(a);r2.append(b-a)
    check('control: actual central rank is 3 of 4',
          r1[15]==3 and H[4]==H[15]==4)
    check('control: determinant ten in the binary factor',
          sp.Matrix([[3,1,0],[3,3,1],[1,3,3]]).det()==10)
    expected=[1,1,2,2,4,4,6,6,8,7,8,6,6,3,2]+[0]*(N-14)
    check('control: full Froberg series despite failed intermediate MR',H2==expected)
    check('control: exact lengths 90,72,66',(sum(H),sum(H1),sum(H2))==(90,72,66))
    check('control: the first step leaves extra weights 15 and 16',
          H1[15:17]==[1,1] and not any(H1[17:]))
    check('control: final row repairs both extra weights',r2[15:17]==[1,1])
    Z1=[(H[t-11] if t>=11 else 0)-r1[t] for t in range(N+1)]
    Z2=[(H1[t-12] if t>=12 else 0)-r2[t] for t in range(N+1)]
    raw=series((1,2,4),range(8,13),N)
    rhs=[Z1[t]-(Z1[t-12] if t>=12 else 0)+Z2[t] for t in range(N+1)]
    check('first-defect identity including all negative shifts and high weights',
          [H2[t]-raw[t] for t in range(N+1)]==rhs)
    delta=next(t for t in range(N+1) if Z1[t] or Z2[t])
    check('first defect cannot cancel, but can lie above the final cutoff',
          delta==15 and Z1[15]==Z2[15]==1 and H2[15]-raw[15]==2)
    check('all prefix kernels vanish through the final surviving weight',
          not any(Z1[:15]+Z2[:15]))
    print('CONTROL first-step Hilbert function:',H1[:17])


def check_scope_controls():
    x,y,c,alpha,d,lam=sp.symbols('x y c alpha d lam')
    def jac(F,G):return sp.expand(sp.diff(F,x)*sp.diff(G,y)-sp.diff(F,y)*sp.diff(G,x))
    for n,k in ((2,3),(3,2),(4,3)):
        P=x+y**n;Q=y+P**k
        check(f'automorphism control n={n},k={k}',jac(P,Q)==1)
    H=x+y+x*y
    check('Jacobian-zero composition control',jac(H**2,H**3)==0)
    C=x*x*y*(y+1)**3;D=x*y*(y+1)
    check('Abhyankar control: Jacobian is C, not a nonzero constant',
          sp.expand(jac(C,D)-C)==0 and sp.Poly(C,x,y).total_degree()>0)
    q=y**3+c;A=-q*q/4
    E=sp.expand(6*(A-q*q/4+c*q/4)**2-4*y*A*sp.diff(A,y)-6*(c*q/4)**2)
    check('d3 exceptional c-family survives original E',E==0)
    # Positive weights require a whole max-weight vanishing window.
    check('one zero weight does not imply all higher weights vanish',
          len([a for a in monomials((1,4),1) if a[0]==0])==0
          and len([a for a in monomials((1,4),4) if a[0]==0])==1)
    # A direct d -> d+1 multiplication by y fails both required contracts.
    check('naive degree induction violates the marked linear coefficient',
          sp.diff(y*(y**4+c),y).subs(y,0)==c)
    f_d=(6-8*d)*lam**2-3*lam+sp.Rational(3,8)
    f_next=(6-8*(d+1))*lam**2-3*lam+sp.Rational(3,8)
    check('naive degree induction changes the leading equation by -8 lambda squared',
          sp.expand(f_next-f_d+8*lam**2)==0)
    # Same cutoff and Froberg lower bound do not imply coefficient equality.
    M=((2,0,0),(0,2,0),(0,0,2),(1,1,0))
    def standard_hf(t):
        return sum(not any(all(b>=a for a,b in zip(g,m)) for g in M)
                   for m in monomials((1,1,1),t))
    predicted=series((1,1,1),(2,2,2,2,2),4)
    check('upper cutoff alone does not force Hilbert equality',
          standard_hf(2)==2>predicted[2]==1 and standard_hf(3)==0)


if __name__=='__main__':
    finite_d4()
    check_froberg_control_and_defect()
    check_scope_controls()
    signal.alarm(0)
    print(f'{COUNT} PASS; runtime {perf_counter()-START:.3f} seconds')
