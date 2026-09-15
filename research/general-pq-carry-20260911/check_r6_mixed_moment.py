#!/usr/bin/env python3
"""Exact controls for R6-1. No Groebner bases or degree extrapolation.
Predictions: the displayed full-residual syzygy; contact pole order 4e;
zero rational homogeneous kernel (proved in the note, not by finite tests).
"""
import time
import sympy as s

START = time.perf_counter()
COUNT = 0
y, x = s.symbols('y x')

def check(label, condition):
    global COUNT
    if not bool(condition):
        raise AssertionError(label)
    COUNT += 1

def zero(label, expr):
    check(label, s.cancel(expr) == 0)

def square(q, A, m, b):
    B = m*q/4-b*y/6
    return s.expand(6*(A-q*q/4+B)**2-4*y*A*s.diff(A,y)-6*B**2+b*y*q*q)

A, Ap, q, m, b, T = s.symbols('A Ap q m b T')
B = m*q/4-b*y/6
E = s.expand(6*(A-q*q/4+B)**2-4*y*A*Ap-6*B**2+b*y*q*q)
R = 1-2*y*T
K = q*q-2*m*q+4*b*y-4*A*R
FT = Ap-6*y*T*T*A-b*(1+3*y*T)+s.Rational(3,2)*m*q*T
zero('independent-jet full-residual syzygy', E+4*A*y*FT-(s.Rational(3,8)*q*q+s.Rational(3,2)*A*(R-2))*K)
for mm in [0, 2]:
    qq = y**3+mm
    zero('b=0 homogeneous d=3 m='+str(mm), square(qq,-qq**2/4,mm,0))
d, a = s.symbols('d a')
th = s.Rational(1,2)-1/(8*a)
fd = (6-8*d)*a*a-3*a+s.Rational(3,8)
zero('both leading roots', th*th-d/3-fd/(24*a*a))
zero('positive homogeneous leading root', square(y**3,y**6/12,0,0))
check('divisibility-only control is not a solution', square(y**3,y**6,0,0) != 0)
alpha, tau, z = s.symbols('alpha tau z', nonzero=True)
for e in range(1,5):
    zero('contact top pole '+str(e), s.expand(6*(alpha+z)*(tau/z**(2*e))**2*z**(4*e)).subs(z,0)-6*alpha*tau*tau)

def bracket(F,G):
    return s.expand(s.diff(F,x)*s.diff(G,y)-s.diff(F,y)*s.diff(G,x))
C = x*x*y*(y+1)**3
D = x*y*(y+1)
zero('Abhyankar control', bracket(C,D)-C)
P = x+y**16
Q = y+P**2
zero('triangular automorphism control', bracket(P,Q)-1)
zero('Jacobian-zero composition', bracket(P,P**3))

# Theorem 2: identities valid for both leading roots, without a reality assumption.
beta, theta, tt, rr, zz, t2 = s.symbols('beta theta tt rr zz t2')
HP = (y-1)**2*(y-beta)
DP = s.expand(HP-2*theta*y**3)
UP = (theta+1)*y+(theta-1)*beta
relation = theta*beta**2-(beta-1)**2
NP = s.expand((y-1)**2-2*(y-1)*(y-beta)+UP*(y-beta))
zero('universal numerator with exact relation', NP-theta*y**2+relation)
disc = s.discriminant(DP,y)
zero('generic discriminant', disc+4*theta*(2*beta**3+27*beta**2*theta-6*beta**2+6*beta-2))
zero('discriminant on residue locus', disc.subs(theta,(beta-1)**2/beta**2)+4*(beta-1)**4*(2*beta+25)/beta**2)
check('exceptional d not an integer', s.Rational(1594323,390625).q != 1)
zero('contact leading coefficient', (UP.subs(y,1)-theta/(1-beta)).subs(theta,(beta-1)**2/beta**2))
jetcong=s.expand(3*(1+zz)*(tt+rr*zz/2)**2*(t2+(theta+1)*zz)
                    -3*tt**2*t2*(1+zz)-3*(t2*rr+(theta+1)*tt)*(tt*zz+rr*zz**2/2))
zero('universal contact congruence constant',jetcong.coeff(zz,0))
zero('universal contact congruence linear',jetcong.coeff(zz,1))
eta = s.symbols('eta')
zero('m=0 exact origin coefficient', (-theta/beta+eta**2/(5*b)).subs(eta**2,5*b*theta/beta))


