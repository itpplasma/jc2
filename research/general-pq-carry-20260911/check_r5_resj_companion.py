#!/usr/bin/env python3
"""AUTHOR PROOF: first-residual quadratic unit and rank-two presentation.
Predictions made before computation: the c^2 coefficient is a unit for
all d>=4 at BOTH roots; its norm has a zero at d=3; at j<=6 coefficients
from the complete miner match the closed form. All matched.
Oracle: substitute q=T+c, A=lambda*T^2+gamma*c*T-c^2/4 directly into
original corrected GGV squares, with y*d/dy=d*T*d/dT. Do not use the
expanded error or the first-residual coefficient formula as the oracle.
Companion multiplication and b^3 are independently reduced by polynomial
division. No claim that the target lies in the module for all d.
"""
import signal,time
import sympy as S
from check_r5_resj_miner import build

def build_companion(d,model=None):
    """Complete two-row polynomial module, with no free-parameter division.
    Return the scalar monic quadratic, every module column, and b^3 vector.
    """
    if d<4:raise ValueError('d>=4 required; retain both j=2 branches separately')
    M=model or build(d);C=M['C'];z=C.zero;c=C.vars[-1]
    def split(P):
        aa=[C.R.zero for _ in range(4)];bb=[C.R.zero for _ in range(4)]
        for source,dest in ((P.a,aa),(P.b,bb)):
            for mon,value in source.items():
                power=mon[-1]
                if power>=4:raise AssertionError('unexpected c degree')
                key=mon[:-1]+(0,)
                dest[power][key]=dest[power].get(key,0)+value
        return [C(a,b) for a,b in zip(aa,bb)]
    h0,l0,a0,extra=split(M['E'][2*d]);assert not extra
    inv=a0.inv_scalar();ell,h=l0*inv,h0*inv
    phi=c*c+ell*c+h
    columns=[];weights=[]
    for e,P in M['E'].items():
        if e==2*d:continue
        p0,p1,p2,p3=split(P)
        sigma=p0-h*p2+ell*h*p3
        rho=p1-ell*p2+(ell*ell-h)*p3
        assert not (P-sigma-rho*c-(p3*c+p2-ell*p3)*phi)
        columns.extend([(sigma,rho),(-rho*h,sigma-rho*ell)])
        weights.extend([e,e+d])
    v,u,p2,p3=split(M['b']);assert not p2 and not p3
    cubic=(v**3-3*u*u*v*h+u**3*ell*h,
           3*u*v*v-3*u*u*v*ell+u**3*(ell*ell-h))
    assert len(columns)==4*d-8
    return dict(model=M,ell=ell,h=h,u=u,v=v,columns=columns,
                column_weights=weights,cubic=cubic)


def check():
    d,L,g,c,T=S.symbols('d L g c T');k=6-8*d
    rel=L**2-3*L/k+S.Rational(3,8)/k
    A=L*T*T+g*c*T-c*c/4;q=T+c
    E=S.expand(6*(A-q*q/4+c*q/4)**2
               -4*d*T*A*S.diff(A,T)-6*(c*q/4)**2)
    eq=E.coeff(c,1).coeff(T,3)
    gamma=S.solve(eq,g)[0]
    gamma_closed=((16*d-12)*L-1)/(4*(3*d-4))
    def zero_in_field(expr):
        num=S.together(expr).as_numer_denom()[0]
        return S.cancel(S.rem(num,rel,L))==0
    assert zero_in_field(gamma-gamma_closed)
    print('PASS original GGV axis oracle for gamma (all d)',flush=True)
    lead=S.factor(E.coeff(c,2).coeff(T,2).subs(g,gamma_closed))
    lead_closed=(6-4*d)*gamma_closed**2+(2*d-3)*L+S.Rational(3,4)-3*gamma_closed
    assert zero_in_field(lead-lead_closed)
    expected=-(d-3)*(27*d**3-64*d**2+48*d-9)/(4*(3*d-4)**2*(4*d-3))
    assert zero_in_field(lead*lead.subs(L,3/k-L)-expected)
    print('PASS all-d norm of first residual c^2 coefficient',flush=True)
    z=S.Symbol('z',nonnegative=True)
    assert all(v>0 for v in S.Poly((27*d**3-64*d**2+48*d-9).subs(d,z+4),z).all_coeffs())
    print('PASS numerator positivity for d>=4 (positive shifted coefficients)',flush=True)
    x=S.Symbol('x')
    for dd in range(3,8):
        M=build(dd);ctx=M['C'];p=M['E'][2*dd]
        mon=(0,)*(dd-2)+(2,)
        actual=S.Rational(str(p.a.get(mon,0)))+x*S.Rational(str(p.b.get(mon,0)))
        lam=(3*(2*dd-1)*x-S.Rational(3*(2*dd+1),4))/(4*dd-3)
        pred=lead_closed.subs({d:dd,L:lam})
        rr=x*x-S.Rational(dd,2*dd-1)*x+S.Rational(dd*(3*dd-1),12*(2*dd-1)**2)
        assert S.rem(S.together(actual-pred),rr,x)==0
        for e,P in M['E'].items():
            assert all(m[-1]<=e//dd for m in set(P.a)|set(P.b))
        assert all(m[-1]<=1 for m in set(M['b'].a)|set(M['b'].b))
        if dd>=4:build_companion(dd,M)
        print('PASS j=%d complete first residual and c-degree caps'%(dd-1)
              + ('; module division' if dd>=4 else '; exceptional d=3 retained'),flush=True)
    ell,h,u,v,rho,sigma=S.symbols('ell h u v rho sigma')
    phi=c*c+ell*c+h
    assert S.rem(c*(sigma+rho*c),phi,c)==-rho*h+(sigma-rho*ell)*c
    cubic0=v**3-3*u*u*v*h+u**3*ell*h
    cubic1=3*u*v*v-3*u*u*v*ell+u**3*(ell**2-h)
    assert S.expand(S.rem((u*c+v)**3,phi,c)-cubic0-cubic1*c)==0
    print('PASS companion columns and cubic target from independent division',flush=True)
    # Full-row extrapolation control: count weighted monomials without
    # constructing a coefficient matrix or choosing values of free modes.
    dimensions={}
    for j in range(2,31):
        dd=j+1;TT=3*(2*dd-1);parts=[0]*(TT+1);parts[0]=1
        for weight in list(range(1,dd-1))+[dd]:
            for degree in range(weight,TT+1):parts[degree]+=parts[degree-weight]
        dimensions[j]=(parts[TT],sum(parts[TT-e] for e in range(2*dd,4*dd-3)))
    assert dimensions[7]==(10110,8803)
    assert all(rows>cols for j,(rows,cols) in dimensions.items() if j>=7)
    print('PASS full-row cubic extrapolation REFUTED at j=7: 10110 rows, 8803 columns',flush=True)
    print('PASS rank-two presentation only; universal module membership OPEN')

if __name__=='__main__':
    def expired(*_):raise TimeoutError('58-second companion budget exceeded')
    signal.signal(signal.SIGALRM,expired);signal.alarm(58);t=time.monotonic()
    check();print('elapsed %.3fs'%(time.monotonic()-t))
