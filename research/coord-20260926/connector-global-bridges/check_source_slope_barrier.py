#!/usr/bin/env python3
"""Exact calibration for the source-delay barrier and simple-root chart transfer.

Requires SymPy. This checks identities and hostile controls, not independent
mathematical review or an exhaustive search for polynomial Keller pairs.
"""
import hashlib
import json
from pathlib import Path
import sympy as s

checks = []
def zero(expr, name):
    value = s.cancel(s.powsimp(s.expand(expr)))
    if value != 0:
        value = s.simplify(value)
    if value != 0:
        raise AssertionError(name)
    checks.append(name)

def yes(condition, name):
    if not condition:
        raise AssertionError(name)
    checks.append(name)

x,y,u,c,z,Y=s.symbols('x y u c z Y')
h,k,d,ell,m=s.symbols('h k d ell m', positive=True, integer=True)
kappa,tau=s.symbols('kappa tau', nonzero=True)
P=s.Function('P')(x,y); Q=s.Function('Q')(x,y)
J=s.diff(P,x)*s.diff(Q,y)-s.diff(P,y)*s.diff(Q,x)
Nu=h*P*s.diff(Q,y)-k*Q*s.diff(P,y)
Nz=k*Q*s.diff(P,x)-h*P*s.diff(Q,x)
zero(Nu*s.diff(P,x)+Nz*s.diff(P,y)-h*J*P,'source Euler action on P')
zero(Nu*s.diff(Q,x)+Nz*s.diff(Q,y)-k*J*Q,'source Euler action on Q')
zero(s.diff(Nu,x)+s.diff(Nz,y)-(h+k)*J,'source numerator divergence')
# Check the complete power identity using symbolic nonnegative integer powers.
lam=s.symbols('lambda')
W=Q**h-lam*P**k
zero(Q**(h-1)*Nu-(P*s.diff(W,y)-k*W*s.diff(P,y)),
     'full power identity')
L=h*k-h-k; p=d*h; qo=d*k; w=d*L+ell; D=d*h*k-w
zero(p+w-1-(h-1)*qo-(ell-1),'general source Euler y degree')
zero(w-k*p+D,'nonzero leading power coefficient sign')

# Derive the rational next-coefficient ODE before any specialization.
a=s.Function('a')(x); b=s.Function('b')(x)
f=s.Function('f')(x); F0=s.Function('F0')(x)
M,weight=s.symbols('M weight', nonzero=True)
F1=f*F0
row=a*s.diff(F1,x)-(M-1)*s.diff(a,x)*F1/2+b*s.diff(F0,x)+M*(tau-s.diff(b,x))*F0-weight*F0
row=s.expand(row/F0).subs(s.diff(F0,x),M*s.diff(a,x)*F0/(2*a))
expected=a*s.diff(f,x)+s.diff(a,x)*f/2+M*(tau-s.diff(b,x)+b*s.diff(a,x)/(2*a))-weight
zero(row-expected,'normalized next coefficient equation')
zero(h*k/(d*L+2)-s.Rational(1,1)/d-(d*h*k-(d*L+2))/(d*(d*L+2)),
     'rational ODE nonzero forcing')
A2,A1,A0,C=s.symbols('A2 A1 A0 C', nonzero=True)
aq=A2*x*x+A1*x+A0
res=2*aq*s.diff(C/x,x)+s.diff(aq,x)*C/x
zero(res-(-A1*C/x-2*A0*C/x**2),'quadratic slope infinity cancellation')
N=s.symbols('N', integer=True)
zero(2*N+2-2*(N+1),'quadratic leading infinity multiplier')

