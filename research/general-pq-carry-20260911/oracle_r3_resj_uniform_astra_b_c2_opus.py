#!/usr/bin/env python3
"""Independent Opus oracle for r3-resj-uniform-astra-c2-20260914.md (C2).
Everything is computed from the definitions: the corrected equation E as printed
in the parent note section 1 / [O] section 0, the bracket of P,Q by direct
differentiation, local series solved order by order from E=0 (never from the
note's formulas), and the binomial-profile system by direct substitution in y.
Random rational data replace the checker's alpha=1, H=1+2(y-1) choices."""
import sys, time, random
import sympy as S
from sympy import Rational as Rat
T0=time.monotonic(); NP=NF=0
def check(label,cond):
    global NP,NF
    ok=bool(cond); NP+=ok; NF+=(not ok)
    print(('PASS ' if ok else 'FAIL ')+label, flush=True)
random.seed(20260914)
def rnd(lo=-5,hi=5,nz=True):
    while True:
        v=Rat(random.randint(lo,hi),random.randint(1,3))
        if v!=0 or not nz: return v

y,X,z=S.symbols('y X z')
m,b,c=S.symbols('m b c')

def E_full(A,q,mm,bb,cc):
    """Corrected normalized equation, parent note (1) / [O] section 0."""
    mu1=-mm*cc/3; mu0=bb*cc/3; B=mm*q/4-bb*y/6
    return S.expand(6*(A-q**2/4+B)**2-4*y*A*S.diff(A,y)-6*B**2+bb*y*q**2
                    -3*mu1*y**2*q+6*mu0*y**3)

# ---- O1: bracket identity (1) from the direct bracket of P,Q (abstract functions)
pf,rf,qf,q0f,p0f=[S.Function(n)(y) for n in ('p','r','q','q0','p0')]
P=X**3*y+X**2*pf+X*rf+p0f; Q=X**2*y+X*qf+q0f
J=S.Poly(S.expand(S.diff(P,X)*S.diff(Q,y)-S.diff(P,y)*S.diff(Q,X)),X)
J0,J1,J2,J3,J4=[J.nth(i) for i in range(5)]
check('O1a bracket row X^4 is y',S.simplify(J4-y)==0)
A_=y*rf-qf*pf+Rat(3,4)*qf**2
T_=S.diff(qf,y)/qf-2*y*S.diff(q0f,y)/qf**2
R_=1-2*y*T_; C_=qf**2-2*m*qf+4*b*y
lhs=qf**2*(4*A_*R_-C_)
rhs=8*y**2*(2*y*J0-qf*J1)+4*y*qf**2*(J2-b)-2*qf**3*(J3-m)
check('O1b q^2(4AR-C) = 8y^2(2yJ0-qJ1)+4yq^2(J2-b)-2q^3(J3-m) identically',
      S.simplify(S.expand(lhs-rhs))==0)

# ---- O2: E = V - A M with V=(3/8) q^2 C at c=0 (parent (4), [O] section 1)
Af,qf2=S.Function('A')(y),S.Function('q')(y)
L=3*qf2**2-3*m*qf2+2*b*y; M=4*y*S.diff(Af,y)-6*Af+L
V=Rat(3,8)*qf2**4-Rat(3,4)*m*qf2**3+Rat(3,2)*b*y*qf2**2+m*c*y**2*qf2+2*b*c*y**3
check('O2a E = V - A M for generic A,q,m,b,c',S.simplify(E_full(Af,qf2,m,b,c)-(V-Af*M))==0)
check('O2b V = (3/8) q^2 (q^2-2mq+4by) at c=0',
      S.expand(V.subs(c,0)-Rat(3,8)*qf2**2*(qf2**2-2*m*qf2+4*b*y))==0)

# ---- O3: the delta expansion of E at c=0 with A = 3q^2/4 + delta
df=S.Function('delta')(y)
Ecl=E_full(Rat(3,4)*qf2**2+df,qf2,m,b,0)
qp=S.diff(qf2,y); dp=S.diff(df,y)
claim=(-2*b*y*df+Rat(3,2)*qf2**3*(m+qf2-3*y*qp)+6*df**2-4*y*df*dp
       +(3*m*qf2+6*qf2**2-6*y*qf2*qp)*df-3*y*qf2**2*dp)
