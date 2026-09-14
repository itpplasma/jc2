#!/usr/bin/env python3
"""Route (B), R3 Res_j uniform: exact identity and hostile-control checks.

Predictions recorded before the computations (not a universal decision):
P1. The original square residual and the directly differentiated bracket
    give the corrected low rows, factorization, and reconstruction identity.
P2. Both leading roots and the d=3 and homogeneous families survive;
    the full Laurent resonances include d=12 and 27.
P3. The quartic parametrization and its derivative identity hold with m=0
    retained. The U4 high-row match still has nonzero middle remainder.
P4. On c=0 the primitive identities imply a polynomial W, not W=0.
    The explicit syzygy control has W != 0 and g^2 does not divide h.
P5. Under W=0 ONLY, the leading equation factors by d-3r^2;
    the elimination identity Z and its origin coefficient hold.

Exploratory discrepancies, retained rather than hidden:
- The hoped-for unconditional g^2|h inference was unsupported; P4 refutes
  its proposed derivation from the two lowest bracket equations alone.
- Dropping WK/g^2 at a contact was invalid: its value can be nonzero.
- One exploratory oracle combined the x^3 row with the wrong sign in
  the identity for 2(g-2yg')K; the corrected combination is tested below.

No Groebner basis, root sampling, external CAS, or downloaded checker.
SymPy is the sole non-standard dependency. A 55-second alarm bounds a run.
The symbolic calculations check identities; finite d=3..8 tests are controls,
not certificates of C_d. j=2..5 decisions remain upstream inputs.
"""
from __future__ import annotations
import signal
import sys
import time
import sympy as S

START = time.monotonic()
PASS = FAIL = 0
x, y, t = S.symbols('x y t')
R = S.Rational


def expired(signum, frame):
    raise TimeoutError('55-second checker limit reached')


if hasattr(signal, 'SIGALRM'):
    signal.signal(signal.SIGALRM, expired)
    signal.alarm(55)


def zero(value):
    return S.cancel(S.expand(value)) == 0


def check(name, condition):
    global PASS, FAIL
    ok = bool(condition)
    PASS += int(ok)
    FAIL += int(not ok)
    print(('PASS ' if ok else 'FAIL ') + name, flush=True)


def eqs(name, values):
    check(name, all(zero(z) for z in values))


def square(A, q, mu0, mu1, b, m):
    B = m*q/4-b*y/6
    return S.expand(6*(A-q*q/4+B)**2-4*y*A*S.diff(A,y)
                    -6*B**2+b*y*q*q-3*mu1*y*y*q+6*mu0*y**3)


def bracket(P, Q):
    return S.Poly(S.expand(S.diff(P,x)*S.diff(Q,y)
                          -S.diff(P,y)*S.diff(Q,x)), x)


def reconstruction(A, q, mu1, b, m, kernel=0):
    """Integrate the x^3,x^2,x rows, keeping both integration constants."""
    qq = S.Poly(q,y)
    p2 = m+kernel*y
    for k in range(2,qq.degree()+1):
        p2 += R(3*k-1,2*(k-1))*qq.nth(k)*y**k
    p1 = S.cancel((A+q*p2-3*q*q/4)/y)
    q0p = S.cancel((b-2*p2*S.diff(q,y)-p1+q*S.diff(p2,y)
                    +2*y*S.diff(p1,y))/(3*y))
    p0p = S.cancel((2*p2*q0p+p1*S.diff(q,y)-q*S.diff(p1,y)-mu1)/(2*y))
    for obj in (p1,q0p,p0p):
        if S.denom(obj).has(y):
            raise ValueError('Reconstruction lost polynomial descent')
    q0 = S.integrate(q0p,y)+11
    p0 = S.integrate(p0p,y)-13
    P = x**3*y+x*x*p2+x*p1+p0
    Q = x*x*y+x*q+q0
    return P,Q


