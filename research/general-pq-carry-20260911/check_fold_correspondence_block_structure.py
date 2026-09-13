#!/usr/bin/env python3
"""Exact behavioral oracles for bounded lane LB; no repository writes.

Predictions and universal proofs are recorded in candidate.md BEFORE execution.
SymPy verifies identities and finite controls; it does not certify JC2 or
realizability of a group/budget witness by an original polynomial Keller map.
"""
import itertools
import math
import sympy as s
from sympy.combinatorics import Permutation, PermutationGroup

r,w,x,y,c,X,t,u,v,z=s.symbols('r w x y c X t u v z')
c=s.Symbol('c', nonzero=True)
checks=0

def eq(a,b=0,label='identity'):
    global checks
    d=s.cancel(s.expand(a-b))
    if d != 0:
        raise AssertionError(f'{label}: {s.factor(d)}')
    checks+=1

def yes(value,label):
    global checks
    if not value:
        raise AssertionError(label)
    checks+=1

def jac(a,b,a0=r,b0=w):
    return s.expand(s.diff(a,a0)*s.diff(b,b0)-s.diff(a,b0)*s.diff(b,a0))

def chart(a):
    return s.expand(a.subs({x:w*w*(c+r*w), y:1/w}, simultaneous=True))

def original(a):
    return s.expand(a.subs({r:x*y**3-c*y,w:1/y}, simultaneous=True))

def ispoly(a,variables):
    try:
        s.Poly(s.cancel(a),*variables)
        return True
    except s.PolynomialError:
        return False

def source_slices(a):
    out={}
    for (aa,bb),coef in s.Poly(s.expand(a),x,y).terms():
        h=bb-2*aa
        out[h]=out.get(h,0)+coef*X**aa
    return {h:s.expand(q) for h,q in out.items()}

def source_descends(a):
    return all(s.rem(q,(X-c)**h,X)==0 for h,q in source_slices(a).items() if h>0)

