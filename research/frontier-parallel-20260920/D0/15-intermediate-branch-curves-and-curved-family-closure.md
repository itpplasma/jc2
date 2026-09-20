# D0-15: intermediate branch curves close the nonfinite constructions

2026-09-20. AUTHOR-PROOF; fresh independent Luna review required.
Author: GPT-6 Astra Pro, user-assigned D0 continuation.
Novelty: classical nonproperness input plus a source-explicit construction
application; NOVELTY-UNRESOLVED, with no historical priority claim.
No polynomial Keller counterexample or unrestricted JC2 proof is supplied.

## Checkpoint and substantive advance

D0/14 was committed at 86ccf0360e0fe4ba2fb28197d00a26806c2f79ef and fetched
remotely (blob 9c4830b0a71a580d3766451f3fc8248dd02d682b).
Live checkpoints ca84cd0aa0225c1e4ce393f0b46733ab253516e3,
26b2c3c3e69a4560995b68b7e88d1c18ba0a80b7 and pre-write
b88f912899d862616bd492dee3956b947859a9d1 were compared. They add external
source controls and other-lane reviews/PLAN entries, not changes to D0/12--14.
The relevant PLAN updates and the existing JEL93-T15 literature entry were
read. No other-lane author result is imported as a premise.

The mixed regular/polar partition left open by D0/14 is now excluded for
that ENTIRE curved constructor, with arbitrary rational inner functions
and arbitrary original source degrees. In fact every scalar curvature
parameter is handled, including two singular-discriminant parameter values.
The replacement mechanism is then applied to a genuinely changed cubic
family with an ARBITRARY polynomial curvature profile. Its obstruction
survives even when its branch curve is rational.

The decisive object is the AFFINE TARGET branch curve of an actual finite
intermediate FIELD extension, not the genus of an unrelated source curve.
A separate proof checks that the computed critical curve is birational to
that target branch curve. Failing to check this would invalidate the genus
argument.

## 1. Primary literature input and its exact application

The registry already records Jelonek 1993, JEL93-T15, for rationality of
plane nonproper components. For a fresh primary-text verification here use:

Zbigniew Jelonek and Michal Lason, 'Quantitative properties of the
non-properness set of a polynomial map', arXiv:1411.5011v2, 11 June 2019,
Theorem 3.2, pp. 4--5. URL: https://arxiv.org/pdf/1411.5011

The theorem states that the nonproperness set of a generically finite
polynomial map C^n -> C^m is covered by nonconstant polynomially parametrized
curves, with a quantitative degree bound. In the plane, every irreducible
curve component is therefore polynomially parametrized. We use only this
qualitative consequence, not the degree bound or any real/positive-
characteristic analogue.

Read depth: the primary theorem and its proof were read as parsed text and
as rendered PDF pages 4 and 5. The old DOI endpoint was not accessible in
this session; no fresh inspection of that older paper is claimed. This
primary theorem agrees with the already recorded qualitative JEL93 input.
Proposed bibliography addition JL19-T32 is recorded here, since shared
literature files are outside the assigned write scope; coordinator should
merge with an existing entry if present. The result is CLASSICAL-IMPORTED.

## 2. General intermediate-branch admissibility theorem

Let F=(P,Q):A2 -> A2 be an ACTUAL polynomial Keller map over C. Set

    K=C(P,Q), L=C(x,y), K subset E subset L,

where E is any intermediate field (automatically finite over K). Identify
the abstract target ring C[p,v] with C[P,Q]. Let Z_E be its finite normal
closure in E, and let B be a height-one branch curve of Z_E -> A2: at least
one prime over the generic point of B has ramification index greater than one.

THEOREM BR. B is contained in the nonproperness set S_F and is a polynomially
parametrized affine curve. In particular, B cannot have positive geometric
genus, nor can it have a nonconstant unit in its coordinate ring.

Proof of the source adapter. On the complement of S_F, F is proper and
quasi-finite, hence finite. It is etale there by the original constant
Jacobian. The source is normal, so this finite source is the normalization
of that open target in L. Every divisorial valuation of L over a target
prime in this open set is consequently unramified. Ramification indices
multiply in the tower L/E/K, so every corresponding valuation of E is also
unramified. Thus a ramified target prime for E cannot lie in this open set.

