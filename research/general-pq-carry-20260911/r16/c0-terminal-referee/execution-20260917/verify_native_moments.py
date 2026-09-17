#!/usr/bin/env python3
from __future__ import annotations
import hashlib, json, platform, time
from pathlib import Path
import sympy as S
from native_moments import (x,y,polynomial,jac,x_primitive,native_primitive,
                           steep_residue,d1_residue,faber_basis,faber_coordinates,
                           steep_monomial_residue,descend_vertical_primitive)
count=0
start=time.monotonic()
def check(test,label):
    global count
    if not bool(test): raise AssertionError(label)
    count+=1

def zero(expr,label): check(S.cancel(S.expand(expr))==0,label)

P=x**4*y**6+x-y
check(steep_residue(1)==0,'unweighted steep residue')
check(steep_residue(P**7)==-7,'weighted steep residue')
# Independent low-order root recursion and direct antiderivative, no oracle.
z,u=S.symbols('z u')
X=1-z/S.Integer(4)-z**2/S.Integer(32)
zero(S.series(X**4+z*X-1,z,0,4).removeO(),'verified cubic root jet')
I=S.integrate((u**4-1+z*u)**7,(u,0,1))
check(S.expand(I).coeff(z,3)==S.Rational(7,4),'independent fixed endpoint beta integral')
# Arbitrary-source native primitive identity, including h(P)Q.
Q=x**3*y+y**2+2*x
for m in range(4):
    R=native_primitive(P,P**m*Q)
    F=jac(P,P**m*Q)
    zero(S.diff(R,x)-P**m*Q*S.diff(P,x),'primitive x')
    zero(S.diff(R,y)-P**m*Q*S.diff(P,y)-x_primitive(F),'primitive y')
    zero(F-P**m*jac(P,Q),'kernel-weight product identity')
# Full finite native columns as independent coefficient calibration only.
P7=S.Poly(P**7,x,y)
for i in range(7):
    for j in range(10):
        f=P7*S.Poly(jac(P,x**i*y**j),x,y)
        check(steep_residue(f.as_expr())==0,'full rectangle native mate column')
# D1: all-family identities are proved symbolically in note; range is regression.
d1=[]
for e in range(1,7):
    Pe=x+x**(e+1)*y
    q=S.expand(((1+x**e*y)**e-1)/e)
    polynomial(q)
    zero(jac(Pe,q)-Pe**e,'D1 polynomial numerator')
    check(d1_residue(Pe**(e-1),e)==S.Rational(1,e),'D1 last torsion moment')
    check(d1_residue(Pe**e,e)==0,'D1 killed torsion moment')
    R=native_primitive(Pe,q)
    zero(S.diff(R,y)-q*S.diff(Pe,y)-x_primitive(Pe**e),'D1 primitive derivative')
    d1.append({'e':e,'last_moment':str(d1_residue(Pe**(e-1),e))})
# Literal rational controls must be rejected by adapter.
for rational in [1/y,1/x,(1+x*y)/(x*y)]:
    try: polynomial(rational)
    except ValueError: check(True,'rational input rejected')
    else: raise AssertionError('rational accepted')
# Fixed legal source shear and Faber basis: no hidden coordinate-degree change.
XX,YY=S.symbols('X Y')
Phat=S.expand(P.subs({x:XX+YY,y:YY},simultaneous=True))
check(S.Poly(Phat,YY).degree()==10,'monic transport degree is total degree')
check(S.Poly(Phat,YY).LC()==1,'monic transport leading coefficient')
basis=faber_basis(Phat,15,(XX,YY))
for m,Phi in enumerate(basis):
    independent=sum(S.binomial(S.Rational(2*m,5),j)*XX**j*YY**(m-j)
                    for j in range(m+1))
    if m>=10:
        independent+=S.Rational(m,10)*XX*sum(
          S.binomial(S.Rational(2*m,5)-4,j)*XX**j*YY**(m-10-j)
          for j in range(m-9))
    zero(Phi-independent,'independent Faber binomial oracle')
    bracket=S.expand(S.diff(Phat,XX)*S.diff(Phi,YY)-S.diff(Phat,YY)*S.diff(Phi,XX))
    check(bracket==0 or S.Poly(bracket,YY).degree()<=8,'all-m Faber commutator bound calibration')
    native=Phi.subs({XX:x-y,YY:y},simultaneous=True).expand()
    check(steep_residue((P7*S.Poly(jac(P,native),x,y)).as_expr())==0,
          'transported Faber mate column')
# Exact high-channel equivalence: remainder y-gap iff specified scalar channels vanish.
D=basis[5]
B=S.expand(basis[15]-D**3)
check(S.Poly(B,YY).degree()<=9,'Faber root/mate tail bound E-g-1')
for m in [11,12,13,14]:
    check(S.Poly(B+basis[m],YY).degree()==m,'unremoved high resonance remains')
