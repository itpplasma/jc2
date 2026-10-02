# Independent audit: actual Keller control and complete infinity scheme

2 October 2026. VERDICT: PASS for the stated actual-pair control/no-go.
No universal saddle-budget, mu>1 example, or controller promotion follows.

## Frozen review scope

Candidate: `sol-20261002-poincare-source-continuation.md`, SHA-256
`15b3f695640068e6b0aceb63534697527599e7da4d4323e171f43a946a02a197`.
Base: `1c31b4fefc97e258b4545d3ac71fca91ccdaab61`.
Full `git diff --binary HEAD` at final review-input freeze: SHA-256
`31a7f3ee00ca6a84949d7df5ebccca468bbf65946164c7dfa19e3de41531778e`
(13813 bytes; concurrent tracked edits; reviewer made none).
The exact patch was preserved in /tmp/jc2-poincare-source-review-freeze.patch.
The untracked candidate hash was independently measured before this audit.

Reviewed quantifiers: EVERY coprime 1<r<s and EVERY integer k>=2 for
P=x,Q=y+x^k; the partial-repeat pencil subfamily additionally takes
k=s ell+1, ell>=1. The audited conclusions are actual-source fidelity,
all projective infinity support, its exact scheme length, and complete
homogeneous member multiplicities. This audit does not use the author's
computed formulas as an oracle: the form is rederived from the actual
affine time field and the local length from independent ideal algebra.

FIRST BAD BRIDGE: none within these quantified conclusions.

## 1. Actual pair and affine field

The polynomial inverse is (P,Q) -> (P,Q-P^k), so this is one actual
Keller automorphism pair, with Jacobian one and mu=1. Pulling back the
diagonal field rP partial_P+sQ partial_Q gives

    E=r x partial_x+(s y+t x^k) partial_y,
    t=s-rk.

The scalar t cannot be zero: that would make r divide s, contrary to
coprimality and r>1. The field degree is exactly k, its coefficients
are coprime, and div(E)=r+s. Its sole affine zero is (0,0); for k>=2
the derivative there is diagonal with eigenvalues r,s. Thus every
required affine zero and the full actual pair are retained.

In coordinates P,Q the invariant field is C(Q^r/P^s), by the
unimodular Laurent monomial change using gcd(r,s)=1. Generic nonzero
members Q^r-aP^s are irreducible binomials in these coordinates, hence
also in x,y. This verifies primitivity and connected geometric generic
fibers of the SAME displayed first integral; no replacement integral
has been substituted.

## 2. Independent projectivization and complete support

Starting with omega=r x dy-(s y+t x^k) dx, substitute x=X/Z,y=Y/Z
and clear the denominator Z^(k+2). The result is exactly

    omega_h=-(sY Z^k+tX^kZ)dX+rX Z^k dY
            +((s-r)XY Z^(k-1)+tX^(k+1))dZ.

Its contraction with (X,Y,Z) is zero. Each coefficient has degree k+1.
A common factor would divide XZ through the dY coefficient. The dX
coefficient excludes X, and the dZ coefficient excludes Z. Therefore
there is no divisorial cancellation at infinity: this is already the
saturated projective foliation of degree k.

In X=1 coordinates w=Y/X,z=Z/X, the local form is

    r z^k dw+((s-r)w z^(k-1)+t)dz.

At z=0, its dz coefficient is t nonzero, USING k>=2. Thus the entire
X-nonzero part of the infinity line is regular. The only remaining
infinity point is q=[0:1:0]. In Y=1, with u=X/Y,z=Z/Y, multiplication
by the nonzero scalar -1 gives the two coefficients

    f=zA,  g=uB,
    A=s z^(k-1)+t u^k,
    B=(r-s)z^(k-1)-t u^k.

Both coefficients have order at least k>=2. Hence their associated
vector field has zero linear part at q. On u=0 or z=0 their common
zero is q only. Off the axes A=B=0 would imply r z^(k-1)=0, impossible.
Thus the singularity is isolated and ALL infinity support is accounted
for. The simple affine origin and q are the complete projective support.

## 3. Exact local scheme length, independently reconstructed

Work in C[[u,z]]. All coefficients r,s,r-s,t used below are nonzero.
The matrix taking (z^(k-1),u^k) to (A,B) has determinant -rt, a unit.
Consequently (A,B)=(z^(k-1),u^k), and A,B have no common curve factor.
Neither does zA share a curve factor with uB. Intersection multiplicity
is therefore finite and additive in each product factor, giving

    length C[[u,z]]/(zA,uB)
      =I(z,u)+I(z,B)+I(A,u)+I(A,B)
      =1+k+(k-1)+k(k-1)
      =k^2+k.

The second summand is restriction of B to z=0, the third restriction
of A to u=0, and the fourth has the explicit monomial basis
u^i z^j, 0<=i<k, 0<=j<k-1. The affine origin has length one by its
invertible derivative. Hence the complete projective zero scheme has
length k^2+k+1 while supported at only two points. The primary global
distinctness premise fails for EVERY k>=2, with no degree cutoff.

An independent exact Groebner calibration at r=2,s=3,k=4 yields leading
monomials z^7,u^5,u^4z,uz^4 and quotient dimension twenty, equal to
k^2+k. Direct algebra also gives radial contraction zero and common
factor one for omega_h. This finite calibration is not the proof of
the unbounded formula; the local ideal argument is.

## 4. Complete homogeneous pencil and partial member

For k=s ell+1 with ell>=1, kr>s. Homogenizing BOTH affine generators
to common degree N=kr gives exactly

    F_h=(Y Z^(k-1)+X^k)^r,
    G_h=X^s Z^(kr-s).

They have no common factor. The inner factor of F_h is irreducible:
it is the projective closure of the irreducible affine graph y+x^k,
and no Z factor occurs. Thus the zero member is a power of one factor.

The COMPLETE infinity member has two distinct lines X=0 and Z=0,
with multiplicities s and kr-s. Both exceed one, and

    gcd(s,kr-s)=gcd(s,kr)=gcd(s,k)=1.

This is genuinely partial repetition of one complete homogeneous
member, despite the complete affine infinity member being only x^s.
The two projective lines meet exactly at q, already retained above.
Their contact cannot be represented by an affine saddle or silently
deleted by omitting Z. Generic finite nonzero members remain reduced
and irreducible, and have degree kr; the modern spectrum is exactly
{0,infinity}. This agrees with the actual affine invariant and with
the source's mu=1, rather than manufacturing a mu>1 falsifier.

## Exact surviving conclusion and remaining producer

The candidate correctly disproves the implication from the actual
positive affine-node data to global projective distinctness. It gives
an unbounded actual-source infinity correction and a complete
homogeneous partially repeated member. It does not contradict the
historical theorem, whose premise fails, or the modern spectrum bound.

Any attempted projective saddle route must therefore retain and control
these degenerate boundary corrections, or supply a verified replacement
model and theorem with all new singularities tracked. Neither affine
saturation nor primitive connectedness supplies that producer. The
reviewed scope passes; no arbitrary-source mu bound is established.
