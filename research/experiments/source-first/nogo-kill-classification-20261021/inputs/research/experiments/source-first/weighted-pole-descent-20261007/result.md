# Weighted pole bounds, an actual source descent, and the mixed-sign stopping point

2026-10-07. Frozen read base: `36865a4f0b0f098f57dd7537ef8ee08257852726`.
Concurrent integration base: `61bdb1a24a326e216714bb3282cde28a5374ca4d`.
Status: AUTHOR-PROOF / AUTHOR CONTINUATION; fresh independent reconstruction
is pending. This is not an independent review of this author's earlier packet.
No shared theorem, unrestricted inverse, or counterexample is promoted.

## 1. Question and result

Keep ONE actual carrier

    R=C[P,Q] subset A subset S=C[x,y], L=Frac(S), J(P,Q)=kappa in C*,

where A is the full normalization of R in L. Fix an actual missing prime E
of Spec(A) outside the source plane. Its valuation v is normalized, its normal
ramification index is e>=1, and

    M=max(0,-v(x),-v(y))>0, v(dx wedge dy)=e-1.

Every assertion includes missing unramified primes. A constant invertible
linear source change, preserving M and ordinary output degrees, gives X,Y
with v(X)=-M, v(Y)=-n, n<M. For every constant target linear combination G
with nonconstant residue at E, put d=deg G.

**A. Fixed-frame bound.** In these circumstances

    e <= M(d-3).                                                   (A)

If 0<n<M, put g=gcd(M,n), p=M/g, q=n/g. The stronger elementary bounds are

    e <= M(d-3)-n-1,                 2p <= d.                      (B)

Thus (A) strengthens the earlier `e<=M(d-2)-1`, without an inverse criterion
as an unproduced premise. It improves or equals the earlier multiplicity bound.
The degree and M in (A) are those of the ORIGINAL source frame, since the
initial affine-linear adaptation preserves them.

**B. Further same-source restriction and finite descent.** Adapting the
reviewed abstract weighted-cofactor theorem below gives

    0<n<M  ==>  n divides M.                                      (C)