def basic_and_families():
    m,b,c,h,q2,q3,mu0,mu1 = S.symbols('m b c h q2 q3 mu0 mu1')
    A=-m*m/4+b*y+c*y*y+h*y**3
    q=m+q2*y*y+q3*y**3
    E=square(A,q,mu0,mu1,b,m)
    ep=S.Poly(E,y)
    eqs('corrected low rows (generic jets)',
        [ep.nth(0),ep.nth(1),ep.nth(2)+m*(m*c+3*mu1),
         ep.nth(3)-(6*mu0-2*b*c)])
    AA,qq,Ap = S.symbols('AA qq Ap')
    B=m*qq/4-b*y/6
    Ejet=6*(AA-qq*qq/4+B)**2-4*y*AA*Ap-6*B*B+b*y*qq*qq-3*mu1*y*y*qq+6*mu0*y**3
    L=3*qq*qq-3*m*qq+2*b*y
    V=3*qq**4/8-3*m*qq**3/4+3*b*y*qq*qq/2-3*mu1*y*y*qq+6*mu0*y**3
    eqs('factorization from the square definition', [Ejet-V+AA*(4*y*Ap-6*AA+L)])
    for d in range(3,9):
        for sign in (-1,1):
            a=(3+sign*2*S.sqrt(3*d))/(12-16*d)
            eqs(f'homogeneous solution d={d}, sign={sign}',
                [square(a*y**(2*d),y**d,0,0,0,0)])
            nu=R(3*d-2,2*d-1)
            xx=((4*d-3)*a+R(3*(2*d+1),4))/(3*(2*d-1))
            tau=S.binomial(nu,3)+nu*(nu-1)*xx
            b4=S.binomial(nu,4)+3*S.binomial(nu,3)*xx+S.binomial(nu,2)*xx*xx
            eqs(f'both-root dictionary d={d}, sign={sign}', [b4])
            check(f'nonzero x*tau d={d}, sign={sign}', not zero(xx*tau))
    eqs('d=3 family, arbitrary m', [square(-(y**3+m)**2/4,y**3+m,0,0,0,m)])
    eqs('degree-zero b!=0 control survives', [square(-m*m/4+b*y,m,0,0,b,m)])
    aex=1-y**3-y**6/4
    eqs('GGV 3.1 equation-only control mu0=2', [square(aex,y**3+2,2,0,0,2)])
    check('GGV 3.1 fails marked initial value', aex.subs(y,0) != -1)
    check('A|V alone does not imply E=0', not zero(square(y**6,y**3,0,0,0,0)))
    check('same A|V control really has zero division remainder', S.rem(3*y**12/8,y**6,y)==0)
    for tt in (1,2,3):
        d=3*tt*tt
        for a,k in ((-R(1,4*(2*tt-1)),6*tt*(2*tt-1)),
                    (R(1,4*(2*tt+1)),6*tt*(2*tt+1))):
            z=S.symbols('z')
            # Independent first variation of E, including negative exponents.
            linear=S.expand(S.diff(square(a*y**(2*d)+z*y**(2*d-k),y**d,0,0,0,0),z).subs(z,0))
            eqs(f'full-Laurent resonance d={d}, k={k}', [linear])
    for d in range(3,9):
        for mm in (0,2):
            for cc in (0,5):
                bb=S.Integer(3)
                q=y**d+mm+sum((k%3-1)*y**k for k in range(2,d))
                A=-R(mm*mm,4)+bb*y+cc*y*y+7*y**3+R(2,5)*y**(2*d)
                A+=sum((k%5-2)*y**k for k in range(4,2*d))
                mu1=-R(mm*cc,3); mu0=R(3*cc,3)
                P,Q=reconstruction(A,q,mu1,bb,mm,kernel=5)
                B=bracket(P,Q)
                eqs(f'original-bracket reconstruction d={d}, m={mm}, c={cc}',
                    [B.nth(4)-y,B.nth(3)-mm,B.nth(2)-bb,B.nth(1)-mu1,
                     square(A,q,mu0,mu1,bb,mm)+6*y**3*(B.nth(0)-mu0)])


