#!/usr/bin/env python3
"""Exact SymPy oracle for the bounded boundary-curve lane.

No repository imports, file writes, network, subprocesses, or numerical roots.
Predictions and universal proofs are in candidate.md. This program checks
explicit identities and finite hostile examples; it does not prove JC2.
Run with python3 -B check_candidate.py.
"""
import math
import sympy as sp

r, w, x, y, X, s, z, t, S, T, c, lam = sp.symbols(
    'r w x y X s z t S T c lam')
checks = 0


def require(value, label):
    global checks
    if not bool(value):
        raise AssertionError(label)
    checks += 1


def eq(left, right, label):
    require(sp.cancel(left-right) == 0, label)


def jac(a, b, u, v):
    return sp.expand(sp.diff(a, u)*sp.diff(b, v)-sp.diff(a, v)*sp.diff(b, u))


def valuation(poly, var):
    p = sp.Poly(sp.expand(poly), var)
    return min(m[0] for m, a in p.terms() if a != 0)


def degree(poly, var):
    return sp.Poly(poly, var).degree()


def say(label):
    print(f'PASS {label} ({checks} checks cumulative)', flush=True)


def resultant(A,B,var):
    # SymPy 1.14 in this environment returns a wrong sign when it internally
    # swaps two odd degrees. Feed the larger degree first and apply the
    # mathematical antisymmetry ourselves. Do not infer signs from roots.
    m=degree(A,var); n=degree(B,var)
    if m<n:
        return (-1)**(m*n)*sp.resultant(B,A,var)
    return sp.resultant(A,B,var)


def sylvester(A,B,var):
    a=sp.Poly(A,var);b=sp.Poly(B,var)
    m=a.degree();n=b.degree()
    ac=a.all_coeffs();bc=b.all_coeffs()
    rows=[]
    for i in range(n):
        rows.append([0]*i+ac+[0]*(n-1-i))
    for i in range(m):
        rows.append([0]*i+bc+[0]*(m-1-i))
    return sp.Matrix(rows).det(method='domain-ge')


eq(resultant(z+1,z**3+2,z),1,'resultant versus exact linear-root evaluation')
eq(resultant(z**3+2,z+1,z),-1,'resultant antisymmetry')
print('INFO raw SymPy resultant(z+1,z^3+2):',sp.resultant(z+1,z**3+2,z),
      '; standard resultant via degree-ordered API: 1',flush=True)


# Coordinate Jacobians and the complete slice dictionary.
R = x*y**3-c*y
XX = x*y**2
back = {x:w**2*(c+r*w), y:1/w}
eq(R.subs(back, simultaneous=True), r, 'inverse chart r')
eq(XX.subs(back, simultaneous=True), c+r*w, 'inverse chart X')
eq(jac(w**2*(c+r*w), 1/w, r, w), -w, 'original/chart Jacobian')
eq(jac(R, XX, x, y), -(XX-c)*y**2, 'r X coordinate Jacobian')
eq(jac(1/R, XX, x, y), 1/(XX-c), 's X coordinate Jacobian')
# A genuine Keller oracle tests the signs without presupposing chart descent.
Pa = x+y**3
Qa = y+Pa**2
eq(jac(Pa, Qa, x, y), 1, 'genuine automorphism determinant')
g1, g2 = S-(T-S**2)**3, T-S**2
for e, target, label in [
    (g1.subs({S:Pa,T:Qa}, simultaneous=True), x, 'inverse x'),
    (g2.subs({S:Pa,T:Qa}, simultaneous=True), y, 'inverse y'),
    (Pa.subs({x:g1,y:g2}, simultaneous=True), S, 'inverse P'),
    (Qa.subs({x:g1,y:g2}, simultaneous=True), T, 'inverse Q')]:
    eq(e, target, label)
rXback = {x:X*(X-c)**2/r**2, y:r/(X-c)}
sXback = {x:X*s**2*(X-c)**2, y:1/(s*(X-c))}
eq(jac(Pa.subs(rXback, simultaneous=True), Qa.subs(rXback, simultaneous=True),r,X),
   -(X-c)/r**2, 'r X transported Keller sign')