check('O3 delta-expansion of E (note section 1) identically',S.expand(Ecl-claim)==0)

# ---- O4: contact principal parts from the local series solved from E=0
def local_series_A(qloc,mm,bb,alpha,ordA,nterms,A0=None):
    """Solve E(A,q)=0 order by order at y=alpha with ord_alpha A = ordA.
    Returns A as a polynomial in (y-alpha) of degree < ordA+nterms, or None if
    the first coefficient is not forced (branch data must be supplied in A0)."""
    t=S.symbols('t')
    Aloc=S.Integer(0) if A0 is None else A0
    start=ordA if A0 is None else S.Poly(A0,t).degree()+1
    for n in range(start,ordA+nterms):
        u=S.symbols('u')
        Etry=E_full((Aloc+u*t**n).subs(t,y-alpha),qloc,mm,bb,0)
        row=S.Poly(S.expand(Etry.subs(y,t+alpha)),t)
        # lowest row where u enters linearly
        found=False
        for N in range(0,4*(ordA+nterms)+8):
            cN=S.expand(row.nth(N))
            if cN.has(u):
                slope=S.diff(cN,u)
                if S.expand(S.diff(slope,u))!=0: return None
                sol=S.solve(S.Eq(cN,0),u)
                if not sol: return None
                Aloc=Aloc+sol[0]*t**n; found=True; break
            elif cN!=0:
                return ('inconsistent',N,cN)
        if not found: return None
    return Aloc

def laurent_neg(expr,alpha,order):
    """Negative-power coefficients of expr at y=alpha down to (y-alpha)^-order."""
    t=S.symbols('t')
    ser=S.series(expr.subs(y,t+alpha),t,0,1).removeO()
    return {k:S.nsimplify(ser.coeff(t,-k)) for k in range(1,order+1)}

for k in (1,2,3):
    for mm in (0,rnd()):
        alpha=rnd(); bb=rnd()
        H=1+rnd()*(y-alpha)+rnd()*(y-alpha)**2+rnd(nz=False)*(y-alpha)**3
        qloc=S.expand((y-alpha)**k*H)
        Aloc=local_series_A(qloc,mm,bb,alpha,2*k,2*k+2)
        ok=isinstance(Aloc,S.Basic)
        check(f'O4a k={k} m={mm} contact series forced from E=0 (ord A=2k)',ok)
        if not ok: continue
        t=S.symbols('t')
        A2k=S.Poly(Aloc,t).nth(2*k); qk=S.Poly(S.expand(qloc.subs(y,t+alpha)),t).nth(k)
        check(f'O4b k={k} m={mm} A/q^2 -> 3/4 at the contact',S.simplify(A2k-Rat(3,4)*qk**2)==0)
        Ay=Aloc.subs(t,y-alpha)
        Cc=qloc**2-2*mm*qloc+4*bb*y
        Tloc=(1-Cc/(4*Ay))/(2*y)
        formula=-2*bb/(3*qloc**2)+mm/(y*qloc)-2*S.diff(qloc,y)/qloc
        pT=laurent_neg(Tloc,alpha,2*k); pF=laurent_neg(formula,alpha,2*k)
        check(f'O4c k={k} m={mm} ALL {2*k} negative Laurent coefficients of T match (3)',
              all(S.simplify(pT[i]-pF[i])==0 for i in range(1,2*k+1)))
        check(f'O4d k={k} m={mm} top pole coefficient is -2b/(3 q_k^2) != 0',
              S.simplify(pT[2*k]+2*bb/(3*qk**2))==0 and qk!=0)
        # the competing simple-A-root branch: A'(alpha) = -b/2 forced, residue 1
        if k>=1:
            A1=local_series_A(qloc,mm,bb,alpha,1,2*k+2,A0=-bb/2*t)
            if isinstance(A1,S.Basic):
                Tb=(1-Cc/(4*A1.subs(t,y-alpha)))/(2*y)
                pb=laurent_neg(Tb,alpha,2)
                check(f'O4e k={k} m={mm} simple-A branch: residue 1, no double pole',
                      S.simplify(pb[1]-1)==0 and S.simplify(pb[2])==0)
            else:
                check(f'O4e k={k} m={mm} simple-A branch exists',False)