# Faber-coordinate API retains genuine nonconstant coefficients off-shell.
cb=faber_basis(x+y**3,6)
cs=faber_coordinates(y+(x+y**3)**2,cb)
check(cs==[0,1,0,0,0,0,1],'actual Keller scalar reconstruction')
cs=faber_coordinates(x*y,cb)
check(cs[1]==x,'off-shell nonscalar coefficient retained')
# Constructive denominator descent, including repeated denominator factors.
P0=x+y**3
Q0=y**2+x
F0=jac(P0,Q0)
roots=[S.Integer(1),S.Integer(1),S.Integer(-2)]
b=S.prod(P0-c for c in roots)
rat=Q0+1/(P0-1)**2+2/(P0+2)
num=S.cancel(b*rat)
Qrec,rhorec=descend_vertical_primitive(P0,num,roots,F0)
zero(jac(P0,Qrec)-F0,'reconstructed polynomial primitive')
zero(rat-Qrec-rhorec,'rational decomposition identity')
zero(jac(P0,S.cancel(rhorec*b))-rhorec*jac(P0,b),'invariant correction after denominator clearing')
# Noncoordinate all-integral-fibre pencil: no Keller/submersion hypothesis used.
Pe=x**2+y**3
Qrec,rhorec=descend_vertical_primitive(Pe,(Pe-1)**2*y+1,[S.S.One,S.S.One],2*x)
zero(Qrec-y,'noncoordinate integral-fibre polynomial descent')
zero(rhorec-1/(Pe-1)**2,'noncoordinate integral-fibre invariant correction')
# Reducible-fibre control fails the scalar remainder guard rather than being divided.
for e in range(1,5):
    Pe=x+x**(e+1)*y
    numerator=S.expand(((1+x**e*y)**e-1)/e)
    try: descend_vertical_primitive(Pe,numerator,[S.S.Zero],Pe**(e-1))
    except ValueError: check(True,'D1 fibre guard rejects cancellation')
    else: raise AssertionError('reducible-fibre cancellation accepted')

# Actual Keller control rejects transferring a y-degree approximate-root bound to total degree.
H=x+y**2; Pa=H**3+y; Qa=H
Da=y**3+S.Rational(3,2)*x*y; Rema=S.expand(Pa-Da**2)
zero(jac(Pa,Qa)+1,'Keller approximate-root control')
check(S.Poly(Rema,y).degree()==2,'approximate-root y remainder')
check(S.Poly(Rema,x,y).total_degree()==4,'not the claimed total-degree bound')
# Abstract moving-endpoint differentiation identity: positive power kills endpoint,
# but the Pdot term is explicitly retained; m=0 does not kill endpoint.
Pc,Pdot,cdot,F,Fdot=S.symbols('Pc Pdot cdot F Fdot')
for m in range(1,8):
    eps=S.Symbol('epsilon')
    derivative=S.diff((Pc+eps*(Pdot-cdot))**m*(F+eps*Fdot),eps).subs(eps,0)
    zero(derivative-m*Pc**(m-1)*(Pdot-cdot)*F-Pc**m*Fdot,'moving-P integrand')
    check((Pc**m*F).subs(Pc,0)==0,'zero moving endpoint for m>0')
check((Pc**0*F).subs(Pc,0)==F,'endpoint survives at m=0')
# Elliptic blind control: all fibre-place residues vanish (proof uses one point infinity),
# while evaluation at origin excludes the constant from the image.
E=x**2+y**3
for i in range(5):
    for j in range(5):
        check(jac(E,x**i*y**j).subs({x:0,y:0})==0,'critical evaluation annihilator')
# A polynomial automorphism and all four identities remain separate checks.
AA=x-y**3; BB=y
PP=x+y**3; QQ=y
zero(AA.subs({x:PP,y:QQ},simultaneous=True)-x,'left inverse A')
zero(BB.subs({x:PP,y:QQ},simultaneous=True)-y,'left inverse B')
zero(PP.subs({x:AA,y:BB},simultaneous=True)-x,'right inverse P')
zero(QQ.subs({x:AA,y:BB},simultaneous=True)-y,'right inverse Q')
result={'status':'PASS','evidence':'EXACT-COMPUTATION','assertions':count,
        'steep_moment':{'Lambda_1':0,'Lambda_P7':-7,'native_columns':70,'faber_columns':16},
        'd1_moments':d1,'python':platform.python_version(),'sympy':S.__version__,
        'seconds':round(time.monotonic()-start,3),'terminal_verdict':'OPEN',
        'scope':'regression for all-index written proofs; not independent review or repository gate',
        'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'library_sha256':hashlib.sha256(Path(__file__).with_name('native_moments.py').read_bytes()).hexdigest()}
print(json.dumps(result,indent=2))
