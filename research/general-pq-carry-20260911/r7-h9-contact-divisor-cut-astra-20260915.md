# R7-4 A: a general source-contact divisor cut

15 September 2026. GPT-6 Astra Pro. **AUTHOR PROOF, unreviewed.**
Universal marked H9 and JC2 remain OPEN. This section is a new necessary
condition, not the H5 graph or an exclusion of all contact exits.

## Packet and inputs

Work on the actual marked Laurent pair, not its separately subtracted
root remainder. In the atlas of U1 and R3-H9,

    x=u*t^rho, y=t^-h, p=rho-h-1,
    M=u^r0 product (u^h-lambda_i)^e_i,
    F=M^m*t^(mW)+lower, G=M^n*t^(nW)+lower,
    J_(u,t)(F,G)=-h*kappa*t^p.

Here gcd(m,n)=1 and 1<m<n. At a local root use delta=u-alpha;
a subsequently transported chart is also allowed, with its actual source
order p and incoming normalized vertex (W,E). The hypotheses below are
explicit because p changes on a chart transition.

Read AGENTS, PLAN, the shared preamble, U1 sections 1--5, U2, R3-H9
Theorem 5 and its contact analysis, alpha1 sections 4--6, and the R6
worker continuation. The branch input is fc4f5b2506a66b72cf181ea85b35439c2eb276da;
its substantive R6 proof is r6-h9-coupled-atlas-gpt-6-astra-pro-20260915.md.
The anticipated R6-4 review was not found in the main review directory
when checked. This proof does not require promoting that primitive theorem.

Carry the ORIGINAL U1 endpoint datum E_- throughout: actual lowest F
exponent, its full coefficient/divisor, the allowed bottom of G, and every
negative and polynomial-image mark. This argument never substitutes the
bottom of a face for the bottom of the complete pair.

U2 obstruction labels used here:
O1 = negative endpoint modes; O2 = nonpositive digit valuations;
O3 = noncoprime effective indices; O4 = literal versus adapted degree.

## A1. Contact theorem

Suppose a first source-contact face has primitive normal (-a,b),

    b>a>=1, gcd(a,b)=1,
    D=bW-aE>0, T=(p+1)b-a>0, (m+n)D=T, p>=0.

Assume its ACTUAL two faces H,K have highest t-monomials proportional to

    delta^(mE)*t^(mW), delta^(nE)*t^(nW),

all their delta exponents are nonnegative, and their face Jacobian is

    J_(delta,t)(H,K)=C*t^p, C!=0.                     (A1)

For an actual pair with regular coefficient functions and a unit leading
source coefficient, these are exactly the face hypotheses at contact.
All lower source terms have smaller weight. Finitely many face monomials
occur even if the complete series has unbounded negative t-modes.

Let i,j be the least t-exponents of H,K, and let kF,kG be the delta
exponents of the corresponding monomials. Then

    i,j>=1, i+j=p+1, (kF,kG)=(1,0) or (0,1),          (A2)
    gcd(W,E) divides D, 1<=D<=p, gcd(b,D)=1.           (A3)

More precisely the alternatives are

    kF=1: b divides n, j=(n/b)D, i=p+1-j;
    kF=0: b divides m, i=(m/b)D, j=p+1-i.              (A4)

In particular a contact in this slope region is IMPOSSIBLE whenever

    gcd(W,E)>p.                                      (A5)

It is impossible for p=0. For p=1 it forces D=1 and a primitive incoming
vertex, without using any H5 shape. No assertion is made for b<=a.

### Proof

A face monomial delta^k*t^r has br-ak=mD or nD. Since k>=0 and the pole
weight is positive, r>0. Thus i,j>=1. The angular Jacobian has order at
least i+j-1, including the possibility that its lowest coefficient
cancels. Equation (A1) implies i+j<=p+1.

On the other hand the two physical exponent equations give

    a(kF+kG)=b(i+j)-(m+n)D
            =b(i+j-p-1)+a.                           (A6)

If i+j<=p, its right side is at most a-b<0, contrary to kF,kG>=0.
Consequently i+j=p+1 and kF+kG=1. Both orders are integers, proving
(A2). Their lowest Jacobian coefficient is respectively j or -i times
nonzero leading coefficients, so it really does not cancel.

If kF=1, the exponent equations read

    bi-a=mD, bj=nD.