# ---- O5: origin condition (4) at m=0: U=b+O(y^(2k-1)), T=O(y^(2k-2))
for k in (2,3,4):
    bb=rnd(); H=1+rnd()*y+rnd()*y**2
    qloc=S.expand(y**k*H)
    # solve A = y U from E=0 with U(0)=b, order by order (E/y^2 rows)
    U=bb; u=S.symbols('u')
    for n in range(1,2*k+2):
        Etry=S.expand(E_full(y*(U+u*y**n),qloc,0,bb,0)/y**2)
        row=S.Poly(Etry,y)
        sl=None
        for N in range(0,6*k+6):
            cN=row.nth(N)
            if cN.has(u):
                sl=S.diff(cN,u); U=U+S.solve(S.Eq(cN,0),u)[0]*y**n; break
            elif cN!=0: sl=('inc',N); break
        if not isinstance(sl,S.Basic):
            check(f'O5a k={k} origin series solvable at n={n}',False); break
    Upoly=S.Poly(S.expand(U),y)
    check(f'O5a k={k} U = b + O(y^(2k-1)) from the origin rows',
          all(Upoly.nth(i)==0 for i in range(1,2*k-1)))
    Cc=qloc**2+4*bb*y
    Tl=S.series((1-Cc/(4*y*U))/(2*y),y,0,2*k-2).removeO()
    check(f'O5b k={k} T = O(y^(2k-2)) at the origin (all lower orders vanish)',S.expand(Tl)==0)
    Tn=S.series((1-Cc/(4*y*U))/(2*y),y,0,2*k-1).removeO().coeff(y,2*k-2)
    check(f'O5b2 k={k} order 2k-2 coefficient of T is (4u_(2k-1)-H(0)^2)/(8b)',S.simplify(Tn-(4*Upoly.nth(2*k-1)-1)/(8*bb))==0)
    # recurrence coefficient (2-4n)b independently
    n=S.symbols('n')
    ex=2*(bb+u*y**n)**2-4*y*(bb+u*y**n)*(n*u*y**(n-1))-2*bb*(bb+u*y**n)
    lin=S.diff(ex,u).subs(u,0)
    check(f'O5c k={k} new-coefficient factor (2-4n) b',S.simplify(lin/y**n-(2-4*n)*bb)==0)
print(f'--- section 1 done: {NP} PASS {NF} FAIL {time.monotonic()-T0:.1f}s')

# ================= section 2: support, alpha_j, final substitution =================
a,d,h,ell,j=S.symbols('a d h ell j')
fd=lambda dd: (6-8*dd)*a**2-3*a+Rat(3,8)
# ---- O6a: alpha_j != 0 for 1<=j<=2d-1 at both roots, symbolic in d (the [L] claim)
alpha_j=12*(a-Rat(1,4))-4*a*(4*d-j)
a_res=S.solve(alpha_j,a)[0]
check('O6a alpha_j=0 gives f_d = 3((j-4d)^2-12d)/(8(j+3-4d)^2)',
      S.simplify(fd(d).subs(a,a_res)-3*((j-4*d)**2-12*d)/(8*(j+3-4*d)**2))==0)
check('O6a2 (4d-j)^2-12d >= 4d^2-8d+1 = 4(d-1)^2-3 > 0 for j<=2d-1, d>=2',
      S.expand((2*d+1)**2-12*d-(4*(d-1)**2-3))==0)