def middle_and_curve():
    m=-R(59,1375); b=-R(21,34375); c=R(348,6875)
    q=y**3+y*y+m
    A=-y**6/4-3*y**5/5-39*y**4/100+R(37,2750)*y**3+c*y*y+b*y-R(3481,7562500)
    E=square(A,q,b*c/3,-m*c/3,b,m)
    expected=-6*y**4*(2255*y+538)/47265625
    eqs('U4 dense match: exact nonzero middle residual', [E-expected])
    check('U4 has b*c!=0 and R!=0', b*c!=0 and not zero(E))
    ep=S.Poly(E,y)
    eqs('U4 every low and high row', [ep.nth(i) for i in [0,1,2,3]+list(range(6,13))])
    eqs('U4 all corrected IC', [q.subs(y,0)-m,S.diff(q,y).subs(y,0),
        A.subs(y,0)+m*m/4,S.diff(A,y).subs(y,0)-b,m*S.diff(A,y,2).subs(y,0)-2*m*c])
    L=3*q*q-3*m*q+2*b*y
    V=3*q**4/8-3*m*q**3/4+3*b*y*q*q/2+m*c*y*y*q+2*b*c*y**3
    quotient,remainder=S.div(V,A,y)
    eqs('high-row cofactor and remainder, independent Euclidean division',
        [quotient-(4*y*S.diff(A,y)-6*A+L),remainder-E])
    m,b,c,Q,Qp=S.symbols('m b c Q Qp')
    mu1=-m*c/3; mu0=b*c/3
    V=3*Q**4/8-3*m*Q**3/4+3*b*y*Q*Q/2-3*mu1*y*y*Q+6*mu0*y**3
    G=2*m-4*b*t+8*mu1*t*t-16*mu0*t**3
    f=t*G
    eqs('V at q=0 retains both m branches', [V.subs(Q,0)-2*b*c*y**3])
    eqs('rational factor form of V',
        [V-R(3,8)*Q**3*(Q-G.subs(t,y/Q))])
    eqs('quartic curve parametrization, all parameter strata', [V.subs({Q:G,y:f})])
    Vprime=S.diff(V,y)+Qp*S.diff(V,Q)
    Hprime=Qp*S.diff(f,t)-S.diff(G,t)
    eqs('curve derivative identity from original V',
        [Vprime.subs({Q:G,y:f})-R(3,8)*G*G*Hprime])
    eqs('m=0 even quartic f', [f.subs(m,0)-(-4*b*t*t-R(16,3)*b*c*t**4)])