The nonproperness locus is a proper closed set of dimension at most one
for this generically finite plane map. Its closed curve B is therefore one
of its irreducible curve components. Apply the primary theorem of section 1.
A nonconstant polynomial parametrization A1 -> B makes B's normalization
rational. It also pulls a unit of C[B] back to a unit of C[z], necessarily
a nonzero scalar; dominance makes the original unit a scalar as well.
This proves every assertion in BR.

The proof uses the SAME target field, finite intermediate normalization
and actual polynomial source. It does not assert that every critical curve
of a rational ansatz is a branch curve of the source. That membership and
its target image must be established separately in each application.
Only finite AFFINE target branch divisors are constrained. No assertion
about arbitrary divisors at infinity or arbitrary finite covers is made.

## 3. All scalar curvatures of the quartic family are excluded

For each lambda in C define

    g_lambda(p,t)=lambda*p*t^4-(1/2)t^3
      -2lambda*p^2*t^2+((3/2)p-1)t+lambda*p^3.          (1)

This is the curved outer map

    U=t^2-h,
    V=t^3-t-(3/2)t h+lambda*h^2*(t^2-h).

THEOREM Q4. For EVERY lambda in C, there are no P,Q in C[x,y] with
J(P,Q) in C* and no rational T in C(x,y) satisfying

    Q=g_lambda(P,T).                                  (2)

All original polynomial degrees, coefficient fields inside C and rational
numerator/denominator degrees are unrestricted. In particular lambda=1
closes the mixed-component gap of D0/14. No irreducibility assumption on
P=0 or restriction on the polar divisors of T remains.

If lambda=0, (2) is a cubic equation for T with nonzero constant leading
coefficient. Thus T is integral over C[x,y] and is polynomial. The identity
J(P,Q)=(g_0)_t(P,T) J(P,T) then contradicts constant units and algebraic
independence, exactly as in D0/13. Hence assume lambda!=0.

### 3a. Actual finite field extension and its critical curve

For independent p,t, E_lambda=C(p,t) is a degree-four extension of
C(p,v), v=g_lambda(p,t). Over the open target p!=0 its normalization is
literally C[p,p^(-1),t], since (1) is monic in t after division by the unit
lambda*p, and this source ring is normal. Its generic ramification is
therefore computed by the ACTUAL derivative (g_lambda)_t.

The critical curve is

    8lambda*t*p^2-(8lambda*t^3+3)p+3t^2+2=0.           (3)

As a quadratic equation in p, its discriminant is

    Delta_lambda(t)=64lambda^2*t^6-48lambda*t^3
                    -64lambda*t+9.                  (4)

The function-field change z=16lambda*t*p-(8lambda*t^3+3) gives
z^2=Delta_lambda(t). All later genus assertions refer to the smooth
projective normalization of this irreducible curve.

### 3b. Every exceptional parameter is retained

A repeated root t_0 of (4) is nonzero. Its derivative equation gives

    lambda=(9t_0^2+4)/(24t_0^5).

Substitution in (4), followed by multiplication by 9t_0^4, gives

    -8(27t_0^2+10)=0.

Therefore repeated roots exist precisely for

    1600000*lambda^2+177147=0.                          (5)

At either of these two nonzero parameter values the repeated root is
uniquely t_0=81/(400lambda). The two possible signs of t_0 give opposite
lambda, so there cannot be a second repeated root for the same lambda.
Moreover

    Delta_lambda''(t_0)=-432lambda*t_0 != 0,

so that root is exactly double. All other roots are simple. At every other
nonzero lambda, all six roots are simple. In particular Delta_lambda is
NEVER a square, and (3) is irreducible: its coefficients as a polynomial
in p have no common t-factor, and its quadratic discriminant is nonsquare.

The double cover z^2=Delta_lambda has six simple branch points in the
squarefree case and four after removing the single square factor in the
exceptional case. Infinity is unramified because the remaining degree is
even. Riemann--Hurwitz consequently gives

    genus = 2 when (5) fails,
    genus = 1 at BOTH exceptional values (5).           (6)

These are exact characteristic-zero identities, not a modular search or
a genericity claim ignoring rank-drop parameters. In particular lambda=1
has genus two.

### 3c. The critical curve and TARGET branch curve are birational

It is not enough for (3) to have positive genus: a positive-genus curve
could map with higher degree to a rational target curve. Here that failure
is ruled out directly.

Over C((p)), the three roots of (g_lambda)_t have the following distinct
branches near p=0. Two tend to alpha_+,alpha_- with

    alpha_+^2=alpha_-^2=-2/3, alpha_-=-alpha_+.

