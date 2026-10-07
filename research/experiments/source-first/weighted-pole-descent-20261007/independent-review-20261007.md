# Independent reconstruction of the weighted-pole chain

VERDICT: PASS

REVIEWED SCOPE: Sections 3–6 establish the fixed-frame bounds (A),(B), the
positive-pole divisibility restriction (C), actual shears lowering both output
degrees and the maximum pole order, and finite E-dependent mixed-sign source
normalization (D). The local carrier facts and section 7 stopping controls are
included. Section 6a remains conditional on the sibling geometric identities;
this review checks only its algebraic substitution. No inverse or JC2 closure
is accepted.

FIRST BAD BRIDGE: none in that scope. In particular the actual-source Euler
adapter and its first rational cofactor row have been independently derived,
rather than supplied as an assumed producer.

## Frozen input and reconstruction evidence

Audited base: `f98d308de0b668407e0e1146de8da3b29ee33974`.
Reviewed `result.md` SHA-256:
`4b273344871cf94f650def73a11facf47c588924be6645ea63b879203e98e7be`.
The working bytes agree with the exact committed blob. The original historical
read/integration bases printed in the candidate are provenance, not the base
of this independent audit.

I read the immutable target, the mathematical source/computation contracts,
the entire candidate in bounded sections, the marked-Hamiltonian review,
the weighted-cofactor source calculation and weighted-descent proof, and its
review. The cited cofactor source, weighted descent, weighted review, marked
review, and checker all agree with their blobs at the audited base. Their
acceptance labels were not used in place of reconstructing the needed proof.
Only the abstract positive-weight calculation is imported from the older
one-line packet; its ordinary-leading, monicity, and separated-W inverse
branches are not hypotheses here.

After mathematical reconstruction I reran `check.py`: all 435 exact
regressions passed, including genuine automorphisms and four inverse
compositions. Its reviewed SHA-256 is
`2c713896a5789b2c4b3444ac6a417d132438da9678c691ae1043b0e68af580d6`.
I also independently checked repeated binomial and axis poles, and the genuine
automorphisms `B=X-3Y^p`, `G=Y+B^2`, `H=B+G^2`, for p=2,5. Their Jacobian
is -1 and the displayed source shear lowers degrees `(4,8)->(2,4)` and
`(10,20)->(2,4)`. These controls do not possess missing primes and are not
surrogates for the geometric hypotheses. Universal conclusions below follow
from the written reconstruction, not those finite tests.

## 1. Actual prime, linear adaptation, and exact derivative order

For the full finite normalization A, an actual missing height-one prime E
maps onto a target curve. Its residue extension is finite separable over that
curve's function field. At its generic point a transverse target equation
pulls back as `t^e` times a unit, while a separating tangential parameter has
unit tangential derivative. Thus the target volume has order e-1, including
e=1. The SAME constant nonzero Keller Jacobian identifies this with the source
volume order. This is not valid for an arbitrary nonconstant-J control.

At least one of P,Q has nonconstant residue, since a finite map cannot send
the whole divisor to a point. At least one original coordinate has a pole:
if both were regular in the DVR, the rational inverse inclusion to the source
plane would extend over it, placing its center inside the source open. Thus
M>0. If both coordinates have order -M, their leading wedge coefficient is
`-M(ab'-a'b)` at the negative order `-2M-1`. It must vanish. A nonzero
separating residue derivation has constant field C, so b/a is constant.
Subtracting that multiple gives an invertible linear change with
`v(X)=-M`, `v(Y)=-n`, n<M. All ordinary output degrees and M are preserved.

For a varying constant target combination G, `v(G)=0`, `G_z` is a unit,
and `G_t` is regular. Choose a complementary constant target combination to
retain a polynomial Keller mate. The contraction formula gives
`H_G=t^(1-e) sigma^-1(G_z partial_t-G_t partial_z)`, up to a constant unit
from the linear source change. Applied to X, its normal term has order
`-M-e`; its tangential competitor has order at least `-M-e+1`.
Consequently `H_G(X)=G_Y` has the exact order `-M-e`, not just a bound.
There is no ramified-only assumption here and no cancellation of that term.

## 2. Proper-power lemma and elementary fixed-frame bounds

For positive integer weights u,v, suppose `W=deg_w G>max(u,v)`.
Choose a polynomial mate of minimum positive weight V. It exists because
there is a mate and positive integer weights are well ordered. Since
`W+V-u-v>0`, the highest Jacobian bracket vanishes. Weighted homogeneity
and that bracket imply `H_V^W=c G_W^V` by weighted Euler or logarithmic
differentials. If the factor multiplicities of G_W had gcd one, factor
valuations would force W to divide V. Then H_V is a constant multiple of
`G_W^(V/W)`; subtracting the corresponding power of G retains the nonzero
Jacobian and strictly lowers the mate's positive weight, a contradiction.
Thus G_W is a proper power. This argument concerns polynomial mates and does
not assume monicity, a one-line top, or a minimum for mixed-sign weights.

