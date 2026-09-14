#!/usr/bin/env python3
"""Route A R4: exact moment kernel and coefficient presentation.
Predictions recorded before testing:
(1) the binomial moment kernel equals direct Laurent multiplication;
(2) all descending pivots and the source pivot are nonzero on both branches;
(3) the construction leaves exactly [y^4],...,[y^(2d)] of E;
(4) the d=3 negative-branch family and degree-zero arbitrary-b control survive;
(5) a trial variational certificate bc in the residual ideal FAILS at d=4,
    with ranks (13,14) at weight 13; b^2 also fails with ranks (18,19).
The trial was tested after proposing it; the failing result is a control, not
an emptiness proof. No Groebner basis. Original square/bracket oracles.
"""
import signal
import time
from functools import lru_cache
import sympy as S
from sympy.polys.matrices import DomainMatrix

signal.signal(signal.SIGALRM, lambda *_: (_ for _ in ()).throw(TimeoutError('58 s cap')))
signal.alarm(58)
START = time.monotonic()
Y = S.Symbol('y')
PASS = 0


def check(name, condition):
    global PASS
    if not condition:
        print('FAIL', name, flush=True)
        raise AssertionError(name)
    PASS += 1
    print('PASS', name, flush=True)


def square(q, A, b, c, m):
    """Independent oracle: original square equation, not the kernel."""
    B = m*q/4-b*Y/6
    return S.Poly(S.expand(6*(A-q*q/4+B)**2-4*Y*A*S.diff(A,Y)
                          -6*B*B+b*Y*q*q+m*c*Y*Y*q+2*b*c*Y**3), Y)


def normal(d, sign, values=None):
    if d < 3 or sign not in (-1, 1):
        raise ValueError('d >= 3 and sign in {-1,1} required')
    ps = S.symbols('p1:'+str(d-1))
    m = S.Symbol('m')
    if values is not None:
        if len(values) != d-1:
            raise ValueError('expected d-1 coefficient values')
        ps, m = tuple(map(S.sympify,values[:-1])), S.sympify(values[-1])
    q = Y**d+sum(p*Y**(d-i) for i,p in enumerate(ps,1))+m
    lam = (-3+sign*2*S.sqrt(3*d))/(16*d-12)
    def simp(e):
        return S.factor(S.radsimp(S.expand(e)))
    # Coefficient construction uses the expanded convolution expression.
    def high(A):
        return S.Poly(S.expand(6*A*A-4*Y*A*S.diff(A,Y)-3*q*q*A
                              +3*m*q*A+S.Rational(3,8)*q**4-3*m*q**3/4),Y)
    A = lam*Y**(2*d)
    for r in range(2*d-1,1,-1):
        pivot = (12-8*d-4*r)*lam-3
        a = simp(-high(A).nth(2*d+r)/pivot)
        A += a*Y**r
    beta = (6-8*d)*lam-S.Rational(3,2)
    b = simp(-high(A).nth(2*d+1)/beta)
    c = S.expand(A).coeff(Y,2)
    A += b*Y-m*m/4
    err = square(q,A,b,c,m)
    rs = [simp(err.nth(k)) for k in range(4,2*d+1)]
    return q, S.expand(A), b, simp(c), m, rs, ps+(m,), err


def mul(a,b,N):
    out=[S.S.Zero]*(N+1)
    for i,x in enumerate(a):
        if x == 0: continue
        for j,y in enumerate(b[:N-i+1]):
            if y != 0: out[i+j] += x*y
    return [S.expand(x) for x in out]