They are simple by the nonzero derivative -3alpha_+ or -3alpha_-. Their
critical values tend to -2alpha_+/3 and -2alpha_-/3, respectively, which
are distinct. The third root and its value have leading terms

    t=3/(8lambda*p)+O(1),
    g_lambda(p,t)=-27/(4096lambda^3*p^3)+lower poles.    (7)

Thus ALL three generic critical values are distinct, for every lambda!=0,
including (5). The irreducible critical curve has degree three over C(p).
Its three embeddings send v to distinct values, so v generates this
three-dimensional field extension. Hence C(p,v)=C(p,t) ON THE CRITICAL
CURVE, proving that its map to the closure B_lambda of its target image
is birational. B_lambda has exactly the positive genus in (6).

At a generic critical point, (g_lambda)_(tt) is nonzero (already visible
on the two finite branches at p=0). Local expansion in t transverse to
that critical point gives ramification index two. Thus B_lambda is a
finite affine TARGET branch divisor of E_lambda/C(p,v), not merely an
auxiliary discriminant or a curve at infinity.

### 3d. The original-source contradiction

If (2) held, algebraic independence of P,Q would embed the degree-four
field E_lambda=C(p,t) into the ACTUAL L=C(x,y), by p->P,t->T,v->Q.
Apply BR to this intermediate field. It forces B_lambda to be polynomially
parametrized and rational, contradicting (6) and the birational image check.
This proves Q4 for all lambda, including arbitrary mixed pole partitions.

This reasoning does not assume that the inner rational map is regular
everywhere or that it is finite. The finite object is the normal closure
of the intermediate FIELD over the target. On p!=0 it was explicitly
identified before its ramification was used.

## 4. A changed family with arbitrary polynomial curvature

To avoid a merely fixed-degree scalar experiment, change the outer map to

    U=t^2-h,
    V=A(U)*(t^3-3U*t)-t+C(U),                           (8)

where A,C are completely arbitrary polynomials in one variable and A!=0.
Its determinant is

    J_(h,t)(U,V)=1-3A(U)h,

so every member has boundary determinant exactly one. The boundary is

    (t^2, -2A(t^2)t^3-t+C(t^2)).

It is immersed because at t=0 the second derivative component is -1, while
away from zero the first derivative component is 2t!=0. It has a collision
between t and -t whenever s=t^2 solves 2s A(s)+1=0; such a nonzero complex
s exists for every A!=0. Thus these data genuinely retain the nonembedded
boundary condition required by D0/12; no injective-line shortcut rejects
them merely at first order.

THEOREM CA. For EVERY nonzero A in C[p] and EVERY C in C[p], there are no
original polynomial Keller pair P,Q and rational T in C(x,y) satisfying

    Q=A(P)*(T^3-3P*T)-T+C(P).                           (9)

There are NO bounds on deg A, deg C or any original-source degree. The
case A=0 is deliberately excluded: then Q=-T+C(P), and actual polynomial
automorphism controls exist.

For nonzero constant A, T is integral by the constant-leading cubic
relation, so the regular Jacobian factorization again contradicts units.
Assume therefore that A is nonconstant.

Put H(p)=3p A(p)+1. On A(p)!=0 the degree-three intermediate normalization
is C[p,A(p)^(-1),t]. Its irreducible critical curve and its critical value
are exactly

    t^2=H(p)/(3A(p)),
    v-C(p)=-(2/3)H(p)t.                               (10)

The critical curve is irreducible because H/(3A)=p+1/(3A) has a pole of
ODD order one at p=infinity and hence is not a square in C(p). The second
identity in (10) recovers t rationally from p,v; thus the target image is
birational to the critical curve, with exact irreducible equation

    27 A(p) (v-C(p))^2=4 H(p)^3.                       (11)

The generic ramification index is two, since the second t-derivative is
6A(p)t, which is nonzero generically. The image in (11) is therefore an
actual affine branch curve of this finite intermediate field.

## 5. A nonconstant unit closes CA, including rational branch curves

Equation (11) gives an explicit identity in its AFFINE coordinate ring:

    1=A(p)*[(27/4)(v-C(p))^2-9p
                  -27p^2 A(p)-27p^3 A(p)^2].          (12)

Thus A(p) is a unit. It is nonconstant because A is nonconstant and the
projection of this irreducible curve to p is dominant. Consequently (11)
admits no nonconstant polynomial parametrization. Explicitly, such a
parametrization would make A(p(z)) a unit in C[z], hence a scalar; this
forces p(z) constant, then (11) forces v(z) constant too.

