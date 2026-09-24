# Exact assertions for the K=0 curve, parameter strata, anchor complement,
# reduced discriminant, and projective infinity data.
from sage.schemes.curves.zariski_vankampen import braid_monodromy, fundamental_group_from_braid_mon
from pathlib import Path
R.<h,v,x,y,t>=QQ[]
vK=(4*h^3+126*h)/27
p=t^4-4*h/3*t^3-2*t^2+4*h*t
q=t^6-2*h*t^5+(-3+2*h^2/3)*t^4+(v+10*h/3)*t^3+(3-4*h^2/3)*t^2-3*v*t
r=(q^2-p^3).subs({v:vK})
assert r.degree(t)==8
assert r.coefficient({t:9})==0
assert r.coefficient({t:8})==-(4*h^4-108*h^2-81)/27
assert r.coefficient({t:7})==8*h*(2*h^4-72*h^2-243)/81
u=PolynomialRing(QQ,'u').gen()
P=4*u^2-108*u-81
Q=2*u^2-72*u-243
assert P.gcd(Q)==1
# None of the four degree-drop h values lies on an excluded parameter stratum.
for E in [u,u-1,u-9,49*u-9,4*u-9,49*u-729,13*u+27,43*u-3]:
    assert P.gcd(E)==1
print('residual degrees: 8 generically; exactly 7 when 4h^4-108h^2-81=0')
print('degree-drop u=h^2 roots:',[(27+9*sqrt(10))/2,(27-9*sqrt(10))/2])
print('all four h values are admissible against h,B,A and critical-collision exclusions')
h0=QQ(1)/2; v0=QQ(127)/54
p0=p(h=h0); q0=q(h=h0,v=v0)
r0=q0^2-p0^3
expected_r0=t^2/2916*(11637*t^6-37566*t^5-14147*t^4+132426*t^3-74634*t^2-133056*t+145161)
assert r0==expected_r0
assert p0.derivative(t).gcd(q0.derivative(t))==(t-1)*(t+1)
Aminus=(8*h^3+60*h^2+66*h+9*v+36)(h=h0,v=v0)
Aplus=(8*h^3-60*h^2+66*h+9*v-36)(h=h0,v=v0)
B=(-4*h^3-18*h+9*v)(h=h0,v=v0)
assert (Aminus,Aplus,B)==(QQ(637)/6,QQ(25)/6,QQ(35)/3)
F=(p0-x).resultant(q0-y,t)
D=F.discriminant(y)
cubic=944784*x^3+4722948*x^2+12493927*x-683409
expected_D=QQ(-2251875390625)/84033783653001491872512*(48*x-23)*(3*x-1)^3*(3*x+7)^3*cubic^2
assert F.degree(x)==6 and F.degree(y)==4 and F.total_degree()==6
assert D==expected_D
save(F,'research/coord-20260924/r6-noneven-k0/F-anchor.sobj')
save(D,'research/coord-20260924/r6-noneven-k0/D-anchor.sobj')
N=(48*x-23)*(3*x-1)*(3*x+7)*cubic
assert N.degree(x)==6 and N.gcd(N.derivative(x))==1
print('anchor resultant/discriminant: exact; 2 A2 cusps, 1 fold, 3 ordinary nodes')
Axy.<x,y>=QQ[]
bm=braid_monodromy(Axy(F))[0]
save(bm,'research/coord-20260924/r6-noneven-k0/bm-x-anchor.sobj')
G=fundamental_group_from_braid_mon(bm,projective=False).simplified()
assert G.ngens()==1 and len(G.relations())==0
print('certified x-projection affine presentation:',G)
# Exact parameter-wide K=0 discriminant and all exceptional collision loci.
H=load('research/coord-20260924/r6-noneven-k0/inputs/r6-next-i2-carrier/H.sobj')
h1,v1,x1,y1,t1=H.parent().gens()
H0=H.subs({v1:(4*h1^3+126*h1)/27})
Lm=8*h1+3*x1+3; Lp=-8*h1+3*x1+3; Lf=h1^4-6*h1^2+3*x1
C=5488*h1^8*x1+39984*h1^8-147168*h1^6*x1-1029024*h1^6-35964*h1^4*x1^2+808056*h1^4*x1+6779700*h1^4+481140*h1^2*x1^2+2221992*h1^2*x1+59049*x1^3-2038284*h1^2+177147*x1^2+177147*x1+59049
scalar=-QQ(256)/27*h1^2*(h1-3)^4*(h1+3)^4
assert H0==scalar*C
assert C.degree(x1)==3 and C.coefficient({x1:3})==59049
assert C.resultant(Lm,x1)==576*(2*h1-3)*(7*h1+3)*h1^2*(7*h1+27)^2*(h1-3)^3
assert C.resultant(Lp,x1)==-576*(2*h1+3)*(7*h1-3)*h1^2*(7*h1-27)^2*(h1+3)^3
assert C.resultant(Lf,x1)==9*(h1-3)^3*(h1+3)^3*(13*h1^2+27)*(43*h1^2-3)^2
Nfull=Lm*Lp*Lf*H0
assert Nfull.degree(x1)==6
expected_disc=QQ(-21267647932558653966460912964485513216)/3*(2*h1-3)^2*(2*h1+3)^2*(7*h1-3)^2*(7*h1+3)^2*(h1-1)^6*(h1+1)^6*(7*h1-27)^7*(7*h1+27)^7*h1^34*(h1-3)^61*(h1+3)^61*(13*h1^2+27)^2*(43*h1^2-3)^4
assert Nfull.discriminant(x1)==expected_disc
print('K=0 reduced discriminant has six simple roots off the retained excluded h-set')
# Projective parametrization at t=infinity: Y is a unit; local orders are 2 and 6.
Qh.<hh>=PolynomialRing(QQ)
S.<z>=PolynomialRing(Qh)
X=z^2-QQ(4)/3*hh*z^3-2*z^4+4*hh*z^5
Y=1-2*hh*z+(-3+2*hh^2/3)*z^2+(((4*hh^3+126*hh)/27)+10*hh/3)*z^3+(3-4*hh^2/3)*z^4-3*((4*hh^3+126*hh)/27)*z^5
Z=z^6
assert Y(0)==1 and X.valuation()==2 and Z.valuation()==6
print('projective infinity audit: one preimage; multiplicity 2; finite delta 5, so pair (2,11)')
print('PASS')