Thus gcd(b,mD)=gcd(b,a)=1, in particular gcd(b,D)=1 and b divides n.
The second equation gives j=(n/b)D>=D. Since i>=1 and i+j=p+1, D<=p.
The other orientation interchanges these two calculations: bi=mD,
bj-a=nD, hence b divides m, i=(m/b)D>=D and D<=p. Finally
D=bW-aE is divisible by gcd(W,E). This proves every claim. QED.

O1: no negative mode is deleted or given a false support bound; it simply
cannot be a positive-pole face monomial with regular delta coefficient.
O2: this proof uses actual monomials, not positivity of approximate-root
digits. O3: it retains D and proves, rather than assumes, its bounds.
O4: this is a statement in the recorded local weight; it supplies no adapter.

## A2. The entire contact face, not just its lowest monomials

Put epsilon=kF and X=delta^b*t^a. Uniqueness of the physical exponent
lattice gives

    H=delta^epsilon*t^i*f(X),
    K=delta^(1-epsilon)*t^j*g(X),
    f,g in C[X], f(0)g(0)!=0,                         (A7)
    deg f=(mE-epsilon)/b,
    deg g=(nE-1+epsilon)/b.

Zero interior coefficients and the degree-zero cases are retained. Direct
differentiation proves that (A1) is equivalent to the SINGLE complete
polynomial identity

    nD X f'g - mD X fg' + c0 fg = C,
    c0=epsilon*j-(1-epsilon)*i.                       (A8)

Here C=c0*f(0)*g(0)!=0. Every nonzero root of f or g is simple, and f,g
are coprime. Indeed a common root makes every term in (A8) vanish; a
multiple root of either polynomial also makes every term vanish there.
Conversely, any f,g of the stated degrees and nonzero constant terms
satisfying (A8) reconstruct the whole homogeneous contact pair, by (A7).
This converse is ONLY a homogeneous local construction, not a marked lift.

For completeness, differentiation before any specialization gives

 J(H,K)/t^p = (epsilon*j-(1-epsilon)*i)fg
            +(bj-a(1-epsilon))X f'g
            +(a*epsilon-bi)X fg'.

The two weight equations give the coefficients nD and -mD in (A8).
Thus no subset of the angular rows is being substituted for the source.

This step addresses O3 by preserving both orientations and every effective
index. It does not solve O1's global compatibility or O4's adapter problem.

## A3. Finite normal list and arithmetic vertex rays

For fixed m,n,p there is a FINITE candidate list of normals, without any
bound on W or E: take b>=2 among the divisors of m or n, take 1<=a<b with
gcd(a,b)=1, and retain only

    D=((p+1)b-a)/(m+n) in Z_{>0}

and the corresponding positive integers i,j in (A4). Then impose the
integer degree conditions in (A7) and the exact equation (A8).

For epsilon=1, let E0 be the inverse of m modulo b, chosen in 1,...,b-1;
for epsilon=0 use the inverse of n. Every positive incoming E is

    E=E0+b*l, l>=0, W=(aE+D)/b.                       (A9)

The formula for W is integral: respectively a=-mD or -nD modulo b.
The displayed degree conditions and W>0 remain explicit. This describes
necessary arithmetic rays, NOT a claim that every ray has polynomial f,g.
In particular enumeration of only a few W cannot replace (A8) on a ray.

## Validation and exact remaining gap

A checker frozen before execution directly enumerated primitive normals
and incoming vertices, rather than generating the claimed divisor list.
It found 892 equality vertices and 397 possible lowest-monomial pairs
in its bounded calibration box; both orientations occur and all satisfy
(A2)--(A4). Independent two-variable differentiation verifies (A8).
These computations are regressions, not the proof of the universal theorem.
The standalone checker will be delivered separately in this R7 packet.

FIRST GAP: small-index contacts gcd(W,E)<=p satisfying (A8) still require
the actual other endpoint and ALL polynomial-image marks. Slopes b<=a
are outside this theorem. Fractional strict-gap faces remain a distinct
problem; (A5) must not be applied to a strict gap as though it were contact.
The three H9 families n=4m-1, 2n=5m-1, n=3m-1 are not reduced to two.
No fixed-exponent B16 certificate, local-contact rigidity, or implication
from polynomial A to the higher Route-B origin equations is used. T1--T3
remain at the scopes stipulated by the controller.
