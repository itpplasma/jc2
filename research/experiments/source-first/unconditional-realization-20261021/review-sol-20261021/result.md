# Independent review of Theorem B

Read base: 71f49b52e3da9c7d9378ee24ff4641ded62f148a.
The controller owns acceptance and promotion. Only this review directory is written.

**VERDICT: PASS-WITH-SCOPE — Theorem B is correct; its Keller consequence is
already implied by an archived independently reviewed result.**
The completed review and 394 passing exact checks are recorded in review.md
and checks.json. Universal statements rest on the written proofs.

**VERIFIED BEFORE/AFTER relative to the full previously reviewed library: unchanged.**
The strict inequality is absent from the current PLAN table, but the archived,
independently reviewed R30 unit-coordinate restriction already implies it for
exact Keller sources. The broader hypothesis involving only the Jacobian residue
is a valid extension. It is not a new exclusion of hypothetical Keller sources.

## Independent proof at the frozen hypotheses

**VERIFIED.** Put R=C[P,Q], L=C(x,y), and let A be the full integral closure of
R in L. Dominance gives R isomorphic to C[r,s] and a finite extension L/Frac(R).
Finiteness of normalization implies that the image of a height-one prime E is
an irreducible affine curve D. Its residue extension k(D) subset k(E) has finite
degree f and is separable in characteristic zero. These assertions concern the
actual A, rather than an arbitrarily marked compactification divisor.

Choose a local target equation h for D and a rational function u regular at its
generic point whose restriction to D is nonconstant. At that point dh wedge du
is a unit multiple of dr wedge ds: D is generically smooth, and du restricted
to D is nonzero. A nonconstant function on a characteristic-zero curve is
separating. Its differential stays nonzero after the finite separable extension
k(D) subset k(E), even when f>1.

At the generic point of E use a coefficient field k(E) and a uniformizer t in
the completed DVR. A separating residue derivation delta gives the differential
basis dt,du_bar. Write h=t^e c, c a unit, and u=u_bar+O(t). Then

    dh wedge du = t^(e-1) (e c_bar delta(u_bar)+O(t)) dt wedge dz.

The leading coefficient is nonzero. The target change of differential basis
is a unit, so v(dP wedge dQ)=e-1. The assumption v(J-kappa)>=1 implies v(J)=0
and res(J)=kappa. Therefore v(dx wedge dy)=e-1. No factor f enters this order.

**VERIFIED.** Write x=t^-M(alpha+O(t)), y=t^a(beta+O(t)), with nonzero
alpha,beta in k(E). With delta denoted by a prime,

    dx wedge dy = t^(a-M-1)(-M alpha beta'-a alpha' beta+O(t)) dt wedge dz.

Thus e>=a-M. If equality holds, the displayed coefficient is nonzero. Set
d=gcd(M,a), b=a/d, m=M/d, theta=alpha^b beta^m. The coefficient is
-d alpha beta delta(theta)/theta. The constants of a nonzero derivation of
the one-variable function field k(E)/C are C: an element with zero differential
is algebraic over C in characteristic zero, hence belongs to algebraically
closed C. Consequently theta is nonconstant and transcendental over C.

**VERIFIED.** For any fixed weight -Mi+aj, all monomials x^i y^j differ by
integer powers of x^b y^m. Their leading coefficients are a common nonzero
factor times a Laurent polynomial in theta. A nonzero such polynomial cannot
vanish. Splitting any finite source polynomial into its weight parts proves

    v(F)=min{-Mi+aj : coefficient of x^i y^j in F is nonzero}.

This is the monomial valuation assertion, for every F in C[x,y]. All rational
function values then belong to dZ. Normalization of v on L forces d=1.
Thus equality with d>1 is already impossible; a raw ramified t-chart must not
be mistaken for a normalized valuation.

Since v(P),v(Q)>=0, neither output contains a positive pure x power.
Hence P=c+yA0 and Q=d0+yB0 for polynomials A0,B0 in the SAME x,y. Directly,

    J(P,Q)=y(A0_x B0-A0 B0_x)+y^2 J(A0,B0).

It is divisible by y. Since v(J)=0 and there is no cancellation, all its
monomials have nonnegative weight, and only weight-zero monomials contribute
to its residue. With d=1 these are (x^a y^M)^j. Divisibility by y forces j>=1.
Thus res(J) belongs to theta C[theta] and cannot be nonzero constant kappa.
This contradiction proves e>a-M. The same argument could omit the d=1
reduction by using x^b y^m throughout.

