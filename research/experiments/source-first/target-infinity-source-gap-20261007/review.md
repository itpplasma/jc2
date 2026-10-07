# Independent reconstruction of the target-infinity source gap

VERDICT: PASS

REVIEWED SCOPE: For the literal polynomial Keller source with mu>1, every
prime over the fixed target line at infinity, and every polynomial source
frame, the maximum coordinate pole satisfies `m>=2e+2`. The common-frame
norm/Chau composition gives the stated larger infinity excess and field-degree
bound. The changed positive-weight cofactor adapter and mixed noncancelling
equality test are independently reconstructed below. This does not exclude
the remaining strict-cancellation profiles or complete JC2.

FIRST BAD BRIDGE: none within that scope. No individual-output hypothesis
`wt(P)>L0` is used in the new cofactor argument.

## Frozen input and checks

Read base: `b0cff7f5d137e4a28d98352b42fe715719d43ddb`, verified to exist.
Reviewed candidate SHA-256:
`d31438248d6ba1826b780c30a10114188e5e1ba8690bf5b1dd0701d6997d944b`.
Before reconstruction its bytes matched `freeze.json`; the prescribed no-index
patch reproduced
`7c4f207c666b722f542e25d4fdb041ba8b870042b22034814efa51c03c342dbc`.
All five review-dependency files agree with their committed blobs at that base.
The earlier weighted-source, cofactor, and norm proofs and reviews were read
at their exact recorded scopes. Their status labels do not replace checking
the changed hypotheses here.

The checker passes all 176 exact controls. I also independently reconstructed
the small-output-weight actual automorphism

    h=X+Y^2, P=h, Q=h+Y, J(P,Q)=1.

With weights (2,1), both output tops have weight 2, at most L0=3. The actual
Euler field with alpha=1,beta=2,lambda=3 has

    K=-(1/2)h^2-2XY-Y^3, wt(K)=4,
    T=(1/2)Yh, H_h(T)=-(1/2)h.

Thus this control directly exercises the changed threshold. Its shear gives
`P=X'`, `Q=X'+Y`; it has mu=1 and is excluded by the theorem's hypothesis.
No finite regression is used as a universal proof.

## 1. Fixed target data and elementary source facts

In any polynomial source frame, the target functions P,Q remain the same
elements of L. At a prime W over the generic fixed target infinity divisor,
both have order -e. Finite separability and the local coordinates
`u=1/P,z=Q/P` give target volume order -2e-1; the SAME nonzero constant
Jacobian gives that order for the source volume. A polynomial source
automorphism changes that form only by a nonzero constant, so these facts
hold in every transported frame and include e=1.

At least one source coordinate is polar because the outputs are polynomial
and polar. A generic invertible linear adaptation makes both coordinates have
the common maximum m. Their wedge has order at least -2m-1, so m>=e.
If equality held, the leading coefficient ratio would have nonzero derivative
and be nonconstant. W would be centered at the generic source infinity line;
dominating that line's DVR in the same function field forces the normalized
line valuation, with m=1. The poles of P and Q would then be their ordinary
degrees, both equal to e=1. The pair would be an affine automorphism, giving
mu=1. Thus m>e in every frame under the stated hypothesis.

Also neither output belongs to C[Y] in any polynomial source frame. If
`P=phi(Y)`, the full polynomial identity
`-phi'(Y) Q_X=kappa` makes both factors nonzero constants. This yields
`P=aY+b`, `Q=cX+psi(Y)`, a triangular polynomial inverse, and mu=1.
The same applies after interchanging outputs. This step retains the whole
source polynomial ring; a local unit condition would not suffice.

Since m>e, the leading wedge term in the equal-pole linear frame vanishes.
The leading ratio is therefore constant in the one-variable residue field
(a nonzero residue derivation has constant field C). Subtracting that constant
multiple gives `v(X)=-M`, `v(Y)=-n`, M=m,n<M. The general wedge bound is
`v(dX wedge dY)>=-M-n-1`, even if n=0 or n<0. Comparison with -2e-1 gives
`M+n>=2e`. All these are actual normalized integer valuations.

## 2. Positive-pole producer for both tops

Suppose M>n>0, with primitive weights `(p,q)=(M/g,n/g)`, p>q. If
`M+n=2e`, the leading wedge is nonzero. Its coefficient makes
`b^p/a^q` nonconstant, for the leading coefficients a,b. A homogeneous
polynomial is a base monomial times a polynomial in `Y^p/X^q`; evaluating
the latter at a nonconstant residue is injective over C. Thus each output's
actual pole equals its positive weighted degree, which is e. Since M>e,
neither output could contain X, contrary to the full nonzero Jacobian.
Therefore `M+n>2e`, and the leading wedge vanishes. It gives
`b^p/a^q=c in C*`.