def crt_control(m_zero):
    """An exact char-zero stage-(9) point, not a full GGV solution.
    The root discriminant is certified by a good prime only AFTER all
    defining congruences and the nonzero E value are checked in char zero.
    """
    if m_zero:
        degree=243; th=s.Integer(9); be=s.Rational(1,4)
        bb=s.Rational(17,16); mm=s.Integer(0)
        field=s.QQ.algebraic_field(s.sqrt(85),s.sqrt(-34))
        t=s.sqrt(-34)/24; r=-s.Rational(5,6)*t
        et=3*s.sqrt(85)/2; delta=3
        vexpr=17*y**2+s.Rational(9,4)*y-s.Rational(3,4)
        origin=et*y**2; prime=167
        generator_image=s.sqrt_mod(85,prime)+s.sqrt_mod(-34,prime)
    else:
        degree=48; th=s.Integer(4); be=s.Integer(-1)
        bb=s.Integer(-2); mm=2*s.sqrt(-10)/7
        field=s.QQ.algebraic_field(s.sqrt(6),s.sqrt(-10))
        t=s.sqrt(6)/3; r=mm/2-s.Rational(5,2)*t; delta=2
        vexpr=7*y**2+s.Rational(3,7)
        origin=mm; prime=241; generator_image=27+58
    poly=lambda e:s.Poly(e,y,domain=field)
    pp=poly((y-1)**2*(y-be)); dp=pp-poly(2*th*y**3)
    vv=poly(vexpr)
    check('square root in D algebra '+str(degree),
          (vv*vv-poly(mm**2)+poly(4*bb*y)).rem(dp).is_zero)
    mods=[poly(y**delta),poly((y-1)**3),poly(y-be),dp]
    remainders=[poly(origin),poly(t*(y-1)+r*(y-1)**2/2),poly(0),poly(mm)+vv]
    modulus=poly(1)
    for md in mods:
        modulus*=md
    qs=poly(0)
    for md, value in zip(mods,remainders):
        cofactor=modulus.exquo(md)
        qs+=value*cofactor*cofactor.invert(md)
    qs=qs.rem(modulus)
    qp=qs+modulus*poly(y**(degree-modulus.degree())/(1-2*th))
    for idx,(md,value) in enumerate(zip(mods,remainders)):
        check('CRT '+str(degree)+' congruence '+str(idx),(qp-value).rem(md).is_zero)
    check('monic degree '+str(degree),qp.degree()==degree and qp.LC()==1)
    cp=qp*qp-qp.mul_ground(2*mm)+poly(4*bb*y)
    check('polynomiality '+str(degree),cp.rem(dp).is_zero)
    aa=(cp.exquo(dp)*pp).mul_ground(s.Rational(1,4))
    check('A degree '+str(degree),aa.degree()==2*degree)
    check('A leading root '+str(degree),aa.LC()==1/(4*(1-2*th)))
    zero('theta-degree '+str(degree),3*th*th-degree)
    zero('A constant '+str(degree),aa.eval(0)+mm**2/4)
    zero('A linear '+str(degree),aa.diff().eval(0)-bb)
    zero('A quadratic '+str(degree),aa.nth(2))
    zero('q marked derivative '+str(degree),qp.diff().eval(0))
    zero('contact derivative '+str(degree),qp.diff().eval(1)-t)
    zero('contact second derivative '+str(degree),qp.diff().diff().eval(1)-r)
    zero('simple-A slope '+str(degree),aa.diff().eval(be)+bb/2)
    zero('contact leading ratio '+str(degree),aa.diff().diff().eval(1)/2-3*t*t/4)
    up=poly((th+1)*y+(th-1)*be)
    vh=qp.exquo(poly(y-1))
    congr=(poly(3*y)*vh*vh*up+poly(2*bb*y)-qp.mul_ground(3*mm)).rem(poly((y-1)**2))
    check('literal (9) U congruence '+str(degree),congr.is_zero)
    if m_zero:
        zero('exact source coefficient '+str(degree),-th/be+et*et/(5*bb))
        zero('exact A origin source '+str(degree),aa.nth(4)+3*et*et/20)
    # Independent evaluation of the original square, using field arithmetic.
    qv=field.from_sympy(qp.eval(2)); av=field.from_sympy(aa.eval(2))
    ap=field.from_sympy(aa.diff().eval(2)); mv=field.from_sympy(mm)
    bv=field.from_sympy(bb); yv=field(2)
    B=mv*qv/field(4)-bv*yv/field(6)
    ev=field(6)*(av-qv*qv/field(4)+B)**2-field(4)*yv*av*ap-field(6)*B*B+bv*yv*qv*qv
    check('full E(2) is NONZERO '+str(degree),ev!=field.zero)
    # Every rational denominator below must be invertible; no unchecked modular lift.
    minpoly=field.ext.minpoly
    zero_value=0
    for c in minpoly.all_coeffs():
        zero_value=(zero_value*generator_image+int(c))%prime
    check('field homomorphism '+str(degree),zero_value==0)
    def reduction(coefficient):
        val=0
        for rat in coefficient.to_list():
            den=int(rat.denominator)
            if den%prime==0:
                raise AssertionError('bad prime denominator')
            val=(val*generator_image+int(rat.numerator)*pow(den,-1,prime))%prime
        return val
    nonzero_part=qp.exquo(poly(y**2)) if m_zero else qp
    reduced=s.Poly.from_list([reduction(c) for c in nonzero_part.rep.to_list()],y,modulus=prime)
    check('degree retained mod p '+str(degree),reduced.degree()==nonzero_part.degree())
    check('squarefree good-prime certificate '+str(degree),s.gcd(reduced,reduced.diff()).degree()==0)
    print('CRT control d='+str(degree)+': exact (9), polynomial A, E(2)!=0; squarefree mod '+str(prime))

crt_control(False)
crt_control(True)

check('runtime under 60 seconds', time.perf_counter()-START < 60)
print(f'{COUNT} PASS, 0 FAIL; {time.perf_counter()-START:.3f} seconds')