# Constant-slope shear and the equilibrium matrix.
a0=s.symbols('a0', nonzero=True); cc=s.Function('cc')(x)
Us=a0*y+b; Zs=(tau-s.diff(b,x))*y+cc
v=s.symbols('v'); Ct=cc+(s.diff(b,x)-tau)*b/a0
newZ=(Zs+s.diff(b,x)*Us/a0).subs(y,v-b/a0)
zero(newZ-(tau*v+Ct),'constant-slope polynomial source shear')
cp=s.symbols('Cprime')
zero(s.det(s.Matrix([[0,a0],[cp,tau]]))+a0*cp,'constant-slope equilibrium determinant')
# This genuine Keller control defeats dropping the partial-degree hypotheses.
Pc=x+y; Qc=x-y; jc=-2
uc=s.expand((h*Pc*s.diff(Qc,y)-k*Qc*s.diff(Pc,y))/jc)
zc=s.expand((k*Qc*s.diff(Pc,x)-h*Pc*s.diff(Qc,x))/jc)
zero(uc*s.diff(Pc,x)+zc*s.diff(Pc,y)-h*Pc,'low-slope Keller control P')
zero(uc*s.diff(Qc,x)+zc*s.diff(Qc,y)-k*Qc,'low-slope Keller control Q')
yes(s.degree(Pc,y)==s.degree(Qc,y)==1,'control fails dh,dk >=2')

# Actual coordinate Jacobian and the source, not cover, Euler component.
for qv,ev in [(1,2),(2,1),(3,1),(4,2),(3,2)]:
    nv=qv+ev; beta=u**-2+u**(-(nv+1))
    X=u**(-qv); YY=u**nv*(c-beta)
    jac=s.Matrix([[s.diff(X,u),s.diff(X,c)],[s.diff(YY,u),s.diff(YY,c)]])
    jc=s.factor(jac.det())
    zero(jc+qv*u**(ev-1),f'chart Jacobian q={qv},e={ev}')
    aa=x*x+2*x+3; bb=x*x-1; cc0=x+2
    uu=aa*y+bb
    zz=-s.diff(aa,x)*y*y/2+(tau-s.diff(bb,x))*y+cc0
    up=uu.subs({x:X,y:YY}, simultaneous=True)
    zp=zz.subs({x:X,y:YY}, simultaneous=True)
    lifted=jac.inv()*s.Matrix([up,zp])
    dhat=s.simplify(kappa*jc*lifted)
    zero(dhat[0]-kappa*u**nv*up,f'original-source first-component formula q={qv},e={ev}')
    zero(s.diff(dhat[0],u)+s.diff(dhat[1],c)-tau*kappa*jc,
         f'time-scaled divergence q={qv},e={ev}')

# Borderline cancellation: beta in the wrong character cannot be hidden in b.
# q=2,e=1,n=3, a=x^3. beta=w^2 gives an unavoidable u^-2.
first_wrong=c-u**-2
zero(u**6*(u**-2)**3*(c-u**-2)-first_wrong,'q2 pure-beta cubic slope pole')
# beta=w does cancel with b=x^2, but both outputs would then have to be
# invariant under (u,c)->(-u,-c), incompatible with constant nonzero J.
zero(u**6*(u**-2)**3*(c-u**-1)+u**3*(u**-2)**2-c,
     'borderline matched-character first-component control')
for ev in range(1,7):
    qv=2*ev
    possible=[(r,ss) for r in range(1,ev+1) for ss in range(ev+1)
              if r+ss==ev and r%qv==0 and (ss-ev)%qv==0]
    yes(not possible,f'bounded invariant-monomial calibration e={ev}')
    # The monomial Jacobian itself is possible without full deck invariance.
    zero(s.diff(u**ev,u)*s.diff(c,c)-ev*u**(ev-1),
         f'noninvariant monomial-J control e={ev}')

# General simple-root Newton support equations, with no fixed delay cutoff.
nu=m*h; mu=m*k; rr=m*L+1; DD=ell*(m*(h+k)-1)
r=s.symbols('r', positive=True)
zero(DD*r+rr-h*mu-DD*(r-1/ell),'general Newton R weight gap')
zero(nu+rr-1-(h-1)*mu,'general Newton E weight gap')
F,H,Fx,Hx=s.symbols('F H Fx Hx')
zFz=(nu*F-x*Fx)/r; zHz=(rr*H-x*Hx)/r
lhs=Fx*(ell*rr*H-zHz)-(ell*nu*F-zFz)*Hx
zero(lhs-(ell-1/r)*(rr*Fx*H-nu*F*Hx),'weighted Euler reduction for arbitrary delay')
Az,Gz,psi=s.symbols('Az Gz psi')
zero(Fx*(ell*rr*H-z*(Gz+psi*Hx))-(ell*nu*F-z*(Az+psi*Fx))*Hx
     -(Fx*(ell*rr*H-z*Gz)-(ell*nu*F-z*Az)*Hx),
     'exact E transport by any polynomial z shift')