**VERIFIED first invalid proof step: none.** For a<=M the claimed strict
inequality follows already from e>=1; the content is a>M. Neither e>1 nor a
global constant Jacobian was used in this proof. The missing-prime marking
provides the intended geometric carrier, while the local proof itself needs
the finite-normalization prime and the mixed values.

## Prior result that prevents a new Keller exclusion

**VERIFIED.** At archive c63b7036, graph node
R30_NATIVE_TR_KELLER_UNIT_COORDINATE_RESTRICTION is independently passed with
scope. Its source is
research/r30-general-polar-rules/frontier-tr-keller-20260920/00-unit-coordinate-missing-prime.md,
lines 20-23 and 77-98, with its independent Luna review, lines 9-19.
It proves that at a mixed Keller missing place at least one output's
lowest-weight initial form vanishes. Swap the archive's x,y to match (-M,a).
The same local/full normalization DVR is used; the archive's ring letters
differ from the current contract.

A vanishing initial form, after factoring a monomial, is a nonzero Laurent
polynomial equation in theta. Therefore theta belongs to C*, so the leading
wedge coefficient above vanishes. The already reviewed order e-1 of the
source wedge then gives e-1>=a-M, or e>=a-M+1. This reconstructs the exact
strict bound from the older reviewed restriction. It is not just a search hit.

**VERIFIED.** The older dictionary/report.md in
research/boundary-valuation-20260910, archive lines 93-101, also gives the
monomial-place support contradiction, but labels itself author-only. It is
corroboration; the R30 independent review supplies the decisive reviewed scope.

**VERIFIED.** The current census, lines 106-112, records e>=a-M and the
constant-residue strict case; lines 253-256 mistakenly allow (M,a,e)=(1,2,1)
with nonconstant residue relative to the complete archived reviewed constraints.
The packet's broader claimed removal is therefore new only relative to an
incomplete dashboard/census. Values e<a-M were already ruled out by the
elementary volume bound. The equality class was already ruled out by R30.

**VERIFIED what did not follow.** No hypothetical Keller source is constructed
or eliminated beyond the earlier library. The finite-Jacobian-residue extension
is correct and its explicit controls are useful, but this review does not
audit Theorem A or assert arbitrary admissible-profile realization. That
realization implication remains HYPOTHESIS.

## Exact controls and attempted counterexamples

**VERIFIED.** check.py is independent code over Q. The random-map seed is
20261021. In the rational monomial chart x=t^-1,y=z t^a it generates regular
polynomial P with residue z^f and Q with Q-P^2 of value e, for a=2,3,4,5,
f=1,2,3, and indices below, at, and above a-1. Each map has an actual missing
normalization prime: R is contained in the valuation ring, its residue image
has transcendence degree one, and the finite integral closure has a
height-one center. Its localized DVR, dominated by this valuation ring with
the SAME fraction field, equals that ring. The coordinate x has a pole, so
no source point can lie over its generic prime. This argument applies to
each map separately. The residue extension is C(z)/C(z^f), of degree f.
The independent chain rule checks the full original polynomial Jacobian.

**VERIFIED.** Separate controls have cusp image Q^2=P^3. Its generic target
point is smooth; 2Q is a target differential unit. They test e-1 without
assuming that the image is a coordinate line, and include f=2,3.

**VERIFIED.** For the earlier no-go packet's section-5 family, code derives
B(U)=J(g,h0) and D(U)=h0 J(g,U) directly in x,y, then recursively solves
B F+D F'=B(0) through orders N=0,1,3. The seven parameter triples (M,a,n)
are (1,1,1),(1,3,1),(2,3,1),(2,5,2),(3,2,2),(3,5,3),(4,3,1).
With ell=ceil((n-1)/a), i=ell a-(n-1), j=1+ell M,
h0=x^i y^j, the normal index is exactly

    e=-Mi+aj=a+(n-1)M>a-M.

The formal chart from that family gives g=z, U=z t^(nM), h0 of value e,
and F(0) nonzero. Coprimality normalizes the value group and its residue
field is C(z). Thus the same actual-center/DVR adapter applies. All controls
pass; balanced e=1 is included. Negating the output and truncating the
correction polynomial are deliberately rejected.