The exact derivative order excludes degree one. For ordinary weights every
nonlinear varying G therefore has proper-power top G_d. The monomial X^d
cannot occur: among all monomials of degree at most d it alone would have
the smallest valuation -Md because n<M. Hence Y divides G_d, and its
multiplicity is at least two. When n<=0, derivatives of G_d and of every
lower part have pole bound at most `M(d-2)`. Comparing with the exact order
`-M-e` gives `e<=M(d-3)`. This also covers n=0.

For positive poles, `0<n<M`, the source-volume coefficient at order
`-M-n-1` must vanish, giving `b^p/a^q=c in C*`, where
`p=M/g`, `q=n/g`, `g=gcd(M,n)`. Leading evaluation of weighted homogeneous
polynomials has kernel generated by the irreducible binomial
`B=Y^p-cX^q`; this follows by grouping monomials according to the ratio
`Y^p/X^q`. Coprimality gives irreducibility over C. The derivative monomial
bound implies `W>=M+n+e>M+n`, so the positive-weight mate lemma applies.
G_W vanishes in leading evaluation, contains B, and its multiplicity r is
at least two.

Write `G_W=B^r C`. Ordinary degrees of products add, so
`deg C<=d-rp`; its weight is at most `M deg C`. Therefore
`W<=Md-rM(p-q)` and `rp<=d`. The highest derivative still contains
`B^(r-1)` and has zero leading evaluation; derivatives of lower-weight
parts have strictly smaller weight. Integral valuation gives
`v(G_Y)>=-W+n+1`. Combining with the exact derivative order proves

    e<=W-M-n-1<=M(d-3)-n-1,  2p<=d.

The extra unit of strict loss is justified by integral valuation; it is not
assumed from a numerical support test. Both assertions remain valid at e=1.

## 3. Whole-source Euler adapter and the forced rational cofactor row

For descent choose `(G,H)=(P,Q)` or `(Q,P)` with G varying, retaining both
original outputs. Their weighted tops commute because the highest bracket
weight is positive. Extract from G_top its primitive factor product h
(gcd-one multiplicities), with weight D. The homogeneous kernel argument
below makes `G_top=c1 h^a`, `H_top=c2 h^b`, a,b positive integers.
Set `alpha=a`, `beta=2b`, `lambda=alpha+beta`. The candidate's polynomial
vector field E satisfies `E(G)=alpha G`, `E(H)=beta H` by the exact Jacobian
identity. Contracting with `dG wedge dH=kappa0 dX wedge dY` gives
`div E=lambda`. Polynomial integration consequently gives
`E=H_K+lambda X partial_X`; no inverse of the polynomial map or extension
of E to A is used.

The leading coefficient of K is
`eta=c1 c2(alpha b-beta a)/(kappa0(a+b))`, nonzero because
`alpha b-beta a=-ab`. Thus `K_top=eta h^(a+b)` and its weight exceeds
`L0=p+q`. Normalize this scalar by rescaling h with an `(a+b)`-th root of
eta over C; do not rescale the already constructed field while keeping its
cofactors fixed. Factor multiplicities and D are unchanged. In the following
write `K_top=h^s`, s=a+b. Both exact eigenvalue ratios lie in (0,1).

For a nonzero rational homogeneous f of weight M in `ker H_h`, weighted
Euler gives `df/f=(M/D)dh/h`. Thus `f^D=c h^M`. At every irreducible factor
of h, `D v_f(f)=M v_f(h)`. Gcd-one multiplicities force D to divide M,
including negative M, and `f=c' h^(M/D)`. Weight zero gives a constant.
This reconstructs the primitive/common-factor step without squarefreeness.

In the rational weighted completion let `Aroot=K^(1/s)`, with top h.
Its coefficients and integer powers have poles only on h. They are exact
formal first integrals of H_K. For a polynomial eigenfunction F with
`F_top=c h^a0`, put `N=a0 D`, `Delta=sD-L0>0`. Subtract appropriate
constant powers of Aroot from F. At each residual weight above `N-Delta`,
the leading H_K bracket would have weight above N, so it must vanish and
is a kernel power by the preceding argument. Subtracting that exact root
power lowers the residual top; only finitely many integer weights are involved.

For the resulting residual R, the exact identity is
`H_K R=(rho-lambda X partial_X)F`. Its row of weight N gives
`R_(N-Delta)=c h^(a0-s) U`, with rational U of weight L0 and poles only
on h, and

    s H_h(U)=rho h-lambda a0 Xh_X.

The zero row is allowed. Using weighted Euler and subtracting
`lambda a0 q XY/(s L0)` gives the candidate's T and
`H_h(T)=C0 h`, `C0=(rho-lambda a0 D/L0)/s`.
This derivation accounts for every lower Hamiltonian term. It never treats
the residual as an eigenfunction or the formal root as a source coordinate.

## 4. Pole removal and the integer slope

At an irreducible factor f of h of multiplicity m, suppose T has a pole of
order k>0. Write `h=f^m g`, `T=f^-k t`, with g,t units at f. Their weights
are `D-m deg_w f` and `L0+k deg_w f`. Along the generic smooth part of f,
H_f is a nonzero multiple gamma of the weighted Euler field: both are
nonzero tangent fields on the one-dimensional weighted-homogeneous curve.
This applies also to f=X and f=Y. The first coefficient of H_h(T) at
f-order `m-k-1` is

    m g H_f(t)+k t H_f(g)
      =gamma g t (m L0+k D).