zero(z**ell*(-z**-2)+z**(ell-2),'general chart volume exponent')

# Complete finite zero-J arrays meet every support degree and extend; they
# must not be advertised as full-J source witnesses.
a_mark=s.symbols('a_mark')
for lv in range(2,7):
    bs=s.symbols('b1:'+str(lv))
    Hsrc=(x-a_mark)*y**lv+sum(bs[i-1]*y**(lv-i) for i in range(1,lv))
    pp=Hsrc**2+1; qq=Hsrc**3+s.Rational(3,2)*Hsrc
    ww=s.expand(qq**2-pp**3)
    zero(ww+s.Rational(3,4)*Hsrc**2+1,f'complete zero-J power control ell={lv}')
    yes(s.degree(pp,y)==2*lv and s.degree(qq,y)==3*lv and s.degree(ww,y)==2*lv,
        f'complete control degree data ell={lv}')
    xx=a_mark-sum(bs[i-1]*z**i for i in range(1,lv))+Y*z**lv
    zero(Hsrc.subs({x:xx,y:1/z}, simultaneous=True)-Y,f'complete chart extension ell={lv}')
    zero(s.diff(pp,x)*s.diff(qq,y)-s.diff(pp,y)*s.diff(qq,x),
         f'zero-J hypothesis control ell={lv}')
    residue=s.residue((xx.subs(Y,0))*(-z**-2),z,0)
    zero(residue-bs[0],f'only b1 enters source residue ell={lv}')

# Nonzero constant-J exact one-form: an independent source calibration.
pp=x+y*y; qq=y+pp*pp
KK=y**3/3+2*pp**3/3
zero(pp*s.diff(qq,x)-s.diff(KK,x),'closed source form dx coefficient')
zero(pp*s.diff(qq,y)-x-s.diff(KK,y),'closed source form dy coefficient')
# Intentional sign mutation must fail before a residue conclusion is accepted.
yes(s.expand(s.diff(pp*s.diff(qq,y)+x,x)-s.diff(pp*s.diff(qq,x),y))==2,
    'sign-mutated source form rejected')

# Uniform pure cubic/quartic/quintic field reductions (source shear allowed).
aalpha=s.symbols('alpha', nonzero=True)
B0,B1,B2,B3,B4=s.symbols('B0 B1 B2 B3 B4')
for mv in (3,4,5):
    coeffs=s.symbols('B0:'+str(mv))
    bx=sum(coeffs[i]*x**i for i in range(mv))
    cx=s.Function('csource')(x)
    # The c term starts above x^m and cannot affect this coefficient.
    ff=s.Poly(s.expand(x*bx*s.diff(bx,x)-tau*x*bx-s.Rational(mv,2)*bx*bx),x)
    zero(ff.nth(mv)+tau*coeffs[-1],f'pure power kills b_(m-1), m={mv}')
    # Differentiate the actual field, rather than reusing the eliminant formula.
    ax=aalpha*x**mv
    Ux=ax*y+bx
    Zy=-s.diff(ax,x)*y*y/2+(tau-s.diff(bx,x))*y+cx
    matrix=s.Matrix([[s.diff(Ux,x),s.diff(Ux,y)],
                     [s.diff(Zy,x),s.diff(Zy,y)]])
    det_at=matrix.det().subs(y,-bx/ax)
    eliminant=aalpha*x**(mv+1)*cx+ff.as_expr()
    zero(det_at+s.diff(eliminant,x)/x-(mv+1)*eliminant/x**2,
         f'pure-power equilibrium determinant modulo F, m={mv}')
    nn=s.symbols('nn', positive=True, integer=True)
    predecessor=1+(mv-1)*(nn-1)-s.Rational(mv,2)*(nn-1)
    zero(predecessor-(1+s.Rational(mv-2,2)*(nn-1)),f'pure-power infinite-chain multiplier m={mv}')