Every output must involve X by the preceding noninvertibility argument, hence
has (M,n)-weighted degree at least M>e. Its leading evaluation must vanish
to have actual pole e. The kernel of homogeneous evaluation is the irreducible
binomial `B=Y^p-cX^q`; therefore both output tops contain B. In primitive
weights each top weight is at least pq. Consequently their sum exceeds
L0=p+q, including p=2,q=1. Their highest Jacobian bracket vanishes.
Weighted Euler and this zero bracket give

    P_top=c1 h^a0, Q_top=c2 h^b0,
    s=a0+b0, sD>L0, D=wt(h),

where h is the common primitive factor product with gcd-one multiplicities.
It contains B; no squarefreeness or monicity is assumed. Extracting h from
one top and using factor valuations for the other justifies the integer
exponents and all common factors.

## 3. Changed cofactor adapter, without an individual threshold

The actual field in the candidate, with alpha=a0,beta=2b0, has
`E(P)=alpha P`, `E(Q)=beta Q`. Contracting with
`dP wedge dQ=kappa dX wedge dY` proves `div E=lambda=alpha+beta`.
Polynomial integration on the whole source gives
`E=H_K+lambda X partial_X`. Its top scalar is
`eta=c1 c2(alpha b0-beta a0)/(kappa s)`, nonzero since the numerator
contains `-a0 b0`. Thus `K_top=eta h^s` has weight sD>L0.
The linear drift has lower weight and does not cancel this top.

For exact cofactor bookkeeping one may absorb eta into h by a scalar s-th
root over C. Alternatively, with h unscaled the first cofactor equation has
an extra divisor eta in its coefficient, and multiplying T by eta gives the
candidate's displayed coefficient. Either convention gives precisely the
existence asserted in (5), without changing its pole support or nonvanishing.
This is scalar normalization of the proof, not a source field root.

Here is the forced-row argument at the new threshold. For a rational
homogeneous kernel term f of weight w, weighted Euler gives
`df/f=(w/D)dh/h`. Gcd-one factor multiplicities force D to divide w,
including negative w, and f is a constant power of h. Expand the exact
formal root `K^(1/s)` after scalar normalization. For F=P, its top weight
is N=a0D, which need not exceed L0. Subtract kernel powers from F while
the residual top weight exceeds `N-(sD-L0)`. The leading H_K bracket there
would exceed the forcing weight N, so each such top is a kernel term. There
are only finitely many integer weights above the forced row. Negative powers
and zero-weight constants are permitted in this formal subtraction.

Because these root powers are exact H_K first integrals, the residual satisfies
`H_K R=(alpha-lambda X partial_X)P`. Dividing its weight-N row by the
appropriate power of h gives a rational U of weight L0 with poles only on h:
`sH_h(U)=alpha h-lambda a0 Xh_X`. Weighted Euler and subtraction of the
specified XY term give (5). This argument requires sD>L0, not N>L0.
It accounts for the lower Hamiltonian terms and does not assume the residual
is itself an eigenfunction.

At a factor f of h of multiplicity l, write a possible pole as
`h=f^l g`, `T=f^-k t`. Along the generic smooth part of f, H_f is a nonzero
multiple of the weighted Euler field. Homogeneity gives the first bracket
coefficient proportional to `l L0+kD`; it is nonzero and occurs at f-order
`l-k-1<l`. It cannot equal C0h, even for coordinate-axis or repeated
factors. Thus T has no pole, and its only possible denominator factors were
in h. It is a polynomial of weight L0.

Now `lambda=a0+2b0>s` and `sD>L0` imply `lambda D>L0`, hence
`C0=(a0/s)(1-lambda D/L0)` is nonzero. This is the needed new producer;
the old implication from an individually large output is not used.

For coprime p,q>=2 the only polynomial monomial of weight L0 is XY.
Its diagonal Hamiltonian, together with h's weighted degree, would determine
one exponent pair, making h a monomial, contradicting B. The zero T case
is already excluded by C0!=0. Hence q=1.

For q=1, `T=A XY+B0 Y^(p+1)`. If A=0 its Hamiltonian is nilpotent on
the finite weight-D polynomial space and has no eigenpolynomial with nonzero
eigenvalue, contrary to (5). Thus A!=0. Completing the product with
`X'=X+(B0/A)Y^p` diagonalizes the field. Weight and eigenvalue fix one
monomial of h in X',Y. Its original binomial factor forces
`h=constant Y^u(X-c0Y^p)^v`, u>=0,v>=1,c0!=0, where c0 is the inverse
of the leading-relation constant c. This supplies an actual polynomial shear.

Its inverse is `X=X'+c0Y^p`; its Jacobian is one. The leading relation
cancels in X', while Y still has pole n<M, so the maximum strictly drops.
The old top contains a pure Y term of degree `D=u+pv`. Positive weights
(p,1) bound ordinary degree by weight, so both old ordinary output degrees
are exactly a0D,b0D. The sheared top degrees are a0(u+v),b0(u+v), strictly
smaller because p>=2,v>=1. Every lower-weight term retains lower weight
under the shear and cannot restore either old degree.

## 4. Source transport and the mixed equality test