def chart_descends(a,c0=c):
    out={}
    for (aa,bb),coef in s.Poly(s.expand(a),r,w).terms():
        h=bb-aa
        if h>0:
            out[h]=out.get(h,0)+coef*t**aa
    return all(s.rem(q,(t+c0)**((h+1)//2),t)==0 for h,q in out.items())

print('Predictions P3, P8: complete slice criterion and coordinate Jacobians')
rxy=x*y**3-c*y
Xxy=x*y**2
eq(chart(rxy),r,'r inverse')
eq(chart(Xxy),c+r*w,'X inverse')
eq(jac(w*w*(c+r*w),1/w),-w,'chart/source Jacobian')
eq(jac(rxy,Xxy,x,y),-(Xxy-c)*y*y,'r,X/source Jacobian')
eq(jac(X*r**-2*(X-c)**2,r/(X-c),r,X),-(X-c)/r**2,'source in r,X')
ss=s.Symbol('ss')
eq(jac(X*ss**2*(X-c)**2,1/(ss*(X-c)),ss,X),X-c,'source in s,X')
# Independent direct substitution versus the divisibility criterion, including
# failures, zero polynomial and cancellations within a slice.
for aa in range(5):
    for bb in range(13):
        a=x**aa*y**bb
        yes(source_descends(a)==ispoly(chart(a),(r,w)),f'monomial slice {aa},{bb}')
for a in [s.Integer(0),rxy,rxy**4+2*x*y+rxy*x*y**2,x*(rxy+1)**2+y*(Xxy-c)**3,
          y*(Xxy-c)+2*y**3*(Xxy-c)**3,y*(Xxy-c)+y**2*(Xxy-c)]:
    yes(source_descends(a)==ispoly(chart(a),(r,w)),'cancellation/zero source slice')
# Symbolic p=4 pure-edge family retains every positive and negative slice.
p=4
fpositive=r**p
pnegative=0
for h in range(p):
    for j in range(p-h):
        a=s.Symbol(f'a_{h}_{j}')
        fpositive+=a*r**h*X**j
for k in range(1,2*p-1):
    for j in range((k+1)//2,p):
        a=s.Symbol(f'b_{k}_{j}')
        pnegative+=a*y**(-k)*X**j
p_original=s.expand(fpositive.subs({r:rxy,X:Xxy},simultaneous=True)+pnegative.subs(X,Xxy))
yes(ispoly(p_original,(x,y)),'complete symbolic family original polynomial')
yes(source_descends(p_original),'symbolic slice test')
p_chart=chart(p_original)
yes(ispoly(p_chart,(r,w)),'symbolic chart polynomial')
yes(chart_descends(p_chart),'independent diagonal chart descent')
eq(s.Poly(p_original,x).coeff_monomial(x**p),y**(3*p),'pure x edge')
yes(s.degree(p_original,y)<=3*p,'rectangle')
yes(s.Poly(fpositive,r,X).total_degree()==p,'positive total degree')
eq(p_chart.subs(w,0),fpositive.subs(X,c),'boundary evaluation')
# A-membership differs from regularity on the chart.
yes(not chart_descends(w),'w does not descend')
eq(original(w),1/y,'explicit w pole')

print('Predictions P4: exact arbitrary-cusp map and finite descent approximants')
al=s.Symbol('alpha',nonzero=True)
coeff=s.symbols('d0:3')
delta=r**4+coeff[2]*r**2+coeff[1]*r+coeff[0]
p,q=5,6
f=p*s.integrate(delta,r)
g=q*s.integrate(r*delta,r)
F=f+al*w
G=g+al*s.Rational(q,p)*r*w
kap=al**2*s.Rational(q,p)
eq(jac(F,G),-kap*w,'arbitrary centered delta, complete determinant')
eq(s.Poly(s.gcd(s.diff(f,r),s.diff(g,r)),r).monic().as_expr(),delta,'derivative gcd')
L=al/p
U=s.diff(f,r)/delta
V=s.diff(g,r)/delta
S=s.cancel(s.diff(U,r)*V-U*s.diff(V,r))
eq(kap+L**2*S,0,'all-multiplicity cusp congruence')
yes(not chart_descends(F),'exact cusp fails global descent')
for h in (1,2,4):
    Fh=r**(h+1)+al*w
    Gh=r**(h+2)+al*s.Rational(h+2,h+1)*r*w
    eq(jac(Fh,Gh),-al**2*s.Rational(h+2,h+1)*w,'repeated cusp exact determinant')
    eq(Gh.subs(w,-r**(h+1)/al),-r**(h+2)/(h+1),'local fiber length h+2')
# At r=0 the second first-row component is zero; interchange retains opposite.
eq(s.diff(F,w).subs(r,0),al,'nonzero first component')
eq(s.diff(G,w).subs(r,0),0,'zero first component stratum')
eq(jac(G,-F),jac(F,G),'target interchange')
for N in range(4):
    D=N+2
    p,q=D+1,D+2
    aN=(-1)**N/c**(N+1)
    SN=w*(c+r*w)/c*sum((-r*w/c)**j for j in range(N+1))
    eq(SN,w+aN*r**(N+1)*w**(N+2),'finite approximant closed form')
    yes(chart_descends(s.expand(SN)),'approximant in A')
    yes(ispoly(original(s.expand(SN)),(x,y)),'approximant original polynomial')
    FN=r**p+al*SN
    GN=r**q+al*s.Rational(q,p)*r*SN
    kap=al**2*s.Rational(q,p)
    residual=-kap*(w+(N+3)*aN*r**(N+1)*w**(N+2)
                        +(N+2)*aN**2*r**(2*N+2)*w**(2*N+3))
    eq(jac(FN,GN),-kap*SN*s.diff(SN,w),'arbitrary finite approximant chain rule')
    eq(jac(FN,GN),residual,'exact first finite-approximant defect')
    for row in range(N+2):
        eq(s.expand(jac(FN,GN)+kap*w).coeff(w,row),0,'promised row agreement')
    yes(s.expand(jac(FN,GN)+kap*w).coeff(w,N+2)!=0,'first defect retained')
    for C,degree in ((FN,p),(GN,q)):
        C=s.expand(C)
        for row in range(1,s.degree(C,w)+1):
            rowpoly=C.coeff(w,row)
            yes(rowpoly==0 or s.degree(rowpoly,r)<=degree-2,'depressed row bound')
        Corig=original(C)
        yes(ispoly(Corig,(x,y)),'finite approximant complete descent')
        yes(s.degree(Corig,x)<=degree and s.degree(Corig,y)<=3*degree,'finite approximant rectangle')

print('Predictions P2, P9: ordinary cusp correspondence and field obstruction')
F=r*r+w
G=r**3+s.Rational(3,2)*r*w
wt=F-t*t
res=s.expand(G.subs({r:t,w:wt},simultaneous=True)-G)
partner=t*t+r*t-2*r*r-3*w
eq(res,-s.Rational(1,2)*(t-r)*partner,'residual correspondence equation')
eq(jac(F,G),-s.Rational(3,2)*w,'ordinary cusp Jacobian')
eq(s.discriminant(partner,t),9*r*r+12*w,'partner irreducibility discriminant')
# This discriminant is a degree-one polynomial in w, so is not a rational square.
yes(s.degree(s.discriminant(partner,t),w)==1,'irreducibility certificate')
sum_r=-r
prod_r=-2*r*r-3*w
eq(-sum_r,r,'recover r from partner sum')
eq(-(prod_r+2*sum_r**2)/3,w,'recover w from partner coefficients')

print('Prediction P11: exact poles after removing a noncritical divisor')
# Use the quotient algebra of the two partner roots; a_i=1/(w_i-1).
h=s.expand(F-t*t-1)
a=s.rem(h,partner,t)  # equals r*t-r^2-2w-1
normh=s.resultant(partner,h,t)
traceh=s.expand(a.coeff(t,1)*(-r)+2*a.coeff(t,0))
trace_inverse=s.cancel(traceh/normh)
prod_inverse=1/normh
eq(normh,3*r*r*(w+1)+(2*w+1)**2,'partner denominator norm')
# Verify at the retained point (sqrt(3),-2), target (1,0).
pt={r:s.sqrt(3),w:-2}
eq(F.subs(pt),1,'pole-control target F')
eq(G.subs(pt),0,'pole-control target G')
yes(jac(F,G).subs(pt)!=0,'retained point etale')
eq(normh.subs(pt),0,'partner reaches deleted divisor')
yes(traceh.subs(pt)!=0,'trace pole has no numerator cancellation')
yes(s.cancel(normh.subs(w,0))!=0,'generic fold regularity')
# The denominator has a smooth zero and nonzero numerator at the retained point.
yes(s.diff(normh,w).subs(pt)!=0,'smooth pole divisor at retained point')
eq(s.gcd(s.Poly(normh,r,w),s.Poly(traceh,r,w)).as_expr(),1,'no global pole cancellation')

print('Prediction P10: finite noncoprime S5 cusp control and all-sheet traces')
zz=w+r*r
UU=s.expand(zz**2+r)
VV=s.expand(-zz**5/5+s.Rational(2,3)*UU*zz**3+zz**2/2-UU**2*zz)
eq(jac(UU,zz),1,'polynomial coordinate automorphism')
eq((u-z*z).subs({u:UU,z:zz},simultaneous=True),r,'r inverse in U,z')
eq((z-(u-z*z)**2).subs({u:UU,z:zz},simultaneous=True),w,'w inverse in U,z')
eq(jac(UU,VV),w,'noncoprime full chart determinant')
f=s.expand(UU.subs(w,0)); g=s.expand(VV.subs(w,0))
eq(f,r**4+r,'noncoprime boundary f')
eq(g,-s.Rational(8,15)*r**10-s.Rational(4,3)*r**7-r**4/2,'noncoprime boundary g')
eq(s.gcd(s.Poly(s.diff(f,r),r),s.Poly(s.diff(g,r),r)).monic().as_expr(),r**3+s.Rational(1,4),'three simple cusps')
yes(s.gcd(4,10)==2 and 10%4!=0,'noncoprime nondividing degrees')
eq(s.gcd(s.diff(f,r),s.diff(f,r,2)),1,'all cusps simple')
yes(not chart_descends(UU),'noncoprime control fails A')
eq(original(UU).subs(x,0),c**4*y**4+(2*c*c-c)*y+y**-2,'exact descent failure')
poly=z**5-s.Rational(10,3)*u*z**3-s.Rational(5,2)*z**2+5*u*u*z+5*v
eq(poly.subs({u:UU,v:VV,z:zz},simultaneous=True),0,'degree-five integral equation')
# Independent quotient-algebra multiplication trace, rather than asserted Newton sums.
def quotient_trace(a,poly,var):
    n=s.degree(poly,var)
    mat=s.zeros(n)
    for j in range(n):
        col=s.Poly(s.rem(a*var**j,poly,var),var)
        for i in range(n):
            mat[i,j]=col.coeff_monomial(var**i)
    return s.expand(s.trace(mat))
eq(quotient_trace(z,poly,z),0,'Tr z')
eq(quotient_trace(u-z*z,poly,z),-s.Rational(5,3)*u,'Tr r')
eq(quotient_trace(z-(u-z*z)**2,poly,z),s.Rational(55,9)*u*u,'Tr w')
# First-row depression, no discarded zero rows.
for C,deg in ((UU,4),(VV,10)):
    for row in range(1,s.degree(C,w)+1):
        a=s.expand(C).coeff(w,row)
        yes(a==0 or s.degree(a,r)<=deg-2,'noncoprime positive-row bounds')

print(f'PASS preliminary algebra: {checks} exact checks (further sections follow)')

print('Prediction P12: exact finite permutation-group controls')
def transposition(n,i,j):
    a=list(range(n)); a[i],a[j]=a[j],a[i]
    return Permutation(a)

def support(g,n):
    return frozenset(i for i in range(n) if g(i)!=i)

def audit_group(group,n,expected_b,expected_order):
    elements=list(group.generate_schreier_sims())
    yes(len(elements)==expected_order,'group order')
    tau=transposition(n,0,1)
    yes(group.contains(tau),'pure transposition exists')
    H=group.stabilizer(0)
    neighbors=set(H.orbit(1))
    yes(len(neighbors)==expected_b-1,'partner suborbit degree')
    # Independent graph from the whole conjugacy class.
    edges={frozenset((g(0),g(1))) for g in elements}
    block={0}
    while True:
        grown=block|set().union(*(e for e in edges if e & block))
        if grown==block:
            break
        block=grown
    yes(len(block)==expected_b,'transposition graph component')
    yes(neighbors==block-{0},'suborbit equals block minus source')
    intersection=[h for h in H.generate_schreier_sims() if h(1)==1]
    yes(int(H.order())//len(intersection)==expected_b-1,'double-coset index')
    J=PermutationGroup(list(H.generators)+[tau])
    yes(int(J.order())//int(H.order())==expected_b,'block-field source degree')
    yes(int(group.order())//int(J.order())==n//expected_b,'block-field target degree')
    yes(2<=n//2,'HS support inequality in this action')
    h=transposition(n,1,2)
    if expected_b>=3:
        yes(H.contains(h),'cusp stabilizer transposition')
        yes(not H.contains(tau*h*tau),'tau fails to normalize sheet field')
    return elements,H,J

S5=PermutationGroup([transposition(5,i,i+1) for i in range(4)])
audit_group(S5,5,5,math.factorial(5))
yes(math.factorial(5)//2>5,'M^tau degree exceeds original sheet field')
flip3=Permutation([3,4,5,0,1,2])
wr3=PermutationGroup([transposition(6,0,1),transposition(6,1,2),
                      transposition(6,3,4),transposition(6,4,5),flip3])
audit_group(wr3,6,3,72)
# A deck involution is a product of swaps, not the single local inertia.
wr2=PermutationGroup([transposition(6,0,1),transposition(6,2,3),transposition(6,4,5),
                      Permutation([2,3,0,1,4,5]),Permutation([0,1,4,5,2,3])])
elements=list(wr2.generate_schreier_sims())
deck=Permutation([1,0,3,2,5,4]); tau=transposition(6,0,1)
yes(all(deck*g==g*deck for g in elements),'whole deck swap central')
yes(any(tau*g!=g*tau for g in elements),'single fold swap not central')
yes(len(support(deck,6))==6 and len(support(tau,6))==2,'deck/inertia support distinction')
# Scalar witness: no realizability assertion.
p,q,dnum,mu,D=8,12,4,6,1
rho,fres,delta,b_y=2,1,2,1
Wopp=rho*fres; Ropp=(rho-1)*fres*delta; Bopp=0
T=4; genus=1; axis_degree=2
ninf=4; nu=1; Nboundary=2
yes(mu==3+D+Wopp+Bopp,'complete scalar normalization budget')
yes(mu+T+2*genus==2+p+Ropp,'generic-fibre Hurwitz budget')
yes(axis_degree+b_y*fres*delta+T==p,'full y-zero budget')
yes(sum((3,1,1,1))==mu,'complete Q pole degree')
yes(Nboundary+ninf-nu-1>=0,'Picard rank sign')
yes(delta%(p//dnum)==0 and delta<p,'opposite component degree dictionary')
yes(2+Wopp<=mu-1 and 2<=mu//2,'all visible inertia weights and HS')

print('Prediction P13: complete (32,48) near-Keller control')
h=r**4-3*r*r+3
# All formulas are reconstructed literally, rather than reading checker outputs.
H=s.expand(r**4-3*r*r*(1+r*w)+3*(1+r*w)**2-w*w*(1+r*w))
U=4*h*(2*r*r-3)
V=6*h*h*(2*r*r-3)+3*r
AA=s.expand((1-3*r/4)*U-2*h*(-3*r**3+6*r))
BB=s.expand((1-3*r/4)*V-3*h*h*(-3*r**3+6*r))
EE=-(144*r**5-115*r**4-432*r**3+276*r*r+216*r-117)/4
DD=-3*(960*r**9-860*r**8-5760*r**7+4704*r**6+13824*r**5
       -9996*r**4-15552*r**3+9504*r*r+5169*r-3108)/32

def lift1_chart(a):
    return w*a+a.subs(r,0)*r*w*w

def lift2_chart(a):
    return w*w*a+r*(a.subs(r,0)+s.diff(a,r).subs(r,0)*r)*w**3

F=s.expand(H*H+lift1_chart(AA)+lift2_chart(EE))
G=s.expand(H**3+r**3+lift1_chart(BB)+lift2_chart(DD))
# The control is at c=1; substitution must use the same literal chart.
P=s.expand(original(F).subs(c,1))
Q=s.expand(original(G).subs(c,1))
yes(ispoly(P,(x,y)) and ispoly(Q,(x,y)),'near-Keller complete original polynomials')
# c=1 coefficient check: separate the symbolic c in the general routines.
for C0,O,degree in ((F,P,8),(G,Q,12)):
    yes(chart_descends(C0,c0=1),'near-Keller full diagonal descent')
    local_slices=source_slices(O)
    yes(all(s.rem(a,(X-1)**j,X)==0 for j,a in local_slices.items() if j>0),
        'near-Keller source slice criterion')
    eq(s.expand(chart(O).subs(c,1)),C0,'near-Keller chart/original dictionary')
    yes(s.degree(O,x)==degree and s.degree(O,y)<=3*degree,'near-Keller rectangles')
    eq(s.Poly(O,x).coeff_monomial(x**degree),y**(3*degree),'near-Keller pure edge')
    yes(s.Poly(O,x,y).total_degree()==4*degree,'near-Keller ordinary degree')

# Independent face selection directly from expanded original polynomials.
def initial_form(a,wx,wy):
    terms=s.Poly(a,x,y).terms()
    top=max(wx*i+wy*j for (i,j),coef in terms)
    return s.expand(sum(coef*x**i*y**j for (i,j),coef in terms if wx*i+wy*j==top))
r1=x*y**3-y
face=x*(x*y**4-1)**3
for O,power in ((P,2),(Q,3)):
    eq(initial_form(O,-2,1),r1**(4*power),'near-Keller source face')
    eq(initial_form(O,4,-1),face**power,'near-Keller opposite face')

f=F.subs(w,0); g=G.subs(w,0)
eq(f,h*h,'near-Keller boundary f')
eq(g,h**3+r**3,'near-Keller boundary g')
eq(s.Poly(s.gcd(s.diff(f,r),s.diff(g,r)),r).monic().as_expr(),r,'near-Keller cusp divisor')
JJ=jac(F,G)
eq(JJ.coeff(w,0),0,'near-Keller row zero')
eq(JJ.coeff(w,1),108,'near-Keller row one')
eq(JJ.coeff(w,2).subs(r,0),-s.Rational(1683,8),'near-Keller first failing row')
Fd=s.expand(F.subs(r,u+3*w/4)); Gd=s.expand(G.subs(r,u+3*w/4))
Ud=U.subs(r,u); Vd=V.subs(r,u)
eq(Fd.coeff(w,1),Ud,'depressed first-row multiplier L=1, P')
eq(Gd.coeff(w,1),Vd,'depressed first-row multiplier L=1, Q')
Sd=s.diff(Ud,u)*Vd-Ud*s.diff(Vd,u)
eq(-108+Sd,2*u*(Fd.coeff(w,2)*Vd-Ud*Gd.coeff(w,2)),'whole row-one congruence')
# Original-coordinate differentiation checks the full failure independently.
JPQ=jac(P,Q,x,y)
eq(JPQ.subs({x:0,y:0}),-s.Rational(257445,16),'original Jacobian at (0,0)')
eq(JPQ.subs({x:1,y:0}),-s.Rational(1715265,128),'original Jacobian at (1,0)')
# Field certificates: exact one-variable gcd, retaining the main variable.
Fb=F.subs(r,1); Gb=G.subs(r,1)
sepF=s.Poly(Fb.subs(w,t)-Fb,t,domain=s.QQ.frac_field(w))
sepG=s.Poly(Gb.subs(w,t)-Gb,t,domain=s.QQ.frac_field(w))
eq(s.gcd(sepF,sepG).monic().as_expr(),t-w,'full field at r=1 (leading degrees retained)')
yes(s.degree(Fb,w)==6 and s.degree(Gb,w)==9,'field specialization keeps both leading degrees')
sepF=s.Poly(f.subs(r,t)-f,t,domain=s.QQ.frac_field(r))
sepG=s.Poly(g.subs(r,t)-g,t,domain=s.QQ.frac_field(r))
eq(s.gcd(sepF,sepG).monic().as_expr(),t-r,'primitive boundary field')

print('Prediction P14: S5 pole control retaining HS and noncoprime cusp degrees')
poly=z**5-s.Rational(10,3)*u*z**3-s.Rational(5,2)*z**2+5*u*u*z+5*v
wz=z-(u-z*z)**2
quartic=6*z**4+6*z**3-14*z*z-29*z+1
fiber=poly.subs({u:1,v:-s.Rational(1,30)})
eq(6*fiber,(z-1)*quartic,'specified five-point fiber')
eq(s.gcd(quartic,s.diff(quartic,z)),1,'four retained points distinct')
eq(s.gcd(quartic,wz.subs(u,1)),1,'all four retained points etale')
eq(s.gcd(quartic,wz.subs(u,1)-1),1,'all four points in W')
eq(s.gcd(s.Poly(fiber,z),s.Poly(wz.subs(u,1)-1,z)).monic().as_expr(),z-1,
   'exactly one deleted sheet')
Nw=s.resultant(poly,wz-1,z)
eq(Nw.subs({u:1,v:-s.Rational(1,30)}),0,'norm vanishes at target')
yes(Nw!=0,'norm is not identically zero')
# The retained numerator is a unit in every quartic residue field.
eq(s.gcd(quartic,wz.subs(u,1)-1),1,'partner inverse-product numerator is a unit')
# Independent multiplication-matrix determinant verifies the norm polynomial.
mat=s.zeros(5)
for j in range(5):
    col=s.Poly(s.rem((wz-1)*z**j,poly,z),z)
    for i in range(5):
        mat[i,j]=col.coeff_monomial(z**i)
eq(mat.det(method='domain-ge'),Nw,'independent multiplication norm')

print(f'PASS: {checks} exact checks; 0 failures. SymPy {s.__version__}.')
print('Scope: identities, explicit algebraic/group controls, and arithmetic feasibility only.')
print('No original Keller counterexample, immersion theorem, or smaller Keller pair is certified.')
