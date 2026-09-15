#!/usr/bin/env python3
"""R6-1 full-system continuation: exact identities, no Groebner bases.
All-degree claims have the accompanying hand proofs. Finite tests below
are hostile regressions, never degree extrapolation.
"""
import time
import sympy as s
START=time.perf_counter()
COUNT=0
y=s.symbols('y')
def check(label, condition):
    global COUNT
    if not bool(condition):
        raise AssertionError(label)
    COUNT+=1

def zero(label, expr):
    check(label, s.cancel(expr)==0)

# Derive the square and differentiated syzygies with independent jets.
aq, aap, qq, qqp, mm, bb, tt, ttp = s.symbols('aq aap qq qqp mm bb tt ttp')
r = 1-2*y*tt
rp = -2*tt-2*y*ttp
jt = 2*y*ttp+tt+2*y*tt**2
bt = rp+6*y*r*tt**2
ct = rp+3*r*tt
kt = qq**2-2*mm*qq+4*bb*y-4*aq*r
ktp = 2*(qq-mm)*qqp+4*bb-4*aap*r-4*aq*rp
ft = aap-6*y*tt**2*aq-bb*(1+3*y*tt)+s.Rational(3,2)*mm*qq*tt
baux=mm*qq/4-bb*y/6
equation=6*(aq-qq**2/4+baux)**2-4*y*aq*aap-6*baux**2+bb*y*qq**2
zero('original square syzygy', equation+4*aq*y*ft-(s.Rational(3,8)*qq**2+s.Rational(3,2)*aq*(r-2))*kt)
lhs = 2*r*(qq-mm)*qqp-qq**2*bt+2*mm*qq*ct+4*bb*y*jt
zero('full differentiated syzygy', lhs-r*ktp+kt*bt-4*r*r*ft)
zz, zzp = s.symbols('zz zzp')
kcal = -rp+6*y*r*tt**2-6*r*tt
zero('q-m factor identity', lhs.subs({qq:zz+mm,qqp:zzp})
     -(zz*(2*r*zzp-bt*zz+6*mm*r*r*tt)-mm*mm*kcal+4*bb*y*jt))
pp, ppp, nn, nnp = s.symbols('pp ppp nn nnp')
dp = pp-2*y*nn
dpp = ppp-2*nn-2*y*nnp
wp = 2*y*(nnp*pp-nn*ppp)+nn*pp+2*y*nn*nn
bn = (dpp*pp-dp*ppp)*pp+6*y*dp*nn*nn
hn = mm*mm*(-(dpp*pp-dp*ppp)*pp+6*y*dp*nn*nn-6*dp*nn*pp)-4*bb*y*wp*pp
sub_t = {tt:nn/pp, ttp:(nnp*pp-nn*ppp)/pp**2}
zero('J numerator from definition', jt.subs(sub_t)-wp/pp**2)
zero('B numerator from definition', bt.subs(sub_t)-bn/pp**3)
zero('H numerator from definition', (mm**2*kcal-4*bb*y*jt).subs(sub_t)-hn/pp**3)
zero('H value at arbitrary P root', hn.subs(pp,0)+12*mm**2*y**2*nn**3)
# This test does not assume a low origin jet is nonzero.
for origin_order in [2,3,5]:
    nz=y**2*(1+y); pz=1+y+y**2; dz=pz-2*y*nz
    zeta=y**origin_order*(2+y)
    bz=(s.diff(dz,y)*pz-dz*s.diff(pz,y))*pz+6*y*dz*nz**2
    inside=2*dz*pz**2*s.diff(zeta,y)-bz*zeta+6*mm*dz**2*nz
    zero('extra marked y factor '+str(origin_order),inside.subs(y,0))
# Noncontact coefficients are obtained from (10), not assigned to J_T.
eps, al, cf, c0, c1, b0 = s.symbols('eps al cf c0 c1 b0',nonzero=True)
for multiplicity in range(1,5):
    qloc=cf*eps**multiplicity
    for simple in [False,True]:
        tloc=1/eps+c0+c1*eps if simple else c0+c1*eps
        rloc=1-2*(al+eps)*tloc
        bloc=s.diff(rloc,eps)+6*(al+eps)*rloc*tloc**2
        necessary=(qloc**2*bloc-2*rloc*qloc*s.diff(qloc,eps))/(4*b0*(al+eps))
        order=2*multiplicity-3 if simple else 2*multiplicity-1
        scaled=s.cancel(necessary*eps**(-order))
        expected=-3*al*cf**2/b0 if simple else -multiplicity*(1-2*al*c0)*cf**2/(2*b0*al)
        zero('noncontact leading coefficient '+str((multiplicity,simple)),scaled.subs(eps,0)-expected)
        if simple:
            jloc=2*(al+eps)*s.diff(tloc,eps)+tloc+2*(al+eps)*tloc**2
            zero('simple-pole double cancellation '+str(multiplicity),s.cancel(eps**2*jloc).subs(eps,0))
ell, th, rho = s.symbols('ell th rho')
zero('J leading infinity coefficient', (-2*th+th+2*th**2)-th*(2*th-1))
zero('origin multiplier for arbitrary rho', (2*rho+1).subs(rho,2*ell-2)-(4*ell-3))
hh,jj,kk,ss,uu=s.symbols('hh jj kk ss uu')
zero('m=0 budget rearrangement', (4*hh+ss-1-(2*kk-2+2*jj-uu-ss))
     -(6*hh+uu+2*ss+1-2*(kk+hh+jj)))
for lp in [3,4,7]:
    pz=y**lp+1; nz=th*y**(lp-1)+y**2
    dz=pz-2*y*nz
    wz=2*y*(s.diff(nz,y)*pz-nz*s.diff(pz,y))+nz*pz+2*y*nz*nz
    if lp==3:
        nz=th*y**2; dz=pz-2*y*nz
        wz=2*y*(s.diff(nz,y)*pz-nz*s.diff(pz,y))+nz*pz+2*y*nz*nz
    hz=s.expand(mm**2*(-(s.diff(dz,y)*pz-dz*s.diff(pz,y))*pz+6*y*dz*nz**2-6*dz*nz*pz)-4*bb*y*wz*pz)
    zero('H exact top coefficient '+str(lp),hz.coeff(y,3*lp)+4*bb*th*(2*th-1))

check('runtime under 60 seconds',time.perf_counter()-START<60)
print(f'{COUNT} PASS, 0 FAIL; {time.perf_counter()-START:.3f} seconds')