Treat the shear as a change of source coordinates. P,Q remain the same
functions of L; their polynomial expressions change by the explicit inverse.
R,S,L,A,W and the fixed target compactification retain their identities, and
e,f and output poles -e are unchanged. In active notation
`F_new=F_old composed with phi^-1`; both inverse compositions and any
noninvertibility certificate transport through phi. Each subsequent Euler
field can be constructed afresh from the transported pair; no extension of
the old field to the normalizer is assumed.

Re-adapt linearly whenever necessary, preserving the new maximum and degrees.
While both coordinates are polar the proved shear strictly lowers the positive
integer maximum. This cannot continue indefinitely, and every frame still has
m>e. Consequently an actual source must reach a polar X and regular Y,
or an earlier contradiction would already exclude it.

If Y has valuation zero and nonconstant residue, the highest X-degree of a
polynomial evaluates with a nonzero polynomial coefficient at that residue.
Its pole is therefore a multiple of M, or it is regular. The pole e of an
output with 0<e<M is impossible. The residue is constant, so translation
gives `v(Y)=a>0`; the wedge bound is `M-a>=2e`.

If equality holds, the leading wedge is nonzero. With
`p=M/g,q=a/g,g=gcd(M,a)`, its coefficient implies that
`Z=a_X^q a_Y^p` has nonzero residue derivative, hence is transcendental over
C. A finite mixed-homogeneous polynomial is a base monomial times a polynomial
in `X^qY^p`. Evaluation at Z is injective. This uses only the finite actual
tops, not a finite-dimensional assertion about the mixed-weight space.

Thus each output's top mixed weight is e. The bracket of the two tops has
weight `2e-(M-a)=0`; every bracket with a lower part has negative weight.
The SAME whole-source constant Jacobian consequently forces
`J(P_e,Q_e)=kappa`. Neither top contains a constant or linear monomial,
because e is different from 0,M,-a. Their gradients vanish at the actual
source origin (X,Y)=(0,0), contradicting kappa!=0. If a numerical lattice
profile has no weight-e monomial at all, injectivity already contradicts the
existence of a polynomial output with pole e; no omitted profile is rescued.

Therefore `M-a>=2e+1`, and a>=1 gives final `M>=2e+2`. The initial
maximum m is at least that final value because all intervening shears decrease
it and linear changes preserve it. This proves the assertion for every
original polynomial source frame, without a minimum-degree assumption.

## 5. Common-frame composition and controls

In the ORIGINAL frame, apply this result separately to every W in the same
target normalization. The previously reconstructed exact budget and degree
formula are `d=mu+eta+S` and `mu=sum e_W f_W`. Hence

    eta=sum f_W(m_W-e_W)>=mu+2 sum f_W>=mu+2.

The norm/Chau packet gives `S>=r B_tau` in this same frame and target basis.
Therefore `d>=2mu+2+r B_tau`, proving the floor bound and, since r>=1,
B_tau>=3, `d>=2mu+5`. Optimized W-dependent degrees are never summed.
The classical Chau parameter covering degree and all missing/retained prime
markings retain the preceding packet's scope. No sibling Euler-characteristic
formula or nonlinear target optimization enters this calculation.

The triangular degree-two/three controls establish the need for mu>1. They
have e=1 and maximum 2 or 3. In a polynomial inverse frame any automorphism
even has maximum e=1. Unrestricted-degree two-shear controls preserve all
inverse identities and the target-infinity volume. Their larger original
maxima are not evidence for the theorem on mu>1 sources.

The mixed-equality monomial host has actual inverse
`x=U^5/V^2,y=V/U^2`, top weight e=1 for (M,-a)=(3,-1), and nonconstant
whole-source Jacobian `x^2y^6`, which vanishes at the source origin. Its
boundary Jacobian is the residue unit z^2; that local unit cannot replace
the constant polynomial identity. The host tests the exact missing hypothesis
of the equality argument, not the full etale-source normalization premises.

REPLACEMENT ARGUMENT: none needed. Scalar normalization of the cofactor row
above makes its coefficient convention explicit without changing the claim.

CONDITIONAL SUFFIX THAT SURVIVES: The local gap and its stated global budget
hold under the literal source hypotheses. Further deductions need information
about the surviving strict mixed-cancellation profiles and unbounded d.

UNNECESSARY DEPENDENCIES: Individual output weight above L0, monicity, one
ordinary leading line, ramification e>1, a mixed cofactor classification,
extension of E to A, target-coordinate-minimum, and source-degree minimality
are unnecessary. The factor 2 in beta is convenient; any larger-than-one
relative multiplier preserving the nonzero top and coefficient would suffice.

NON-CLAIMS: No simultaneous optimized frame, polynomial inverse, upper bound
on d, complete boundary classification, JC2 closure, or promotion is supplied.
The conclusion remains restricted to mu>1 and the whole polynomial source;
localized frames with no literal origin cannot support its equality argument.

REOPENING CONDITION: Prove new same-source input on strict mixed cancellation
or the remaining global degree/field-degree profiles. Neither iterating the
accepted shear nor relabeling the infinite mixed cofactor space supplies that
missing producer.