If (9) held, its degree-three field would embed in C(x,y) over C(P,Q).
Theorem BR would force (11) to be polynomially parametrized, contradicting
(12). This proves CA for all nonconstant A and completes its stated scope.
The argument retains every repeated root of A: H is one at every such root,
and no division by a root multiplicity or parameter was made.

This is stronger than a positive-genus test. For example let c!=0 and

    A(p)=(3c^2/4)p+c, H(p)=(1+(3c/2)p)^2.

Then the critical and branch curves in (10)--(11) ARE RATIONAL. With z as
parameter one has

    p=4(z^2-3c)/(9c^2),
    L=2z^2/(3c)-1,
    t=L/z,
    v-C(p)=-2L^3/(3z).                                (13)

The pole at z=0 and the pole of p at z=infinity are distinct. This is a
rational parametrization, not a polynomial parametrization of the affine
curve; (12) still excludes it as a Keller intermediate branch curve. It
is a mandatory control against weakening BR to geometric genus alone.

The arbitrary C is an invertible target shear. Its inverse is subtraction
of C(p); both first-coordinate compositions give p and both second-coordinate
compositions give v. These four identities preserve the whole polynomial
Jacobian and do not repair the affine branch-curve obstruction.

## 6. Transfer to the actual R_n producer and what is now closed

A hypothetical F,G in R_n with {F,G}=kappa!=0 decode to original polynomials
F(phi_n),G(phi_n) with J=n*kappa. If a rational T in Frac(R_n), or even an
arbitrary rational native T after substitution, satisfied either (2) or (9)
with these UNSCALED native components, Q4 or CA applies directly. The
usual scalar normalization P_native=F(phi_n)/n is harmless but must not be
silently inserted into the fixed g formula; use the unscaled components
for this field adapter and scale the final Jacobian afterward.

At AUTHOR-PROOF scope, Q4 fully closes the regular/polar mixed-fibre gap
left in D0/14 for its exact lambda=1 constructor and all scalar curvatures.
CA then closes the changed entire arbitrary-profile cubic family (8).
Neither proof assumes the leading coefficient is a unit on the whole source,
and neither infers rationality from formal normal-root existence.

The universal transfer to A0/C0/E is BR: every actually embedded intermediate
normalization must have polynomially parametrized affine branch curves.
This is a usable necessary source condition, not arbitrary-source coverage
by either of the displayed polynomial outer maps. It does not assert that
every nontrivial intermediate field has a forbidden branch curve.

The unrestricted R_n bracket-one producer and POISSON_COUNTEREXAMPLE remain
OPEN. A successful new constructor must avoid the finite-factor obstruction
of D0/13 and the actual branch-curve obstruction of BR; rationality of a
candidate branch curve alone is insufficient, as (13) demonstrates. These
requirements are not claimed sufficient. No A0/B0/C0/E red parent is removed.

## 7. Finite fresh-Luna review contract

1. Reconstruct BR on the actual normalization tower over the properness open
   set; check multiplication of divisorial ramification indices and the
   primary theorem's original C2 source hypothesis. An unrelated auxiliary
   cover is not enough.
2. Differentiate (1) independently, verify (3)--(5), the unique double root,
   its nonzero second derivative and both genus values. Do not drop the two
   exceptional nonzero lambda values.
3. Verify all three critical-value expansions (7), and why distinct conjugate
   values prove B_lambda birational to the critical curve. Genus upstairs
   alone is not a certificate.
4. Verify the finite normalization on p!=0 and generic ramification index two,
   then the actual field embedding from a rational T solving (2).
5. Derive (10)--(12) from (8)--(9), including arbitrary repeated roots of A,
   constant A, A=0 as a positive control, arbitrary target shear C, and the
   genus-zero/two-pole control (13).
6. Keep this original-plane theorem separate from a hypothetical theorem for
   all normal affine symplectic surfaces. BR uses the C2 nonproperness theorem;
   the latter generalization is neither asserted nor needed.

Executed: written exact symbolic proofs, primary text plus PDF-page inspection,
registry/source reads, live GitHub comparisons and prior-write verification.
NOT executed: CAS, repository gate, Lean, independent Luna review or a
publication-level novelty audit. No numerical roots, truncated row solutions,
modular counterexamples, script receipts or promotion claims are used.