**VERIFIED.** A separate normalized noncoprime positive control is

    u=x^2 y-1, v0=x u^2-1, P=x u v0, Q=u^4/4,
    x=(1+zt)/t^2, y=t^4(1+t)/(1+zt)^2.

Here t=u, z=v0/u are rational inverse parameters; x,y generate exactly
C(t,z). Its values are (-2,4), res(P)=z, v(Q)=4, and
J=(1+2zt)(1+zt)^2 in this chart, so v(J-1)>=1. The source wedge has order
3 and its leading mixed-weight coefficient vanishes. This shows why
gcd(M,a)>1 is allowed away from equality and must not be rejected globally.

**VERIFIED.** In the chart x=1/t,y=z t^3, P=x^3 y,Q=x^2 y gives an actual
missing prime with e=1<2 and J=z/t, while Q=xy gives e=2 and J=2z.
Both are dominant polynomial maps on the same literal source and full
normalization of their own R; neither has constant nonzero Jacobian residue.
These locate the missing hypothesis in the proposed counterexamples.

**VERIFIED.** The weighted equality attempt with M=1,a=3 is even explicit:
write theta=x^3y, P=A(theta), Q=xy B(theta). Then

    J(P,Q)=2 theta A'(theta) B(theta).

It cannot have nonzero constant residue. Code checks this with independent
symbolic coefficients through degree three; the displayed chain-rule
identity proves it for arbitrary polynomials A,B. The general proof above
handles all weights and all regular polynomial supports, not a finite ansatz.

**VERIFIED execution correction.** The first checker run failed at the
original check.py line 36 because Poly.terms() returns exponent tuples.
The helper subtracted tuples instead of their scalar entries. Its traceback
is preserved in failure-01.log. The corrected helper uses k[0][0]; this
was an implementation error, not a mathematical counterexample. Subsequent
complete runs passed. checks.json and check.log record the final revision.

## Scope under source frames

**VERIFIED (using the recorded plane-automorphism generation theorem).**
For this strict mixed situation the ordered pair (M,a) cannot actually change
between two polynomial coordinate frames that are both mixed at the SAME E,
apart from exchanging which coordinate is listed first. Here is the required
coordinate argument, so frame invariance is not inferred from small tests.

Use the usual Jung reduced word for a known plane automorphism: start with
independent affine forms L1,L2, apply steps H_next=c H_previous_previous+
p(H_previous) with c nonzero and deg p>=2, and allow a final affine change.
This is the same standard group input and reduced-word argument recorded
in docs/target-coordinate-minimum.md, lines 52-60. It is used only for
actual source automorphisms, never for the unknown Keller map.

Measure degree in x alone. Every affine form involving x has degree one
with constant nonzero leading coefficient. If L2 involves x, the first
nonlinear step has degree deg p>=2, strictly exceeding the previous degree.
If L2 depends only on y, the first new entry has x-degree one with constant
leading coefficient; the next nonlinear step has larger degree. Thereafter
degrees strictly grow, and the leading coefficient remains constant, because
the new power term strictly dominates the older entry. At the final affine
step the two degrees are distinct, so cancellation is impossible. With no
nonlinear steps the assertion is immediate for affine forms. Consequently
every polynomial coordinate H either is c y+d or has positive x-degree N
and leading x-coefficient in C*. In the latter case its unique lowest-value
monomial is that pure x^N, and v(H)=-NM<0, since v(y)>0.

Thus any coordinate Y with v(Y)>0 must be c y, c nonzero. In a companion
automorphism (X,Y), its constant nonzero determinant forces X_x to be a
nonzero constant, so X=b x+F(y). This gives v(X)=-M,v(Y)=a. Its inverse is
y=Y/c, x=(X-F(Y/c))/b. For example x'=x+y^r,y'=y preserves both values
for arbitrary r. A shear y'=y+x^r instead creates two poles and leaves the
mixed locus; no gain in a-M is obtained by calling that a mixed frame.

The requested generally valid frame-invariant formulation is therefore

    e_E >= sup{a_frame-M_frame+1 : frame mixed at E}.

The set is nonempty for an E covered by the reviewed descent, and the
preceding argument makes it a singleton in this strict mixed situation.
Source changes transport BOTH outputs, the SAME Jacobian up to the
constant coordinate determinant, and the actual E of the same A. Frames
adapted independently at different primes still cannot be combined in a
common-frame global degree sum.