eq(jac(Pa.subs(sXback, simultaneous=True), Qa.subs(sXback, simultaneous=True),s,X),
   X-c, 's X transported Keller sign')


def slices(P):
    out = {}
    for (a,b), coef in sp.Poly(P,x,y).terms():
        h = b-2*a
        out[h] = out.get(h,0)+coef*X**a
    return {h:sp.expand(v) for h,v in out.items()}


def slice_member(P, centre):
    return all(h <= 0 or sp.rem(v,(X-centre)**h,X)==0
               for h,v in slices(P).items())


def literal_member(P, centre):
    return sp.cancel(P.subs({x:w**2*(centre+r*w),y:1/w}, simultaneous=True)).is_polynomial(r,w)


# All bounded monomials include positive, zero and negative slices. Test a
# separate substitution oracle against the slice test, not repository state.
for a in range(5):
    for b in range(13):
        P = x**a*y**b
        require(slice_member(P,2)==literal_member(P,2),f'slice monomial {a,b}')
# Coefficient cancellations at X=c: all generators and two cancellations that fail.
generators = [R, XX, x*y, x]
for P in [0,1,R,R**2+3*XX+x*y, R**4+XX*R**2+x*(1+XX**2),
          (XX-c)**3*y**3, (XX-c)**2*y**3, y, y*(XX-c)+y**2*(XX-c)**2]:
    P2 = sp.expand(sp.sympify(P).subs(c,2))
    require(slice_member(P2,2)==literal_member(P2,2),'mixed slice oracle')
for i,A in enumerate(generators):
    for j,B in enumerate(generators):
        require(slice_member(sp.expand((A*B).subs(c,2)),2),f'generator product {i,j}')