def pow_binomial(f, a, N):
    h=list(f)+[S.S.Zero]*(N+1-len(f));h[0]=0
    out=[S.S.One]+[S.S.Zero]*N
    term=out[:]
    minexp=next((i for i in range(1,N+1) if h[i]!=0),None)
    if minexp is None:return out
    for r in range(1,N//minexp+1):
        term=mul(term,h,N)
        co=S.binomial(a,r)
        out=[S.expand(v+co*w) for v,w in zip(out,term)]
    return out


def pow_recurrence(f,a,N):
    out=[S.S.One]
    for n in range(1,N+1):
        out.append(S.expand(sum((((a+1)*k-n)*f[k]*out[n-k]
                                  for k in range(1,min(n,len(f)-1)+1)),S.S.Zero)/n))
    return out


def moment_checks():
    # Nonzero values for EVERY allowed lower mode, evaluated at z=2 and z=3.
    # These dense samples are not a coefficientwise symbolic proof.
    for j in (2,3,4,5):
        m,n=2*j+1,3*j+1
        N=m+n-1
        for z in (S.Integer(2),S.Integer(3)):
            # All capped D_i, with both tied coefficients nonzero; D_0's
            # constant is the legal normalization. No claim of a residual zero.
            Ds={0:3*z*z+2*z,1:S.Rational(2,7)*4*z*z+z+3}
            Ds.update({i:(i+1)*z+i+2 for i in range(2,j+1)})
            Ds[j+1]=2*z+j+3
            Ds.update({i:i+2 for i in range(j+2,m-1)})
            f=[S.S.One]+[S.S.Zero]*N
            for i,v in Ds.items():f[m-i]=v
            modes={k:S.Integer(k+1) for k in range(1,n) if k%m}
            modes[n]=S.S.One
            G=[S.S.Zero]*(n+1) # indexed by power of s
            for k,ck in modes.items():
                a=pow_recurrence(f,S.Rational(k,m),k)
                for h in range(k+1):G[k-h]+=ck*a[h]
            Fs={m-1:S.Integer(m)}
            Fs.update({i-1:i*v for i,v in Ds.items() if i})
            for i in range(1,m):
                # Direct Laurent product G F_s F^(-i/m).
                inv=pow_recurrence(f,-S.Rational(i,m),N)
                direct=sum((g*t*inv[r+s-i+1]
                            for r,g in enumerate(G) for s,t in Fs.items()
                            if 0<=r+s-i+1<=N),S.S.Zero)
                # Closed finite binomial coefficient kernel.
                val=S.S.Zero
                bb=pow_binomial(f,S.Rational(m-i,m),N)
                for k,ck in modes.items():
                    aa=pow_binomial(f,S.Rational(k,m),k)
                    val+=ck*S.Rational(m,m-i)*sum(
                        ((h-k)*aa[h]*bb[k+m-i-h] for h in range(k+1)),S.S.Zero)
                check(f'moment j={j} z={z} i={i}',S.expand(direct-val)==0)


def pivot_checks():
    t,r=S.symbols('t r')
    d=3*t*t;la=1/(4*(1-2*t))
    alpha=(12-8*d-4*r)*la-3
    beta=(6-8*d)*la-S.Rational(3,2)
    check('pivot factorizations symbolic',S.factor(alpha-(r+6*t*t-6*t)/(2*t-1))==0
          and S.factor(beta-3*t)==0)
    check('leading equation symbolic',S.factor((6-8*d)*la*la-3*la+S.Rational(3,8))==0)
    for dd in range(3,13):
        for sg in (-1,1):
            ll=(-3+sg*2*S.sqrt(3*dd))/(16*dd-12)
            check(f'nonzero pivots d={dd} sign={sg}',all(
                S.simplify((12-8*dd-4*rr)*ll-3)!=0 for rr in range(2,2*dd))
                and S.simplify(((6-8*dd)*ll-S.Rational(3,2))**2-3*dd)==0)


@lru_cache(None)
def monomials(weights,N):
    if not weights:return ((),) if N==0 else ()
    return tuple((i,)+v for i in range(N//weights[0]+1)
                 for v in monomials(weights[1:],N-i*weights[0]))


def ranks(rs,vs,weights,target,W,d):
    mm=monomials(weights,W);cols=[]
    for f,w in zip(rs,range(4*d-4,2*d-1,-1)):
        for a in monomials(weights,W-w):
            ff=S.prod(v**e for v,e in zip(vs,a))
            poly=S.Poly(S.expand(f*ff),*vs)
            cols.append([poly.coeff_monomial(e) for e in mm])
    target=S.Poly(S.expand(target),*vs)
    M=S.Matrix(len(mm),len(cols),lambda i,j:cols[j][i])
    B=S.Matrix([target.coeff_monomial(e) for e in mm])
    K=S.QQ.algebraic_field(S.sqrt(3*d))
    D=DomainMatrix.from_Matrix(M).convert_to(K)
    DB=DomainMatrix.from_Matrix(M.row_join(B)).convert_to(K)
    return len(D.rref()[1]),len(DB.rref()[1])


def residual_checks():
    for d in (3,4):
        for sg in (-1,1):
            q,A,b,c,m,rs,vs,err=normal(d,sg)
            check(f'exact residual window d={d} sign={sg}',
                  all(S.simplify(err.nth(k))==0 for k in range(4*d+1)
                      if k<4 or k>2*d))
            ws=tuple(range(1,d-1))+(d,)
            for k,f in enumerate(rs,4):
                check(f'weight d={d} sign={sg} row={k}',all(
                    sum(w*e for w,e in zip(ws,mon))==4*d-k
                    for mon,co in S.Poly(f,*vs).terms() if co!=0))
            if d==4:
                check(f'bc ideal-membership falsifier sign={sg}',
                      ranks(rs,vs,ws,b*c,4*d-3,d)==(13,14))
                check(f'b^2 ideal-membership falsifier sign={sg}',
                      ranks(rs,vs,ws,b*b,4*d-2,d)==(18,19))
    # Higher d: independent original-square replay on dense exact samples,
    # never an all-degree emptiness inference.
    for d in (5,6,7,8):
        for sg in (-1,1):
            vals=[(-1)**i*(i+1) for i in range(d-2)]+[0 if sg==1 else 2]
            q,A,b,c,m,rs,vs,err=normal(d,sg,vals)
            check(f'dense square replay d={d} sign={sg}',
                  all(S.simplify(err.nth(k))==0 for k in range(4*d+1)
                      if k<4 or k>2*d))


def controls():
    m,b=S.symbols('m b')
    q=Y**3+m
    check('d=3 GGV family preserved',square(q,-q*q/4,0,0,m).is_zero)
    check('degree-zero arbitrary-b preserved',square(m,-m*m/4+b*Y,b,0,m).is_zero)
    # Independent generic-jet bracket oracle for reconstruction's scalar defect.
    q,p,r,f1,g1,qp,pp,rp=S.symbols('q p r f1 g1 qp pp rp')
    A=Y*r-q*p+3*q*q/4
    Ap=r+Y*rp-qp*p-q*pp+3*q*qp/2
    J3=3*Y*qp-q+2*p-2*Y*pp
    J2=3*Y*f1+2*p*qp-pp*q+r-2*Y*rp
    J1=2*p*f1+r*qp-rp*q-2*Y*g1
    J0=r*f1-q*g1
    mu0,mu1,mu2,mu3=S.symbols('mu0 mu1 mu2 mu3')
    BB=mu3*q/4-mu2*Y/6
    EE=S.expand(6*(A-q*q/4+BB)**2-4*Y*A*Ap-6*BB*BB
                +mu2*Y*q*q-3*mu1*Y*Y*q+6*mu0*Y**3)
    # Substitute the actual bracket coefficients, avoiding any division.
    check('square from direct bracket jets',S.expand(EE.subs(
          {mu0:J0,mu1:J1,mu2:J2,mu3:J3}))==0)
    x,z=S.symbols('x z')
    C=x*x*z*(z+1)**3;D=x*z*(z+1)
    jac=lambda F,G:S.expand(S.diff(F,x)*S.diff(G,z)-S.diff(F,z)*S.diff(G,x))
    check('Abhyankar hostile control',jac(C,D)==S.expand(C))
    check('composition hostile control',jac(C**2,C**3)==0)
    P=x+z**3;Q=z+P**2
    check('triangular automorphism hostile control',jac(P,Q)==1)


def main():
    pivot_checks();moment_checks();residual_checks();controls()
    signal.alarm(0)
    print(f'{PASS} PASS, 0 FAIL; {time.monotonic()-START:.3f} s')


# APPENDED CHECKPOINT: predictions made before this run.
# Axis coefficient K has the stated symbolic factorization, nonzero for d>=4
# at both branches. Cyclic support r>=3 with b!=0 forces m=c=0. The binomial
# resultant is replayed only as the reviewed C2 input, not a new full theorem.
def support_checks():
    z,m,d,lam,a,t=S.symbols('z m d lam a t')
    q=z+m; A=lam*z*z+a*m*z-m*m/4
    # Independent original square, y d/dy = d z d/dz on this axis.
    E=S.expand(6*(A-q*q/4+m*q/4)**2-4*d*z*A*S.diff(A,z)
                -6*(m*q/4)**2)
    aa=S.solve(E.coeff(z,3),a)[0]
    KK=S.factor(E.coeff(z,2).subs(a,aa)/m**2)
    sub={d:3*t*t,lam:1/(4*(1-2*t))}
    K=-3*(t-1)*(9*t**3-8*t*t+1)/(2*(2*t-1)*(3*t-2)**2)
    check('axis high coefficient symbolic',S.factor(aa.subs(sub)+1/(2*(3*t-2)))==0)
    check('axis residual coefficient symbolic',S.factor(KK.subs(sub)-K)==0)
    check('axis d=3 exceptional family retained',K.subs(t,1)==0)
    u=S.symbols('u',nonnegative=True)
    # Every displayed coefficient has strict sign on u>=0.
    pos=S.Poly(S.expand((9*t**3-8*t*t+1).subs(t,1+u)),u)
    neg=S.Poly(S.expand(-(9*t**3-8*t*t+1).subs(t,-1-u)),u)
    check('axis cubic positivity both rays',all(v>0 for v in pos.all_coeffs())
          and all(v>0 for v in neg.all_coeffs()))
    # Semigroup feasibility is checked independently by integer combinations.
    def semigroup(gens,N):
        attainable={0}
        for n in range(1,N+1):
            if any(n-g in attainable for g in gens):attainable.add(n)
        return attainable
    for dd in range(4,25):
        for rr in range(3,dd-1):
            drops=tuple(range(rr,dd-1,rr))
            ss=semigroup(drops,2*dd)
            # Necessary monomials in b, with m present or absent.
            b_can=(2*dd-1 in ss) or (dd-1 in ss)
            if b_can:
                assert dd not in ss and 2*dd not in ss
            if 2*dd-1 in ss:assert 2*dd-2 not in ss
    check('cyclic support monomial feasibility all d=4..24',True)
    # At two genuine cyclic-support sample strata, replay the normal form.
    for dd,rr in ((5,3),(8,3)):
        for sg in (-1,1):
            vals=[S.S.Zero]*(dd-2)+[m]
            for r in range(rr,dd-1,rr):vals[r-1]=S.Integer(1+r//rr)
            q,A,b,c,mm,rs,vs,err=normal(dd,sg,vals)
            # Pure-m^2 term of the top residual is universal, regardless of
            # active cyclic lower modes. Its possible competitors are absent.
            theta=S.Rational(1,2)-1/(8*S.expand(A).coeff(Y,2*dd))
            check(f'cyclic top residual d={dd} sign={sg}',
                  S.simplify(rs[-1]-K.subs(t,theta)*m*m)==0)
            check(f'cyclic c after m=0 d={dd} sign={sg}',S.simplify(c.subs(m,0))==0)
    ell,h,a,z=S.symbols('ell h a z')
    U=(z+h)**2*(a*z+h*(a-S.Rational(3,4)))
    b=h**3*(a-S.Rational(3,4)); Qred=z*(z+h)**2
    # Original-square substitution A=y U(y^ell), q^2/y=Qred at s=1.
    EE=S.expand(6*(U-Qred/4-b/6)**2-4*U*(U+ell*z*S.diff(U,z))
                 -b*b/6+b*Qred)
    fact=S.div(S.Poly(EE,z),S.Poly(-z*(z+h)**3/8,z))
    check('C2 binomial reduction independently replayed',fact[1].is_zero)
    P1=S.factor(fact[0].nth(1)/h);P2=S.factor(fact[0].nth(2))
    R=S.factor(S.resultant(P2,P1,a))
    check('C2 binomial resultant replay',S.expand(R+18432*(3*ell+1)*(75*ell**2-30*ell-2))==0)

_previous_main=main

def main():
    pivot_checks();moment_checks();residual_checks();controls();support_checks()
    signal.alarm(0)
    print(f'{PASS} PASS, 0 FAIL; {time.monotonic()-START:.3f} s')


# A2 predictions: proper rational T forces d>=2k; cyclic support strengthens
# this to 4k+r-1<=2d. At s=2L-1 at most one unit of pole cancellation is allowed.
# Rational controls attain the bound but MUST NOT be called full solutions.
def pole_budget_checks():
    z,t,b=S.symbols('z t b')
    n=S.symbols('n',integer=True,positive=True)
    # Local origin coefficient, independently in E/y^2 before q can enter.
    # U=b+eps*y^n: its coefficient is b*eps*(2-4n).
    eps,X=S.symbols('eps X')
    U=b+eps*X
    local=S.expand(2*U*U-4*U*n*eps*X-2*b*U)
    check('origin indicial coefficient symbolic',S.expand(local.coeff(X)-b*eps*(2-4*n))==0)
    for k in range(2,7):
        H=Y**k+Y+2
        T=Y**(2*k-2)*(Y+1)/(H*H)
        check(f'proper pole-budget saturation control k={k}',
              S.limit(Y*T,Y,S.oo)==1 and
              S.limit(T/Y**(2*k-2),Y,0)==S.Rational(1,4))
    for L in range(1,5):
        ss=2*L-1
        H=z**L+z+3
        # If L=1 the leading coefficient of H is 2; keep it monic.
        H=H/S.Poly(H,z).LC()
        tau=z**(ss-1)*(z+1)/(H*H)
        check(f'cyclic rational equality control L={L}',
              S.limit(z*tau,z,S.oo)==1 and
              S.limit(tau/z**(ss-1),z,0)!=0)
    for r in (3,5,7,9):
        for L in range(1,5):
            for ss in range(1,2*L+4,2):
                k=(r*ss+1)//2;d=k+r*L
                assert (ss<=2*L-1)==(4*k+r-1<=2*d)
    check('cyclic inequality index conversion',True)
    # Degree-one local zero strata: deficit 0=contact, 1=simple A root,
    # 2=regular. For higher multiplicity the latter deficits only increase.
    check('one-unit pole-deficit classification',all(
        (2*mult-1<=1)==(mult==1) and 2*mult>1 for mult in range(1,8)))


def main():
    pivot_checks();moment_checks();residual_checks();controls()
    support_checks();pole_budget_checks()
    signal.alarm(0)
    print(f'{PASS} PASS, 0 FAIL; {time.monotonic()-START:.3f} s')

if __name__=='__main__':main()