In this positive-pole case a genuine polynomial source shear lowers both
ordinary output degrees AND the maximum coordinate pole order. Repetition is
finite and puts this E into a polynomial source frame with

    v(X)=-M'<0, v(Y)>0, e<=M'(deg G'-3).                           (D)

The source automorphism may depend on E. This does NOT give one simultaneous
frame for all missing primes. The functions P,Q, R, L, A and the marking of E
are unchanged; their expressions and ordinary degrees are transported.

**Stopping point.** The mixed-sign case (D) still allows e>0. The positive-
weight cofactor proof does not close there. No next source-forced restriction
is proved. Section 7 identifies precisely what breaks and proposes a global
pivot, rather than an automatic longer degree/valuation cascade.

## 2. Evidence and reconstruction scope

Read at the frozen base:

- `research/experiments/source-first/coupled-mate-gap-20261007/result.md`,
  especially sections 3--5. I reconstructed its argument and found no defect
  within its stated scope. This is AUTHOR SELF-CHECK, not independent acceptance.
- `research/experiments/source-first/marked-hamiltonian-degree-bound-20261005/`
  `result.md` and `review.md`: the exact derivative order, source adapter and
  full finite hosts. The arguments needed for (A),(B) are reproduced below.
- `research/jobs/W16_GLOBAL/algebra/global-obstruction-descent/`
  `global-leading-cofactor-20261001/result.md`, `weighted-descent.md` and
  `weighted-review.md`. The latter records an independent PASS WITH SCOPE.
  We use the ABSTRACT weighted cofactor calculation, not an assumed one-line
  ordinary-leading case or its monicity hypotheses. Section 5 constructs the
  new actual-source adapter explicitly and reproduces the needed calculation.
- `research/jobs/B0/failure-synthesis-20261003/result.md` and
  `research/experiments/cross-library/off-fibre-critical-budget-20261005/`
  `result.md`, sections 1--2: global source restrictions cannot be replaced by
  a total critical length or an unsigned conductor inequality.

The weighted leading-form and cofactor mechanisms are credited to the existing
library, not claimed as newly invented. The contribution is their actual-
missing-prime coupling, the fixed-frame sharpening, the explicitly transported
finite descent, and the located stopping point. The focused repository search
is not a literature-wide novelty audit. An external search located the related
GGV 1605.09430 and Makar-Limanov 2106.06869 abstracts; no theorem from either
abstract is used, and no literature registry or acceptance is changed.

## 3. Elementary ingredients, with the actual source retained

Write the completed generic chart as

    dx wedge dy=t^(e-1) sigma dt wedge dz, sigma a unit.

The residue field is a one-variable function field over C; a separating
residue derivation has constant field C. At least one output has nonconstant
residue, because E maps finitely onto a target curve. At least one source
coordinate has a pole, since otherwise the inverse inclusion into the source
plane extends over the DVR and E is not missing.

If x,y both have order -M, with leading coefficients a(z),b(z), the coefficient
of t^(-2M-1) in their wedge is -M(a b'-a' b). Its vanishing forces b/a in C.
Subtract that constant multiple to obtain X,Y with orders -M,-n and n<M.
If the original orders differ, simply choose the more polar coordinate as X.
These are genuine invertible linear source changes.

G has v(G)=0, with G_z a unit and G_t regular. Contraction with the source
volume gives, up to a nonzero constant from the source change,

    H_G=t^(1-e) sigma^(-1)(G_z partial_t-G_t partial_z),
    H_G(X)=G_Y,                 v(G_Y)=-M-e.                       (1)

The leading normal derivative of X is nonzero and its tangential competitor
has strictly higher order. In particular G cannot have degree one here.

**Positive weighted mate lemma.** Let u,v be positive integer source weights
and W=deg_(u,v) G>max(u,v). If G has a polynomial Keller mate, its weighted
highest part G_W is a proper power. Indeed choose a mate H of least positive
weighted degree V. The highest Jacobian degree W+V-u-v is positive, so
J(G_W,H_V)=0. Weighted Euler gives H_V^W=c G_W^V. If the multiplicities of
G_W's irreducible factors had gcd one, then W divides V and
H_V=c' G_W^(V/W). Subtracting c' G^(V/W) gives a polynomial mate of smaller
weight, a contradiction. Positive weights supply the well-founded minimum.
No such minimum is silently assumed for mixed-sign weights.

Taking u=v=1 shows every nonlinear G has a proper-power ordinary top G_d.
The term X^d cannot occur: it would uniquely have valuation -Md among all
terms, contradicting v(G)=0. Hence Y divides G_d with multiplicity r>=2.
When n<=0, every monomial of (G_d)_Y has pole bound at most M(d-2), as does
the derivative of every lower homogeneous part. Equation (1) proves

    e<=M(d-3)                        when n<=0.                   (2)

This includes n=0, and rules out d<=3 wherever this G varies on E.

## 4. Positive poles: repeated binomial cost and strict derivative loss

Now 0<n<M. Put g=gcd(M,n), p=M/g, q=n/g and use weights (M,n).
Let W=deg_(M,n) G. From (1) and the monomial derivative bound,

    W>=M+n+e > M+n.                                               (3)

Write X=a(z)t^(-M)+..., Y=b(z)t^(-n)+.... The volume coefficient of
order -M-n-1 is -M a b'+n a'b. Its vanishing implies
b^p/a^q=c in C*. Thus the kernel of leading evaluation on weighted
homogeneous polynomials is generated by the irreducible binomial

    B=Y^p-c X^q,                    wt(B)=Mn/g=Mq.                (4)

For completeness, a homogeneous polynomial is a monomial times a polynomial
in Y^p/X^q. Evaluating that ratio at c shows divisibility by B, and coprimeness
of p,q makes B irreducible. The leading evaluation of G_W is zero because
v(G)=0 and W>0. Thus B divides G_W. The positive weighted mate lemma, applicable
by (3), makes its multiplicity r_w at least two.

Write G_W=B^r_w C. Since deg B=p and degree of products adds,

    deg C<=d-r_w p,
    W-r_w Mq = wt(C)<=M deg C,
    W<=Md-r_w M(p-q),                 r_w p<=d.                  (5)

Every term of (G_W)_Y vanishes in leading evaluation, since it still contains
B^(r_w-1). Every derivative of a lower-weight term also has strictly smaller
weight than W-n. The valuation is integral. Consequently

    v(G_Y)>=-W+n+1,
    e<=W-M-n-1
      <=M(d-1)-n-r_w M(p-q)-1
      <=M(d-3)-n-1.                                               (6)

Together with r_w>=2, this proves (B), hence the universal (A).
The full support refinement in the middle of (6) can be retained when known.
It does not require the other output's residue to vary.

Example of the delta, NOT a Keller realization: M=3,n=2,d=6 with ordinary
Y-multiplicity six was allowed up to e=9 by the previous multiplicity bound.
Equation (6) allows at most e=6. The next section also excludes e=1 for that
same pole ratio. Numerical profiles permitted by one bound need not have
survived every other theorem in the repository.

## 5. The reviewed cofactor input and a new actual-source adapter

Here use primitive weights (p,q), L0=p+q. For (C) and the simultaneous
decrease of the ORIGINAL two output degrees, take (G,H)=(P,Q) or (Q,P),
ordered so G varies on E; do not mix the target basis in this descent.
Then J(G,H)=kappa0 in C*. The bounds in sections 3--4 still apply to every
varying constant target linear combination separately.
By (3), deg_w G>L0; deg_w H>0. Their weighted tops commute under the
Jacobian bracket, so

    G_top=c1 h^a, H_top=c2 h^b, a,b>=1,

where h has gcd-one irreducible-factor multiplicities and positive weight D.
It contains the binomial in (4). Choose alpha=a, beta=2b, lambda=alpha+beta,
and form on the WHOLE source

    E_X=(alpha G H_Y-beta H G_Y)/kappa0,
    E_Y=(-alpha G H_X+beta H G_X)/kappa0.

Then div E=lambda, E(G)=alpha G, E(H)=beta H. In particular both eigenvalue
ratios lie in (0,1). Polynomial integration gives

    E=H_K+lambda X partial_X,
    K_Y=E_X-lambda X, K_X=-E_Y.

Since alpha*b-beta*a=-ab!=0, no leading cancellation has been assumed:

    K_top=[c1 c2 (alpha b-beta a)/(kappa0(a+b))] h^(a+b),
    deg_w K=(a+b)D>L0.                                            (7)

Nothing here asserts E preserves A. Only its global polynomial action on S
and its two exact polynomial eigenfunctions are used. The freedom in alpha,
beta is deliberate; choosing them proportional to a,b would lose (7).

**Needed abstract cofactor calculation.** For positive weights, a polynomial
field H_K+lambda X partial_X with an eigenfunction F of ratio rho/lambda in
(0,1), and primitive top h of K with deg_w K=sD>L0, gives a polynomial T of
weight L0 satisfying

    H_h(T)=C0 h,    C0=(rho-lambda a0 D/L0)/s,                    (8)

where F_top is proportional to h^a0. This is the reviewed weighted lemma.
A reconstruction of its hard steps follows to fix the scope of its use.

In the rational weighted-degree completion expand K^(1/s), after normalizing
the top scalar. Subtract kernel powers from F until the first forced weight
N-(sD-L0). Weighted Euler and the gcd-one factor multiplicities show every
rational homogeneous kernel term is a constant power of h, including negative
powers. Only finitely many weights above that first forced row are involved.
That row gives a rational U, weight L0, with poles only on h, and
s H_h(U)=rho h-lambda a0 Xh_X. Subtract
lambda*a0*q*XY/(s*L0) to obtain (8).

There are no poles in T. At a factor f of h of multiplicity m, a pole of T
of order k>0 produces in H_h(T) a leading coefficient proportional to
m L0+kD, which is nonzero for positive weights. Its f-order m-k-1 cannot
match C0 h. This applies to X,Y and to the weighted binomial factors.
Thus T is polynomial. These formal computations do not replace the source
by a completion or claim the formal root is a source coordinate.

If p,q>=2, coprimality makes XY the only polynomial monomial of weight L0.
For T=A0 XY with A0!=0, (8) and weighted homogeneity force h to be a monomial:
the diagonal Hamiltonian eigenvalue and the weighted degree fix both exponents.
That contradicts its binomial factor. If T=0, (8) gives rho/lambda=a0 D/L0.
Apply this to G: a0 D=deg_w G>L0, again a contradiction. Therefore q=1,
proving (C) in the adapted ordering p>q.

When q=1, T=A0 XY+B0 Y^(p+1). The case A0=0,B0!=0 has locally nilpotent
Hamiltonian Y^p partial_X on each finite positive-weight polynomial space;
its eigenpolynomials lie in C[Y], contrary to the binomial factor. The case
T=0 is excluded as above. If A0!=0, the weight-preserving source change
X'=X+(B0/A0)Y^p diagonalizes H_T. Its eigenpolynomials of fixed weight are
monomials in X',Y. Thus the actual binomial factor forces

    h=constant * Y^u (X-c0 Y^p)^v0, u>=0, v0>=1, c0!=0.          (9)

This explicit normal form, not mere divisibility, licenses the next shear.

## 6. Actual finite source descent, with its stopping condition

Take X'=X-c0 Y^p, Y'=Y. The leading coefficient relation at E gives
v(X')>-M; n=M/p<M. Hence the new maximum pole order is strictly below M.

Equation (9) contains a nonzero pure Y^D term, D=u+p v0. Since weights are
(p,1), every term's ordinary degree is no greater than its weight. It follows
that the old ordinary degrees of G,H are exactly aD,bD. Expressed in X',Y,
their top terms have ordinary degrees a(u+v0),b(u+v0), strictly smaller.
Lower-weight terms remain lower weight under the shear and cannot restore
the old degrees. BOTH output degrees therefore strictly decrease.

This is a polynomial automorphism with explicit inverse X=X'+c0 Y^p. It
preserves the constant Jacobian, original field and whole source ring, and
the normalizer and marked prime. No rational binomial root is made into a
source coordinate. Linear re-adaptation, if needed, preserves the new maximum
and the new degrees. While both coordinates remain polar, repeat. The positive
integer maximum strictly decreases, so this process is finite. It is a proved
termination statement for THESE SOURCE SHEARS, not for the inverse of F.

At termination one coordinate is polar and the other is regular. If the latter
has value zero but nonconstant residue, its wedge with the polar coordinate
has negative order, contradicting v(dx wedge dy)=e-1>=0. Its residue is therefore
constant; subtract it to arrange positive value. This proves (D).

A source-degree-minimal hypothetical pair cannot have a positive-pole situation
of section 5 at any E in any affine-linear adaptation: the displayed shear
would lower both degrees. In that sense the genuine residual is mixed-sign,
not an unlimited tree of positive-pole ratios. This does not exclude that
residual or assert simultaneous adapted coordinates at all E.

## 6a. Reconciliation with concurrent main, without taking over its results

During publication main advanced with `minimal-source-multiplicity-20261007`
and `global-degree-field-slack-20261007`. Both result files were read at the
integration base above. Their files, verification receipts and review status
are preserved. The new method/coordinate-minimization rules are also preserved.

BEFORE/AFTER relative to that head: the minimal-M author bound was
`e<=M(d-2)-floor(M/2)-1`; (A) improves it for M>=3 and agrees for M=1,2.
More importantly, (C) and the explicit shears eliminate EVERY positive-pole
configuration from a minimal-M frame, not just its r=2,n=M/2 borderline.
The mixed-sign class still survives. This is a genuine source normalization,
not treating a poorly chosen coordinate profile as a counterexample.

There is a compatible GLOBAL ALGEBRAIC HANDOFF, conditional on reconstruction
of the sibling's source-geometric identities; it is not their independent
acceptance. In its common generic degree-d frame let

    S=sum_i M_i f_i g_i=d-mu-eta,   A=sum_i e_i f_i g_i>=mu.

At each E_i, an affine-linear adaptation keeps d and M_i fixed. Choose a varying
degree-d target combination separately at each E_i. Put b_i=0 when n_i<=0,
and b_i=n_i+1 when n_i>0, and Bsum=sum_i b_i f_i g_i. Equations (A),(B) give

    A<=(d-3)S-Bsum.

Substitution into the sibling's two displayed identities yields

    (d-2)(d-2-mu) >= 1+(d-3)(eta-1)+Bsum.                         (11)

This replaces its older local correction C by the stronger S+Bsum. It does
NOT import the separate nonlinear E-dependent source frames into one global
identity. At eta=1,Bsum=0 the coarse conclusion is still mu<=d-3; no closure
is obtained. For example eta=2,Bsum>0 forces mu<=d-4. The new local source
restriction is proved above; the sibling's global geometry remains pending
its own independent reconstruction. This substitution does not restart a
sequence of unsupported global lower bounds or change the proposed stopping
point.

## 7. Executed stopping tests and proposed pivot

The mixed-sign space is different. For primitive weights (p,-q), p,q>0, put
Z=X^q Y^p. Every monomial

    XY Z^j,  j=0,1,2,...

has weight p-q. Hence the cofactor space is no longer spanned by XY or by
two monomials. Arbitrarily high ordinary-degree polynomial terms survive at
the SAME weight. For p=q=1 an additional constant is harmless. Neither the
finite-dimensional classification nor the positive-weight minimum for mates
may be transferred without a new theorem. This is a located failure of the
present inference, not a ban on mixed-weight methods.

There is also a strong same-source control showing why (A) cannot amplify
itself. In original coordinates s,y take

    G0=s^a+s^(2a)y, H0=y, a>=1.

Its full finite normalization is the two-chart surface

    y S^(2a)+S^a V^a-G0 V^(2a)=0 in A2_(G0,y) x P1_[S:V].

Both charts are entire planes: s=S/V on V!=0 and t=V/S on S!=0, where
s=1/t, y=t^(2a)z-t^a, G0=z. They are smooth and cover the surface. Projection
is projective with finite fibres (the middle coefficient is one), hence finite;
the surface is the full normalization in C(s,y). The argument includes a=1.
The missing line has index a; the retained Jacobian is

    J(G0,H0)=a s^(a-1)(1+2s^a y).

Now make the genuine source change X=s+y^m, Y=y, m>=2. The varying output is

    G=(X-Y^m)^a+(X-Y^m)^(2a)Y,
    M=1, v(Y)=a, d=2am+1, v(dX wedge dY)=2a-2.

Its ordinary top is the proper power Y^(2am+1), and even the stronger
volume-index comparison 2a-1<=d-3 holds. The ACTUAL map index is a, not 2a-1;
the difference is the nonconstant source-Jacobian valuation 1-a.

At a=1, G is globally nonsingular. With s=X-Y^m an exact Bezout identity is

    (1-2sY+4mY^(m+1))*G_X+4Y^2*G_Y=1.

Moreover J(G,Y)=1 on the ENTIRE retained line Y=0. Nevertheless it vanishes
on the off-line retained curve 1+2sY=0. No polynomial Keller mate of G exists:
undoing the source shear would give a mate of s+s^2 y, whose ordinary top
s^2 y has a simple factor, contradicting section 3. Thus global submersion,
a proper-power top, refined numerical bounds and a clean retained-line test
still do not substitute for a polynomial mate with constant Jacobian globally.
This control is NOT a Keller counterexample and does not refute (A)--(D).

**I have no further source-forced exclusion from these calculations.** In the
mixed-sign frame even M'=1,d'=5,e=1 is compatible with the numerical bound.
Further Hamiltonian iterations, the local determinant identity and repeating
proper-power tops supply no known reduction of this residual.

**Proposed pivot: the complete retained polar curve, not another scalar bound.**
Fix the SAME normalized polynomial pair, and for a varying G inspect the full
curve C={G_Y=0}, including its components, scheme multiplicities and all infinity
branches. Along its coordinate ring the actual Keller identity gives

    G_X*H_Y=kappa0  modulo G_Y.                                   (12)

Thus G_X is a unit there, with the specified polynomial inverse H_Y/kappa0.
On each normalized component its unit divisor is supported at infinity. Equation
(12) is only a STARTING IDENTITY, not new progress. The proposed first hard test
is whether the mixed-sign escape, the same polynomial H and all marked polar
branches force an incompatible global unit divisor or a retained zero of the
Jacobian. Keep the actual restrictions of H and both derivatives, not just the
norm or total degree of that divisor. The a=1 control above must fail at its
explicit off-line critical curve; a test confined to Y=0 is already inadequate.

A cheap initial calibration was executed: at a=1,m=2 above, division in
Q[Y][X] gives a nonzero remainder for G_X-1 modulo G_Y, although the
Jacobian equals one on Y=0. Thus the full-curve identity distinguishes that
control; this does not supply an obstruction on actual Keller pairs.

No such forcing theorem is supplied here. The off-fibre-critical-budget packet
already refutes an unsigned critical-length repair on non-Keller hosts; do not
reopen that inequality under a new name. The focused polar/unit search returned historical generic-fibre polar-mark
packets, not a verified implementation of this source-polar-curve proposal.
Retrieve any more directly matching attempts before expanding the calculation. If only (12), a total degree
zero, or an unproduced sign/vanishing condition remains, stop this pivot too.
This is a proposed direction for exploration, not a new mandatory architecture,
a promised breakthrough, or an assignment to fill capacity.

## 8. Verification and publication scope

`python3 check.py` executes exact arithmetic over Q and rational function fields.
The log records the actual run, source SHA-256 and Python/SymPy versions. It
checks genuine automorphisms and all four inverse identities; weighted tops;
the arbitrary-positive-Euler adapter and its polynomial Hamiltonian; explicit
nonintegral cofactor coefficient equations; actual degree-lowering source
shears; repeated-binomial support and derivative losses; the full-host chart
identities, index correction and nonsingular-component Bezout identity; an
explicit off-line critical point; the mixed-weight cofactor-space failure;
and the proposed pivot's initial full-polar quotient calibration.

The finite ranges are regression controls, not proofs of universal quantifiers,
full normalization, or independent mathematical review. Those obligations are
handled in the written argument and remain subject to fresh reconstruction.
The polar-curve pivot has NOT been executed as a proof and is labelled proposed.
The prior author's claim and these new claims remain pending independent review.