It is nonzero by positivity. Its order is less than m and cannot match
C0 h, even when C0=0. Thus T has no divisorial pole. Its only possible
denominators were factors of h, so T is a polynomial of weight L0.

For coprime p,q>=2, XY is the only such monomial. A nonzero multiple of
XY makes h an eigenpolynomial for a diagonal field; that eigenvalue and the
weighted degree determine a unique exponent pair, hence h is a monomial.
This contradicts its binomial factor. If T=0, then
`rho/lambda=a0 D/L0`; for F=G this is greater than one. Thus q=1 and n
divides M.

For q=1, `T=A0 XY+B0 Y^(p+1)`. The zero case is excluded as above.
If A0=0, H_T is a nonzero multiple of `Y^p partial_X`, nilpotent on the
finite positive-weight space. Its eigenpolynomial h must lie in C[Y], again
contradicting the binomial. Otherwise `X'=X+(B0/A0)Y^p` diagonalizes H_T.
The weighted degree and eigenvalue again determine a unique monomial in
X',Y. The actual binomial factor forces
`h=constant Y^u(X-c0Y^p)^v`, u>=0,v>=1,c0!=0, and `c0=1/c` for the
leading-evaluation constant in B. This exact normal form supplies the shear.

## 5. Strict drops, transport, termination, and remaining scope

With `X'=X-c0Y^p`, the leading relation at E cancels, so `v(X')>-M`.
Y retains pole order n=M/p<M, hence the new maximum is strictly smaller.
Here p>=2. The top h contains a nonzero pure `Y^D` term, `D=u+pv`.
For weights (p,1), ordinary degree is at most weight. Therefore the OLD
ordinary degrees of the two outputs are exactly aD,bD, without monicity.
After the shear their top ordinary degrees are a(u+v),b(u+v), strictly
smaller. Every lower-weight term stays lower weight and has ordinary degree
below its old output degree. Thus both degree drops are strict.

The passive coordinate change has inverse `X=X'+c0Y^p`, determinant one,
and leaves the functions P,Q and the rings R,S,L,A and E intact. In active
notation, if phi denotes the new coordinate map, the new target expression
is `F_new=F_old composed with phi^-1`; an inverse would transport as
`F_old^-1=phi^-1 composed with F_new^-1`. Both inverse compositions and
noninvertibility transport by these exact identities. No rational root or
unproved descent is involved.

Re-adapting linearly preserves the new degrees and maximum. While both
coordinates are polar the same proof applies afresh, choosing an original
output whose residue varies. A positive integer maximum strictly decreases,
so repetition terminates. At least one coordinate still has a pole because
E is missing. If the regular coordinate has valuation zero and nonconstant
residue, its wedge with the polar coordinate has a nonzero negative-order
leading term, contradicting volume order e-1>=0. Its residue is therefore
constant; translating it gives positive valuation. This proves the finite
E-dependent mixed-sign normalization and its final application of (A).

The section 7 controls and stopping distinction are sound. Its two-chart
non-Keller surface is smooth and projective with finite fibers, hence is the
full normalization; its index is a whereas source volume order is 2a-2,
accounted for by Jacobian valuation 1-a. At a=1 nonsingularity follows from
the displayed Bezout identity, but a Keller mate is impossible after undoing
the shear because `s^2 y` has a simple top factor. Mixed-sign weights retain
infinitely many monomials `XY(X^qY^p)^j` at the cofactor weight, so the
positive-weight finite classification is unavailable there. The polar pivot
is only a proposed producer, not a proved exclusion.

REPLACEMENT ARGUMENT: none needed. The explicit scalar normalization and
formal-root reconstruction above spell out legitimate steps in the candidate.

CONDITIONAL SUFFIX THAT SURVIVES: Section 6a's substitution is algebraically
correct under its displayed sibling identities: combining
`A<=(d-3)S-Bsum`, `A>=mu`, and `S=d-mu-eta` gives (11). Those geometric
identities and their common generic frame are not accepted here. E-dependent
nonlinear descent frames cannot be combined in that global formula.

UNNECESSARY DEPENDENCIES: The cofactor contradiction uses the varying output
G alone after the actual pair constructs E; both outputs are retained for the
degree descent. Neither monicity, one ordinary leading line, ramification
e>1, extension of E to A, nor an inverse criterion is needed.

NON-CLAIMS: No simultaneous frame for all missing primes, polynomial inverse,
or elimination of the mixed-sign residual follows. A source-degree-minimal
hypothetical pair excludes the positive-pole situation because both degrees
drop, but the remaining mixed-sign class persists. The global sibling geometry,
novelty, ledger acceptance, integration, and promotion are outside this review.

REOPENING CONDITION: A continuation needs a new same-source producer excluding
the mixed-sign residual or strengthening its unavoidable features. Another
positive-weight cofactor classification, finite regression, or repeated source
shear does not supply that missing implication.