b5=B3*x**3+B2*x*x+B1*x+B0
F5=s.Poly(s.expand(-B3**2*x**6/2+x*b5*s.diff(b5,x)-tau*x*b5-s.Rational(5,2)*b5*b5),x)
zero(F5.nth(4)+B3*(B1+tau)+B2**2/2,'quintic high coefficient 4')
zero(F5.nth(3)+2*B3*B0+B2*(2*B1+tau),'quintic high coefficient 3')
zero(F5.nth(2)+3*B2*B0+s.Rational(3,2)*B1**2+tau*B1,'quintic quadratic coefficient')
zero(F5.nth(1)+B0*(4*B1+tau),'quintic linear coefficient')
zero(F5.nth(0)+s.Rational(5,2)*B0**2,'quintic constant coefficient')
subq={B1:-tau/4,B2:3*tau**2/(8*B0),B3:-3*tau**3/(32*B0**2)}
zero(F5.nth(4).subs(subq),'quintic exceptional quadratic high row 4')
zero(F5.nth(3).subs(subq),'quintic exceptional quadratic high row 3')
zero(F5.nth(2).subs(subq)+31*tau**2/32,'quintic exceptional quadratic ratio')
yes(s.Rational(31,16)>s.Rational(1,4),'quintic forbidden positive-weight spectral ratio')
zz,vv,ww=s.symbols('zz vv ww')
normalized={B1:tau*zz,B2:tau**2*vv/B0,B3:tau**3*ww/B0**2}
zero(F5.nth(4).subs(normalized)*(-B0**2/tau**4)-(ww*(zz+1)+vv**2/2),'quintic normalized row 4')
zero(F5.nth(3).subs(normalized)*(-B0/tau**3)-(2*ww+vv*(2*zz+1)),'quintic normalized row 3')
zero(F5.nth(2).subs(normalized)*(-2/tau**2)-(6*vv+3*zz**2+2*zz),'quintic normalized linear stratum')
zero(6*((2*zz+1)*(zz+1))+(3*zz**2+2*zz)-(15*zz**2+20*zz+6),'quintic nonzero-v elimination')
yes(s.discriminant(15*zz**2+20*zz+6,zz)==40,'quintic linear-stratum roots are real')
for mv in (3,4,5):
    f2=-(s.Rational(mv-2,2)*B1**2+tau*B1)
    zero(f2.subs(B1,-tau/(mv-1))-mv*tau**2/(2*(mv-1)**2),f'linear-b positive quadratic obstruction m={mv}')

# Degree >=6 plus chart regularity gives e >= 2q; no beta coefficients were removed.
qpar,epar=s.symbols('qpar epar', positive=True, integer=True)
zero(6*qpar-2*(qpar+epar)-2*(2*qpar-epar),'global slope-to-chart barrier')
for qv in (2,3,4):
    U=s.symbols('U')
    beta0=2*U**-1+3*U**-2+U**-5
    old_y=u**(3*qv)*(c-beta0.subs(U,u**qv))
    new_y=(U**3*(c-beta0)).subs(U,u**qv)
    zero(old_y-new_y,f'equality source-field descent q={qv}')
    zero(-qv*kappa*u**(2*qv-1)/(qv*u**(qv-1))+kappa*u**qv,
         f'equality Jacobian descent q={qv}')

report={
    'status':'PASS', 'sympy':s.__version__, 'named_checks':len(checks),
    'checks':checks, 'sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    'scope':'Exact identities and explicit controls only. Universal degree barriers, Newton termination, actual-prime transfer and review remain mathematical obligations.'
}
print(json.dumps(report,indent=2))