def primitive_and_separated():
    g,v,u,p,h,W,m,b = S.symbols('g v u p h W m b')
    gp,gpp,vp,up,pp=S.symbols('gp gpp vp up pp')
    q=g*v; qp=gp*v+g*vp
    K=p*v-y*u; Kp=pp*v+p*vp-u-y*up
    S1=g*g*vp-2*y*h-v*W
    S2=g*g*up-2*p*h-u*W
    B1=2*p*h*v+g*g*(u*vp-up*v)-2*y*h*u
    B2=3*y*h*v+2*p*qp+g*u-q*pp-2*y*(gp*u+g*up)
    B3=3*y*qp+2*p-2*y*pp-q
    eqs('primitive syzygy from the x row', [B1-u*S1+v*S2])
    eqs('g^2 divides WK: exact differentiated identity',
        [g*g*(Kp-pp*v+u)-W*K-p*S1+y*S2])
    T=2*y*g*g*Kp-2*(y*W+g*g)*K-g*g*v*(3*y*qp-q-m)
    eqs('contact identity from the original x^3 row',
        [T-2*y*(p*S1-y*S2)+g*g*v*(B3-m)])
    sub={h:g*g*vp/(2*y),up:p*vp/y}
    D=g-2*y*gp; Dp=-gp-2*y*gpp
    I=R(3,2)*g*g*v*vp+2*gp*K-g*Kp
    II=2*(K-y*Kp)-(m*v+g*v*v-3*y*gp*v*v-3*y*g*v*vp)
    III=2*D*K-m*g*v-g*(g-3*y*gp)*v*v+2*b*y
    eqs('W=0 equations I, II, III (corrected oracle sign)',
        [(B2-I).subs(sub),(II-v*(B3-m)).subs(sub),
         (III+2*y*(B2-b)-g*v*(B3-m)).subs(sub)])
    rhs=m*g*v+g*(g-3*y*gp)*v*v-2*b*y
    drhs=sum(S.diff(rhs,z)*dz for z,dz in ((y,1),(g,gp),(gp,gpp),(v,vp)))
    kval=rhs/(2*D)
    kpval=(R(3,2)*g*g*v*vp+2*gp*kval-b)/g
    differentiated=(2*D*kpval+2*Dp*kval-drhs)*g*D
    Z=2*g*D*(m-g*v)*vp+(g*g*Dp-3*D*D*gp)*v*v-2*m*(gp*D+g*Dp)*v+4*b*y*Dp
    eqs('Z by independent differentiation and elimination', [differentiated+g*Z/2])
    G0,G2,G3,V2,V3=S.symbols('G0 G2 G3 V2 V3')
    gj=G0+G2*y*y+G3*y**3; vj=m/G0+V2*y*y+V3*y**3
    zj=S.expand(Z.subs({g:gj,gp:S.diff(gj,y),gpp:S.diff(gj,y,2),v:vj,vp:S.diff(vj,y)}))
    eqs('W=0 origin obstruction to g''(0)!=0', [zj.coeff(y,1)+4*G2*m*m])
    d,r=S.symbols('d r')
    gamma=(3*d-1)/(2*(d-1))
    aa=S.cancel(gamma*(d-r)/(2*d-r-1)-gamma+R(3,4))
    leading=(6-8*d)*aa*aa-3*aa+R(3,8)
    eqs('W=0 leading obstruction, symbolic d and r',
        [leading+(3*r*r-d)*(3*d-1)/(2*(-2*d+r+1)**2)])
    eqs('separated sector selects the negative leading root, symbolic r',
        [aa.subs(d,3*r*r)+1/(4*(2*r-1))])
    for rr in range(1,6):
        dd=3*rr*rr
        eqs(f'separated leading resonance control r={rr}, d={dd}', [leading.subs({d:dd,r:rr})])
    # Lowest two rows alone: the claimed automatic divisibility is false.
    gg=y-1; vv=S.Integer(1); uu=y; hh=S.Integer(1)
    pp2=y*y+(y-1)**2/2
    P=x**3*y+x*x*pp2+x*gg*uu+y*y/2
    Q=x*x*y+x*gg+y
    br=bracket(P,Q)
    eqs('contact control satisfies the lowest two bracket rows', [br.nth(0),br.nth(1)])
    check('contact control fails the required constant x^2 row', S.degree(br.nth(2),y)>0)
    ww=gg*gg*S.diff(vv,y)-2*y*hh
    kk=pp2*vv-y*uu
    check('automatic g^2|h falsifier (not a normalized solution)', S.rem(hh,gg*gg,y)!=0)
    eqs('contact control W and K', [ww+2*y,kk-(y-1)**2/2])
    eqs('contact term WK/g^2 is -1 at the root, not zero',
        [S.cancel(ww*kk/(gg*gg)).subs(y,1)+1])
    eqs('contact derivative cancellation actually occurs',
        [(S.diff(pp2,y)*vv-uu).subs(y,1)-1,S.diff(kk,y).subs(y,1)])
    # Independent local leading-order controls for the contact identity.
    # These are valuation checks, not polynomial solutions of all rows.
    z=S.symbols('z')
    cases=[(kk,0) for kk in range(1,5)]+[(kk,2) for kk in range(2,5)]+[(1,3)]
    for kk,mm in cases:
        gg=z**kk; yy=1+z; qq=gg
        defect=S.expand(3*yy*S.diff(qq,z)-qq-mm)
        ell=min(mon[0] for mon,coef in S.Poly(defect,z).terms() if coef)
        nn=2*kk+ell
        lc=S.Poly(defect,z).nth(ell)
        kval=-lc*z**nn/2
        left=S.expand(2*yy*gg**2*S.diff(kval,z)-2*(yy+gg**2)*kval)
        right=S.expand(gg**2*defect)
        order_left=min(mon[0] for mon,coef in S.Poly(left,z).terms() if coef)
        order_right=min(mon[0] for mon,coef in S.Poly(right,z).terms() if coef)
        check(f'contact leading orders k={kk}, m={mm}', order_left==order_right==nn)
        eqs(f'contact leading cancellation k={kk}, m={mm}',
            [S.Poly(left-right,z).nth(nn)])


def hostile_controls():
    C=x*x*y*(y+1)**3; D=x*y*(y+1)
    eqs('Abhyankar J(C,D)=C, not constant Keller', [bracket(C,D).as_expr()-C])
    H=x*x+y
    eqs('Jacobian-zero composition survives', [bracket(H**2,H**3).as_expr()])
    P=x+y**16; Q=y+P*P
    eqs('triangular automorphism with degree gcd 16', [bracket(P,Q).as_expr()-1])


def main():
    basic_and_families()
    middle_and_curve()
    primitive_and_separated()
    hostile_controls()
    print(f'SUMMARY {PASS} PASS, {FAIL} FAIL, {time.monotonic()-START:.3f} seconds')
    print('TERMINAL C_d / Res_j: OPEN. No uniform or new fixed-degree decision.')
    return int(FAIL!=0)


if __name__=='__main__':
    try:
        code=main()
    except Exception as exc:
        print(f'FAIL checker exception: {type(exc).__name__}: {exc}',file=sys.stderr)
        code=1
    finally:
        if hasattr(signal,'SIGALRM'):
            signal.alarm(0)
    sys.exit(code)