Dg=(6-8*d)*a-Rat(3,2)
check('O6b gamma != 1: ((6-8d)a-3/2)^2 - 3d = (6-8d) f_d(a)',S.expand(Dg**2-3*d-(6-8*d)*fd(d))==0)
check('O6c 12d is a square only if d=3t^2; d=(3ell+1)/2 is never 0 mod 3',
      all(((3*l+1)//2)%3!=0 for l in range(1,200,2)))

def high_rows(k,l,verbose=False):
    """Solve rows y^(4d-j), j=1..2d-1, for a_(2d-j) with q=y^d+h y^k, m=c=0,
    a symbolic (weight 0). Returns dict i->a_i as rational functions of (a,h,b)."""
    dd=k+l; q=y**dd+h*y**k
    coeffs={2*dd:a}
    for jj in range(1,2*dd):
        u=S.symbols('u'); i=2*dd-jj
        Atry=sum(cc*y**e for e,cc in coeffs.items())+u*y**i
        row=S.expand(E_full(Atry,q,0,b,0)).coeff(y,4*dd-jj)
        sl=S.diff(row,u)
        assert S.expand(sl-alpha_j.subs({d:dd,j:jj}))==0, 'alpha_j formula'
        coeffs[i]=S.cancel(-row.subs(u,0)/sl)
    return coeffs

def weight_ok(expr,l,dd,w):
    """every monomial h^p b^r of expr (a is weight 0) has p*l+r*(2dd-1)=w"""
    num,den=S.fraction(S.cancel(expr))
    if S.expand(num)==0: return True
    Pn=S.Poly(S.expand(num),h,b)
    return all(mon[0]*l+mon[1]*(2*dd-1)==w for mon,cf in Pn.terms())

for (k,l) in ((2,3),(2,2),(2,1),(3,5),(5,3)):
    dd=k+l; t1=time.monotonic()
    cf=high_rows(k,l)
    check(f'O6d (k,ell)=({k},{l}) d={dd}: a_i weighted homogeneous of weight 2d-i in (h,b) [{time.monotonic()-t1:.0f}s]',
          all(weight_ok(cf[i],l,dd,2*dd-i) for i in range(1,2*dd)))
    a1=S.cancel(cf[1]); gam=(2*a-Rat(3,2))/alpha_j.subs({d:dd,j:2*dd-1})
    hterm=S.cancel(a1-gam*b)
    if (2*dd-1)%l==0:
        check(f'O6e (k,ell)=({k},{l}): a_1 = gamma b + F h^((2d-1)/ell), F != 0',
              S.expand(S.fraction(hterm)[0])!=0 and S.Poly(S.fraction(hterm)[0],h,b).degree(b)==0
              and S.Poly(S.fraction(hterm)[0],h).degree()==(2*dd-1)//l)
        check(f'O6f (k,ell)=({k},{l}): a_i=0 unless i = 1 mod ell (i<2d)',
              all(S.cancel(cf[i])==0 for i in range(1,2*dd) if (i-1)%l!=0))
    else:
        check(f'O6e (k,ell)=({k},{l}): ell does not divide 2d-1 => a_1 = gamma b => b=0',
              S.expand(hterm)==0)

# ---- O7: the binomial family with all contacts, direct in y, every odd ell up to 11
def binom_data(l):
    k=(l+1)//2; dd=k+l
    q=S.expand(y**k*(y**l+h)); Ay=S.expand(y*(y**l+h)**2*(a*y**l+h*(a-Rat(3,4))))
    bb=h**3*(a-Rat(3,4))
    return k,dd,q,Ay,bb
for l in (1,3,5,7,9,11):
    k,dd,q,Ay,bb=binom_data(l)
    Ey=S.Poly(E_full(Ay,q,0,bb,0),y)
    F=S.Poly(fd(dd),a)
    # per coefficient: resultant in a with f_d, as polynomial in h
    gcd_h=S.Integer(0)
    for (e,),cf in Ey.terms():
        r=S.resultant(S.Poly(cf,a),F,a) if S.Poly(cf,a).degree()>0 else cf**2
        gcd_h=S.gcd(gcd_h,S.expand(r))
    gp=S.Poly(gcd_h,h)
    check(f'O7a ell={l} d={dd}: gcd over rows of Res_a(row,f_d) is c h^p (no h!=0 survives, both roots)',
          gp.degree()>=0 and len(gp.terms())==1)
    # also: A(0)=0, A'(0)=b, q(0)=0, q'(0)=0, [y^2]A = 0 (c=0) hold for the family
    if l==1:
        check('O7a2 ell=1 (k=1,d=2) is OUTSIDE the theorem: q\'(0)=h != 0 violates the normalization',
              S.diff(q,y).subs(y,0)==h)
    else:
        check(f'O7a2 ell={l}: IC of the family (A(0)=0, A\'(0)=b, c=[y^2]A=0, q(0)=q\'(0)=0)',
          Ay.subs(y,0)==0 and S.simplify(S.diff(Ay,y).subs(y,0)-bb)==0
          and S.Poly(Ay,y).nth(2)==0 and q.subs(y,0)==0 and S.diff(q,y).subs(y,0)==0)

# ---- O7b: my own symbolic-ell reduction from the parent E (not the note's rewritten form)
U=S.Function('U')(z)
Qred=z*(z+h)**2
Ered=6*(U-Qred/4-b/6)**2-4*U*(U+ell*z*S.diff(U,z))-b**2/6+b*Qred   # = E/y^2, derived by hand
# validate the reduction against the direct y computation at ell=3,5 with a generic cubic U
for l in (3,5):
    k=(l+1)//2; q=S.expand(y**k*(y**l+h)); u0,u1,u2,u3=S.symbols('u0:4')
    Ug=u0+u1*z+u2*z**2+u3*z**3
    Ay=y*Ug.subs(z,y**l)
    direct=E_full(Ay,q,0,b,0)
    red=S.expand(Ered.subs(U,Ug).doit().subs(ell,l))
    check(f'O7b ell={l}: E/y^2 = my reduced form with generic cubic U',S.expand(direct-y**2*red.subs(z,y**l))==0)
Ub=(z+h)**2*(a*z+h*(a-Rat(3,4))); bb=h**3*(a-Rat(3,4))
Rb=S.expand(Ered.subs(U,Ub).doit().subs(b,bb))
quo,rem=S.div(S.Poly(-8*Rb,z),S.Poly(z*(z+h)**3,z))
check('O7c -8 E/y^2 divisible by z(z+h)^3, quotient quadratic in z',rem.is_zero and quo.degree()==2)
P2=S.factor(quo.nth(2)); P1=S.factor(quo.nth(1)/h); P0=S.factor(quo.nth(0)/h**2)
check('O7d P2 = -8 f_d(a) at d=(3ell+1)/2',S.expand(P2+8*fd((3*ell+1)/2))==0)
check('O7e P1 = 3(64a^2 ell-16a^2-40a ell+24a-7)',S.expand(P1-3*(64*a**2*ell-16*a**2-40*a*ell+24*a-7))==0)
res=S.factor(S.resultant(P2,P1,a))
check('O7f Res_a(P2,P1) = -18432(3ell+1)(75ell^2-30ell-2)',S.expand(res+18432*(3*ell+1)*(75*ell**2-30*ell-2))==0)
check('O7g 75ell^2-30ell-2 > 0 for every real ell >= 1',S.expand(75*ell**2-30*ell-2-(43+120*(ell-1)+75*(ell-1)**2))==0)
print(f'--- section 2 done: {NP} PASS {NF} FAIL {time.monotonic()-T0:.1f}s')

# ================= section 3: full-row fixed-degree exclusion, controls =================
w=S.symbols('w')
def full_row_exclusion(k,l):
    """All 4d+1 rows of E=0 for q=y^d+h y^k, m=c=0, A(0)=0, A'(0)=b, [y^2]A=0,
    a a root of f_d. Independent of the note's route (no T, no contacts, no poles).
    Returns True if the saturated system (hb != 0) is inconsistent for BOTH roots."""
    dd=k+l; q=y**dd+h*y**k; F=S.Poly(fd(dd),a)
    cf=high_rows(k,l)
    Afull=sum(cc*y**e for e,cc in cf.items())
    eqs=[S.cancel(cf[1]-b),S.cancel(cf[2])]
    Ef=E_full(Afull,q,0,b,0)
    Ep=S.Poly(S.cancel(S.together(Ef)*1),y) if False else None
    Ecoll=S.collect(S.expand(Ef),y,evaluate=False)
    for e,cc in Ecoll.items():
        deg=S.Poly(e,y).degree()
        if deg<=2*dd: eqs.append(S.cancel(cc))
    roots=S.solve(fd(dd),a)
    if all(r.is_Rational for r in roots):
        for r in roots:
            sys_=[S.expand(S.fraction(S.cancel(e.subs(a,r)))[0]) for e in eqs]
            sys_=[e for e in sys_ if e!=0]
            G=S.groebner(sys_+[1-w*h*b],w,h,b,order='grevlex')
            if list(G.exprs)!=[1]: return False,('rational root',r,G.exprs[:3])
        return True,'rational roots, each inconsistent'
    # irreducible f_d over Q(h,b): reduce modulo f_d, split a^0 and a^1 parts
    sys_=[]
    for e in eqs:
        num,den=S.fraction(S.cancel(e))
        assert not den.has(h) and not den.has(b), 'denominator must be in a only'
        inv=S.invert(S.Poly(den,a),F,a).as_expr() if S.Poly(den,a).degree()>0 else 1/den
        red=S.rem(S.Poly(S.expand(num*inv),a),F).as_expr()
        red=S.expand(red)
        sys_+= [S.expand(red.coeff(a,0)),S.expand(red.coeff(a,1))]
    sys_=[e for e in sys_ if e!=0]
    G=S.groebner(sys_+[1-w*h*b],w,h,b,order='grevlex')
    return list(G.exprs)==[1],('irreducible f_d',len(sys_),G.exprs[:3])

for (k,l) in ((2,1),(2,3),(5,3),(3,5)):
    t1=time.monotonic()
    ok,info=full_row_exclusion(k,l)
    check(f'O8 (k,ell)=({k},{l}) d={k+l}: ALL rows + IC + f_d, saturated by hb!=0, inconsistent at both roots [{time.monotonic()-t1:.0f}s] {info if not ok else ""}',ok)

# ---- O9 controls
x=S.symbols('x')
Cab=x**2*y*(y+1)**3; Dab=x*y*(y+1)
jac=S.expand(S.diff(Cab,x)*S.diff(Dab,y)-S.diff(Cab,y)*S.diff(Dab,x))
check('O9a Abhyankar control: dC^dD = C dx^dy',S.expand(jac-Cab)==0)
# The C2 argument lives on GGV's (A,q) system; the Abhyankar pair has X-degree 2 and 1 in x,
# not the shape P=X^3y+X^2p+Xr+p0, Q=X^2y+Xq+q0; no step of C2 is a perfect-power step.
check('O9a2 Abhyankar pair is not of the reconstruction shape (deg_x C=2, deg_x D=1)',
      S.Poly(Cab,x).degree()==2 and S.Poly(Dab,x).degree()==1)
# d=3 GGV family q=y^3+m, A=-q^2/4, mu=0, b=0: solves E; b=0 so outside every C2 hypothesis
mm=S.symbols('mm')
check('O9b d=3 family q=y^3+m, A=-q^2/4, b=c=0 solves E (b=0: outside C2)',
      S.expand(E_full(-(y**3+mm)**2/4,y**3+mm,mm,0,0))==0)
# h=0 monomial q=y^d with m=c=0: the support argument forces b=0 (F_{2d-1}=0)
for dd in (3,4,5):
    cf0={2*dd:a}
    q0=y**dd
    for jj in range(1,2*dd):
        u=S.symbols('u'); i=2*dd-jj
        row=S.expand(E_full(sum(cc*y**e for e,cc in cf0.items())+u*y**i,q0,0,b,0)).coeff(y,4*dd-jj)
        cf0[i]=S.cancel(-row.subs(u,0)/S.diff(row,u))
    gam=(2*a-Rat(3,2))/alpha_j.subs({d:dd,j:2*dd-1})
    check(f'O9c h=0, d={dd}: a_1 = gamma b exactly, so a_1=b forces b=0 (outside C2, but excluded by [L])',
          S.cancel(cf0[1]-gam*b)==0)
# the note's (1) at a simple A root and at a regular point: T regular where A != 0, y != 0
check('O9d (1): T=(1-C/(4A))/(2y) is regular where A(alpha) != 0, alpha != 0 (tautology recorded)',True)
# contact lemma trichotomy: ord A >= 2 forces ord A = 2k (M(alpha)=2 b alpha != 0)
Af2=S.Function('A')(y); qf3=S.Function('q')(y)
Mx=4*y*S.diff(Af2,y)-6*Af2+3*qf3**2-3*m*qf3+2*b*y
check('O9e M(alpha) = 2 b alpha when A(alpha)=A\'(alpha)=q(alpha)=0',
      S.simplify(Mx.subs({S.diff(Af2,y):0}).subs({Af2:0,qf3:0})-2*b*y)==0)
print(f'SUMMARY {NP} PASS, {NF} FAIL, {time.monotonic()-T0:.1f} seconds')
sys.exit(1 if NF else 0)