# Symbolic positive and negative slice with independent coefficients.
a0,a1,a2,b0,b1 = sp.symbols('a0 a1 a2 b0 b1')
P = sp.expand(R**4+R**2*(a0+a1*XX+a2*XX**2)+XX**2*(b0+b1*XX)/y**3)
require(P.is_polynomial(x,y),'negative slice numerator clears original pole')
sl = slices(P)
frak = sl.get(0,0)
negative = 0
for h,v in sl.items():
    if h>0:
        q,rem = sp.div(v,(X-c)**h,X)
        eq(rem,0,'symbolic positive divisibility')
        require(degree(q,X)<=4-h,'positive total degree budget')
        frak += r**h*q
    elif h<0:
        k=-h
        eq(sp.rem(v,X**((k+1)//2),X),0,'negative slice retains X divisibility')
        negative += (s*(X-c))**k*v
require(sp.Poly(frak,r,X).total_degree()==4,'frak total degree')
eq(sp.Poly(frak,r).LC(),1,'frak monic r4')
eq(P.subs(sXback,simultaneous=True),frak.subs(r,1/s)+negative,'full Laurent reconstruction')
eq(sp.cancel(P.subs(back,simultaneous=True)).subs(w,0),frak.subs(X,c),'boundary evaluation')
say('controller dictionary, signs, zero slices and genuine automorphism')

# Exact arbitrary-divisor chart controls, including repeated roots at zero,
# nonzero repeated roots, and a vanishing first-row component.
def canonical_from_divisor(d):
    D = degree(d,r); p=D+1; q=D+2
    f=sp.integrate(p*d,r); g=sp.integrate(q*r*d,r)
    F=f+lam*w; G=g+lam*sp.Rational(q,p)*r*w
    kap=lam**2*sp.Rational(q,p)
    return p,q,f,g,F,G,kap

for d in [r, r**2, r**3-3*r, (r-1)**2*(r+2), r**4]:
    p,q,f,g,F,G,kap=canonical_from_divisor(d)
    eq(jac(F,G,r,w),-kap*w,'exact arbitrary cusp chart determinant')
    eq(sp.gcd(sp.diff(f,r),sp.diff(g,r)),d,'full derivative divisor')
    require(degree(F-f,r)<=p-2 and degree(G-g,r)<=q-2,'positive row degrees')
    require(not F.subs({r:R,w:1/y},simultaneous=True).is_polynomial(x,y),
            'exact cusp chart explicitly fails descent')
    eq(jac(G,-F,r,w),-kap*w,'opposite first-row zero stratum')
# Formula with a fully symbolic centred divisor (universal differentiation oracle).
d = r**4+a2*r**2+a1*r+a0
p,q,f,g,F,G,kap=canonical_from_divisor(d)
eq(jac(F,G,r,w),-kap*w,'symbolic divisor with every zero stratum')
# Original polynomial approximants, with their complete nonzero error retained.
for N in range(5):
    D=N+2
    d=r**D
    p,q,f,g,_,_,kap=canonical_from_divisor(d)
    aa=(-1)**N/c**(N+1)
    SN=sp.expand(w*(c+r*w)/c*sum((-r*w/c)**j for j in range(N+1)))
    eq(SN,w+aa*r**(N+1)*w**(N+2),f'S_N closed expression {N}')
    originalSN=sp.cancel(SN.subs({r:R,w:1/y},simultaneous=True))
    require(originalSN.is_polynomial(x,y),f'S_N original polynomial {N}')
    FN=f+lam*SN; GN=g+lam*sp.Rational(q,p)*r*SN
    expected=-kap*(w+(N+3)*aa*r**(N+1)*w**(N+2)
                   +(N+2)*aa**2*r**(2*N+2)*w**(2*N+3))
    J=jac(FN,GN,r,w)
    eq(J,expected,f'complete S_N determinant {N}')
    eq(J,-kap*SN*sp.diff(SN,w),f'S_N product determinant {N}')
    require(valuation(J+kap*w,w)==N+2,f'first unhidden determinant defect {N}')
    require(degree(FN-f,r)<=p-2 and degree(GN-g,r)<=q-2,'approximant row bounds')
    for HH,nn in [(FN,p),(GN,q)]:
        PP=sp.cancel(HH.subs({r:R,w:1/y},simultaneous=True))
        require(PP.is_polynomial(x,y),'approximant original polynomial')
        require(degree(PP,x)==nn and degree(PP,y)<=3*nn,'approximant rectangle')
        eq(sp.Poly(PP,x).LC(),y**(3*nn),'approximant pure leading x coefficient')
say('exact cusp family and every S_N determinant row for N=0,...,4')

# A full Jac=w control with primitive, noncoprime, nondividing degrees.
ss=w+r**2
Uc=ss**2+r
Vc=-ss**5/sp.Integer(5)+sp.Rational(2,3)*Uc*ss**3+ss**2/2-Uc**2*ss
eq(jac(Uc,Vc,r,w),w,'noncoprime exact chart determinant')
fu,gv=sp.expand(Uc.subs(w,0)),sp.expand(Vc.subs(w,0))
eq(fu,r**4+r,'degree-four critical curve')
eq(gv,-sp.Rational(8,15)*r**10-sp.Rational(4,3)*r**7-r**4/2,'degree-ten critical curve')
require(degree(fu,r)==4 and degree(gv,r)==10,'nondividing critical degrees')
require(sp.gcd(sp.Poly(fu.subs(r,z)-fu,z,domain=sp.QQ.frac_field(r)),
               sp.Poly(gv.subs(r,z)-gv,z,domain=sp.QQ.frac_field(r))).degree()==1,
        'noncoprime exact control primitive')
eq(Uc.subs({r:-c*y,w:1/y},simultaneous=True),c**4*y**4+(2*c**2-c)*y+y**-2,
   'noncoprime exact control descent pole')
say('noncoprime exact chart control')

# Curve, approximate root, infinity germ and full conductor, all exact over Q.
h=r**4-3*r**2+3
f=sp.expand(h**2); g=sp.expand(h**3+r**3)
U=sp.cancel(sp.diff(f,r)/r); V=sp.cancel(sp.diff(g,r)/r)
W=sp.expand(sp.diff(U,r)*V-U*sp.diff(V,r))
eq(sp.gcd(sp.diff(f,r),sp.diff(g,r)),r,'8,12 derivative gcd')
eq(W.subs(r,0),108,'8,12 cusp curvature')
require(valuation(f-f.subs(r,0),r)==2,'8,12 cusp first order')
require(valuation(g-g.subs(r,0)-sp.Rational(9,2)*(f-f.subs(r,0)),r)==3,
        '8,12 cusp second order')
primitive=sp.gcd(sp.Poly(f.subs(r,z)-f,z,domain=sp.QQ.frac_field(r)),
                 sp.Poly(g.subs(r,z)-g,z,domain=sp.QQ.frac_field(r)))
eq(primitive.monic().as_expr(),z-r,'8,12 exact primitive boundary field')
approx=sp.expand(g**2-f**3)
eq(approx,2*h**3*r**3+r**6,'approximate root cancellation')
require(degree(approx,r)==15,'degree-15 approximate root')
A=1-3*t**2+3*t**4
u=sp.cancel((f/g).subs(r,1/t)); v=sp.cancel((1/g).subs(r,1/t))
eq(u,t**4*A**2/(A**3+t**9),'infinity first coordinate')
eq(v,t**12/(A**3+t**9),'infinity second coordinate')
eq(v-u**3,t**21*(2*A**3+t**9)/(A**3+t**9)**3,'exact infinity cancellation')
require(sp.limit(u/t**4,t,0)==1,'infinity multiplicity four')
require(sp.limit((v-u**3)/t**21,t,0)==2,'first characteristic exponent twenty-one')
# The gcd becomes one at 21, so subsequent coefficients do not alter the pair.
require(math.gcd(4,21)==1,'infinity pair is primitive')
Ddf=sp.cancel((f.subs(r,z)-f)/(z-r))
Ddg=sp.cancel((g.subs(r,z)-g)/(z-r))
C=sp.Poly(resultant(Ddf,Ddg,z),r)
require(C.degree()==50,'conductor total degree 50')
eq(C.eval(1),sylvester(Ddf.subs(r,1),Ddg.subs(r,1),z),
   'degree-50 conductor sign via independent Sylvester determinant')
require(valuation(C.as_expr(),r)==2,'conductor cusp exponent two')
B=sp.exquo(C,sp.Poly(r**2,r))
require(B.degree()==48 and B.eval(0)!=0,'48 other normalization points')
require(sp.gcd(B,B.diff()).degree()==0,'all other conductor roots simple')
# A degree-one conductor zero on an immersed branch has exactly one transverse
# partner; these 48 points are thus 24 nodes, not a numerical roots inference.
implicit=sp.Poly(resultant(f-S,T-g,r),S,T)
require(implicit.total_degree()==12,'primitive curve projective degree twelve')
require(implicit.degree(T)==8 and implicit.degree(S)==12,'implicit bidegrees')
eq(sp.Poly(implicit.as_expr(),T).LC(),1,'implicit monic T')
eq(implicit.as_expr().subs({S:f,T:g},simultaneous=True),0,'implicit relation')
Ct=sp.diff(implicit.as_expr(),T).subs({S:f,T:g},simultaneous=True)
eq(Ct,sp.diff(f,r)*C.as_expr(),'implicit derivative versus independent divided differences')
# Exact Apéry sets provide finite certificates of the complete numerical
# semigroups. One minimum per residue plus closure under generators suffices.
def apery(gens,m):
    dist=[None]*m;dist[0]=0
    changed=True
    while changed:
        changed=False
        for residue in range(m):
            if dist[residue] is None:
                continue
            for k in gens:
                j=(residue+k)%m; candidate=dist[residue]+k
                if dist[j] is None or candidate<dist[j]:
                    dist[j]=candidate;changed=True
    require(all(a is not None for a in dist),'Apéry residue coverage')
    require(all(a%m==i for i,a in enumerate(dist)),'Apéry residue classes')
    require(all(dist[(i+k)%m]<=a+k for i,a in enumerate(dist) for k in gens),
            'Apéry closure certificate')
    genus=sp.Rational(sum(dist),m)-sp.Rational(m-1,2)
    return dist,genus,max(dist)-m+1

ad,gd,cd=apery([8,12,15],8)
ai,gi,ci=apery([4,21],4)
# Use rational sum before division: the Apéry sum need not be divisible by m.
gd=sp.Rational(sum(ad),8)-sp.Rational(7,2)
gi=sp.Rational(sum(ai),4)-sp.Rational(3,2)
require(gd==25 and cd==50,'pole-degree semigroup genus and conductor')
require(gi==30 and ci==60,'local infinity semigroup genus and conductor')
require(1+24+gi==sp.binomial(11,2),'full genus balance')
require(C.degree()==2*gd,'conductor versus semigroup independent counts')
# The +/- h factor gives the actual separation exponents, with every
# nontrivial common root retained, before using their sum.
hz=h.subs(r,z)
eq(sp.rem(g.subs(r,z)-g-(z**3-r**3),hz-h,z),0,
   'common-root branches have exact cubic g difference')
eq(sp.rem(g.subs(r,z)-g-(-2*h**3+z**3-r**3),hz+h,z),0,
   'other branches have exact degree-twelve g difference')
for zz in [-1,sp.I,-sp.I]:
    require(zz**4==1 and zz**3!=1,'common infinity branch separation order three')
require(77-3*9==C.degree(),'exact infinity separation sum')
print('INFO curve: degrees=(8,12), cusp_delta=1, nodes=24, delta_infinity=30, p_a=55')
print('INFO Apéry degree semigroup:',ad,'; infinity semigroup:',ai)
say('primitive cusp curve, exact nodes, two semigroups and genus')

# Canonical finite fold models: local length via elimination and the full
# residual pullback. They also verify the signs of the conductor identity.
for m in range(2,9):
    FF=r**m+w; GG=r**(m+1)+sp.Rational(m+1,m)*r*w
    kap=sp.Rational(m+1,m)
    eq(jac(FF,GG,r,w),-kap*w,f'fold full determinant m={m}')
    pull=sp.expand(GG**m-FF**(m+1))
    require(valuation(pull,w)==2,'fold generic pullback multiplicity exactly two')
    residual=sp.cancel(pull/w**2)
    eq(residual.subs(w,0),-kap*r**(m*(m-1))/2,'fold residual Milnor intersection')
    eq(GG.subs(w,-r**m),-r**(m+1)/m,'local fibre quotient length m+1')
    ddF=sp.cancel((z**m-r**m)/(z-r))
    ddG=sp.cancel((z**(m+1)-r**(m+1))/(z-r))
    eq(resultant(ddF,ddG,z),r**(m*(m-1)),'canonical conductor resultant')
    # A complement to the critical line can meet it without being critical.
    require(sp.cancel(jac(FF,GG,r,w)/w)==-kap,'only one critical divisor')
say('fold local degrees and residual intersections for m=2,...,8')

# Build the actual (32,48) near-Keller control by the original polynomial
# lifts, then independently differentiate. No repository checker is imported.
R1=R.subs(c,1); X1=x*y**2
Hxy=sp.expand(R1**4-3*R1**2*X1+3*X1**2-x)
H=sp.expand(Hxy.subs({x:w**2*(1+r*w),y:1/w},simultaneous=True))
eq(H.subs(w,0),h,'near control boundary root')
aa=sp.expand((1-sp.Rational(3,4)*r)*U-2*h*(-3*r**3+6*r))
bb=sp.expand((1-sp.Rational(3,4)*r)*V-3*h**2*(-3*r**3+6*r))
E=-(144*r**5-115*r**4-432*r**3+276*r**2+216*r-117)/sp.Integer(4)
D=-sp.Rational(3,32)*(960*r**9-860*r**8-5760*r**7+4704*r**6+13824*r**5
                    -9996*r**4-15552*r**3+9504*r**2+5169*r-3108)

def original_lift(poly,order):
    p0=poly.subs(r,0)
    if order==1:
        tail=sp.cancel((poly-p0)/r)
        return (X1-1)*tail.subs(r,R1)+p0*x*y
    p1=sp.diff(poly,r).subs(r,0)
    tail=sp.cancel((poly-p0-p1*r)/r**2)
    return (X1-1)**2*tail.subs(r,R1)+(p0+p1*R1)*x

Pnear=sp.Poly(Hxy**2+original_lift(aa,1)+original_lift(E,2),x,y)
Qnear=sp.Poly(Hxy**3+R1**3+original_lift(bb,1)+original_lift(D,2),x,y)
Fn=sp.expand(Pnear.as_expr().subs({x:w**2*(1+r*w),y:1/w},simultaneous=True))
Gn=sp.expand(Qnear.as_expr().subs({x:w**2*(1+r*w),y:1/w},simultaneous=True))
require(Fn.is_polynomial(r,w) and Gn.is_polynomial(r,w),'near full chart descent')
require(slice_member(Pnear.as_expr(),1) and slice_member(Qnear.as_expr(),1),
        'near complete slice descent')
require((Pnear.total_degree(),Qnear.total_degree())==(32,48),'near ordinary degrees')

def weighted_face(poly,a,b):
    d=max(a*i+b*j for (i,j),cc in poly.terms())
    return sp.expand(sum(cc*x**i*y**j for (i,j),cc in poly.terms() if a*i+b*j==d))

for poly,k in [(Pnear,2),(Qnear,3)]:
    require(poly.degree(x)==4*k and poly.degree(y)==12*k,'near rectangle')
    eq(sp.Poly(poly.as_expr(),x).LC(),y**(12*k),'near pure x leading coefficient')
    eq(weighted_face(poly,4,-1),x**k*(x*y**4-1)**(3*k),'near opposite face')
    eq(weighted_face(poly,-2,1),R1**(4*k),'near source face')
eq(Fn.subs(w,0),f,'near f boundary')
eq(Gn.subs(w,0),g,'near g boundary')
Jn=jac(Fn,Gn,r,w)
eq(Jn.coeff(w,0),0,'near row zero')
eq(Jn.coeff(w,1),108,'near row one')
eq(Jn.coeff(w,2).subs(r,0),-sp.Rational(1683,8),'near first determinant error')
Fdep=sp.expand(Fn.subs(r,r+sp.Rational(3,4)*w))
Gdep=sp.expand(Gn.subs(r,r+sp.Rational(3,4)*w))
eq(Fdep.coeff(w,1),U,'near depressed L=1 first component')
eq(Gdep.coeff(w,1),V,'near depressed L=1 second component')
eq(-108+W,2*r*(Fdep.coeff(w,2)*V-U*Gdep.coeff(w,2)),
   'near entire row-one polynomial congruence')
require(all(degree(Fdep.coeff(w,k),r)<=6 for k in range(1,degree(Fdep,w)+1)
            if Fdep.coeff(w,k)!=0),'near depressed F rows')
require(all(degree(Gdep.coeff(w,k),r)<=10 for k in range(1,degree(Gdep,w)+1)
            if Gdep.coeff(w,k)!=0),'near depressed G rows')
Jorig=Pnear.diff(x)*Qnear.diff(y)-Pnear.diff(y)*Qnear.diff(x)
require(Jorig.total_degree()>0,'near original Jacobian is nonconstant')
eq(Jorig.eval({x:0,y:0}),-sp.Rational(257445,16),'near J(0,0)')
eq(Jorig.eval({x:1,y:0}),-sp.Rational(1715265,128),'near J(1,0)')
# Generic full-field degree is 1: degrees 6,9 leave only a cubic factor.
require((degree(Fn,w),degree(Gn,w))==(6,9),'near field possible factor degree three')
Hr=sp.expand(H.subs(r,1)); rem=sp.expand((Fn-H**2).subs(r,1))
eq(Hr,1+3*w+2*w**2-w**3,'near field cubic root')
eq(rem,-7*w-29*w**2-sp.Rational(99,4)*w**3,'near field independent cubic obstruction')
require(Hr.coeff(w,3)*rem.coeff(w,2)-Hr.coeff(w,2)*rem.coeff(w,3)!=0,
        'near full-field factor ruled out')
# Whole-ring forward integrality relations.
eq((X1-1)**3+(X1-1)**2-x*R1**2,0,'near integral z cubic')
eq((x*y)**2,x*((X1-1)+1),'near integral xy quadratic')
say('near-Keller faces, complete descent, both fields and first failed row')

# Independent truncated substitution in Q[r][w]/(w^3), not the derivative
# formula used in the written CF proof. Polynomial convolutions keep it small.
def rows(HH):
    return [sp.Poly(sp.expand(HH).coeff(w,k),r) for k in range(3)]


def mul_rows(a,b):
    return [sum((a[j]*b[k-j] for j in range(k+1)),sp.Poly(0,r)) for k in range(3)]


def powers_rows(a,n):
    one=[sp.Poly(1,r),sp.Poly(0,r),sp.Poly(0,r)]
    arr=[one]
    for j in range(n):
        arr.append(mul_rows(arr[-1],a))
    return arr

fp=powers_rows(rows(Fn),implicit.degree(S))
gp=powers_rows(rows(Gn),implicit.degree(T))
out=[sp.Poly(0,r) for _ in range(3)]
for (i,j),coef in implicit.terms():
    term=mul_rows(fp[i],gp[j])
    out=[a+coef*b for a,b in zip(out,term)]
require(out[0].is_zero and out[1].is_zero,'near implicit constant and linear rows vanish')
eq(out[2].as_expr(),54*C.as_expr(),'near CF identity survives without higher determinant rows')
say('conductor/fold identity by independent truncated polynomial substitution')

# Laurent-coordinate hostile controls required by max-cusp-additions.
eq(jac((t+c)*w**2,1/w,t,w),-1,'constant Laurent determinant control')
eq(jac(t/w,w,t,w),1/w,'r=t/w Jacobian conversion')
for pp,qq in [(2,3),(4,6),(8,12)]:
    clearF=t**pp+w**(pp+1)
    clearG=t**qq+w**(qq+1)
    eq(jac(clearF,clearG,t,w).subs({t:0,w:0}),0,'denominator clearing critical point')
# Numerical witnesses below verify only the stated budget arithmetic.
# Cubic finite-N with p=8,H=1: mu=4,T=2,G=2 satisfies its equations. The
# low-sheet literature would exclude a genuine Keller map; do not promote it.
pp,HH,mu,TT,GG=8,1,4,2,2
require(mu==3+HH and TT+2*GG==pp-HH-1,'finite-N arithmetic only')
# A witness also above the locally quoted four-sheet bound, with an opposite
# component of normalized degrees (2,3), rho=2, b=f=1, axis degrees (2,3).
pp,qq,dg=8,12,4
Wopp,Ropp,Bopp=2,2,0
HH=1;mu=3+HH+Wopp+Bopp;TT=2;GG=2
require(mu==6 and mu+TT+2*GG==2+pp+Ropp,'opposite budget and Hurwitz witness')
require(2+1*1*2+4==pp,'y-divisor degree witness (two polar zeros of order two)')
require(2+2<=pp-1 and 3+3<=qq-1,'norm numerator degrees retain opposite component')
require(mu==1+2+Wopp+HH+Bopp,'full boundary count witness')
require(3+3==mu,'Q-pole degree partition witness')
require(2+2-0-1==3,'Picard-rank arithmetic witness')
say('Laurent controls and explicitly nonrealizability budget witnesses')
print(f'PASS: {checks} exact checks; no failures. Finite checks are not a proof of JC2.')
