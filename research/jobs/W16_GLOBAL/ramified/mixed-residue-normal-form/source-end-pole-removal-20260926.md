# U1: a complete rational-to-polynomial mate test on the original source

26 September 2026. AUTHOR PROOF; fresh independent mathematical review required.
Read base: itpplasma/jc2 main@05b94a30aef87475a8cbce28f4cf482cd09de05f.
Existing target: W16_GLOBAL/ramified/mixed-residue-normal-form (U1).
Consumer: W16_INTEGRALITY, with W16_SCOPE_ASSEMBLY retaining source admission.
No new worker, scheduler setting, proof route, or parent promotion.

## Exact gain and boundary

The existing normal form retains the complete source-end cancellation test
in result.md, section 4(12)(ii). This continuation proves an exact global
replacement for that test AFTER a rational Jacobian primitive has been found
for one source polynomial Q. It works at every source degree, pole order,
number of fibre components, and ramification index. It is not a rule that
all rational maps extend, nor a closure of U1/W16/JC2.

The result removes an unbounded search over the companion P for each fixed Q:
solve a finite Riemann--Roch exactness problem on the generic Q-curve, then a
finite principal-part matching problem on the actual source fibres. A passing
result constructs a polynomial mate. A failure excludes EVERY polynomial mate
for that Q, not only those below a search cutoff. The domain of Q itself is
still unbounded. A universal proof that the test fails on every remaining
admitted W16 source Q is NOT supplied.

In particular, when every source fibre of Q is irreducible, the entire
rational-to-polynomial step is automatic. In that case the unresolved step is
rational exactness on the generic curve, not an independent polynomial-tail
obligation. This does not prove that a given W16 Q has irreducible fibres.

## 1. Fixed original source and rational primitives

Work over C. Let S=C[x,y], L=C(x,y), and let Q in S be a submersion:

    (Q_x,Q_y)=S.

Write

    D=J(-,Q)=Q_y partial_x-Q_x partial_y.

Thus D has no zero on Spec S. Assume the geometric generic fibre of Q is
integral. This condition is in fact automatic for a plane polynomial
submersion, as explained below, but it is recorded to expose the precise
constant-field input. Fix a nonzero constant kappa. A rational primitive is

    R in L, D(R)=kappa.                                   (1)

All ordinary and exceptional fibres below are fibres of THIS Q on THIS
original source. None is a Kummer-cover fibre or a freely chosen local model.

Constant-field lemma. Under these hypotheses,

    ker(D:L->L)=C(Q).                                    (2)

Indeed a nonconstant D-invariant algebraically independent of Q would make D
zero on a finite separable subextension of L of transcendence degree two, and
hence zero on L. Thus every invariant is algebraic over C(Q). Geometric
integrality of the generic fibre means C(Q) is algebraically closed in L.
Conversely D kills C(Q). In particular ALL rational solutions of (1) are

    R+f(Q), f in C(T).                                   (3)

Why submersion gives the recorded generic-fibre hypothesis: take the relative
algebraic closure K0 of C(Q) in L and the integral closure B of C[Q] in K0.
It is finite over C[Q] and is contained in S, since S is integrally closed.
A source affine line on which Q is nonconstant maps dominantly to Spec B.
The smooth projective completion of Spec B is therefore P1, and has only one
point outside Spec B: each omitted point has a preimage, and all such preimages
must be the one point at infinity of the source line. Consequently B=C[h]
for a polynomial h in S, and Q=F(h) with F in C[T]. If deg F>1, some root a
of F' has a nonempty fibre h=a and produces a critical point of Q. This
contradicts submersion. Therefore K0=C(Q); characteristic zero supplies
separability and hence geometric integrality.

## 2. Every pole of a rational primitive is on a source fibre

Lemma 2.1. Every height-one pole divisor of R is an irreducible component of
Q=c for some c in C. All these fibres are reduced and their irreducible
components are smooth and pairwise disjoint.

Proof. Let H be an irreducible denominator factor, and write R=H^(-m)A in
the DVR S_(H), m>0 and A a unit. If H does not divide D(H), then

    D(R)=H^(-m-1) [H D(A)-m A D(H)]

has valuation -m-1, impossible in (1). Thus H divides D(H). The nonzero
vector field D induces a nonzero tangent derivation on the function field
of H=0. Since it kills Q, the restriction of Q to this curve is constant:
a nonzero characteristic-zero derivation of a curve function field has only
C as its constants. Therefore H divides Q-c.

Submersion makes each fibre a smooth reduced curve; intersecting irreducible
components would make a singular point. In particular q=Q-c is a uniformizer
of every component E of this fibre. This q has nothing to do with q_chart.
QED.

Only finitely many c occur because R has finitely many denominator factors.
In particular R belongs to S[g(Q)^(-1)] for some nonzero g in C[T]. This also
follows by observing that dR has no finite pole on the smooth generic curve.

## 3. The whole principal part has constant coefficients

For every component E of Q=c there is a UNIQUE finite Laurent polynomial

    L_E(z) in z^(-1) C[z^(-1)]

such that R-L_E(Q-c) is regular at the generic point of E. For a component
where R is already regular put L_E=0. These zero entries must NOT be dropped.

Proof. If the pole order is m, reduce q^m R modulo E. D(q)=0 and
D(q^m R)=kappa q^m, so its nonzero residue is killed by the nonzero induced
curve derivation. It is a scalar a_m in C. Subtract a_m/q^m, which does not
alter (1), and repeat; the pole order strictly decreases. Uniqueness follows
because a nonzero Laurent polynomial in q with constant coefficients has
its prescribed negative valuation at E. QED.

This is not merely a residue of a one-form: ALL negative powers are retained.
The recursion is finite on the complete rational R and does not truncate an
unknown mate or ignore high-order poles.

Define the obstruction at the actual fibre Q=c by

    ob_c(Q) = [(L_E)_E] in
      (z^(-1) C[z^(-1)])^(number of components) / diagonal. (4)

For a fixed rational primitive this element has finite support in c and in
negative powers. Changing the primitive by f(Q) adds the same Laurent part
at c to every component, so (2)-(3) make (4) independent of the choice of R.
It is attached to Q and kappa, provided a rational primitive exists.

## 4. Exact polynomial-mate criterion and construction

Theorem 4.1. Given (1), a polynomial P in S with J(P,Q)=kappa exists if and
only if

    ob_c(Q)=0 for every fibre containing a pole of R.      (5)

If (5) holds, all L_E on Q=c equal a common L_c. Then

    P = R - sum_c L_c(Q-c)                               (6)

is a polynomial mate. All polynomial mates are P+C[Q].

Proof. Any other rational mate differs from R by f(Q). Its principal parts
change diagonally, so a polynomial mate forces (5). Conversely (6) removes
all poles on every component of the listed fibres. Its correction introduces
no pole outside those fibres. Lemma 2.1 excludes other pole divisors of R.
A rational function on the normal affine plane with no height-one poles
belongs to S. Its Jacobian is still kappa because D kills the correction.
Finally C(Q) intersect S=C[Q]: a genuine pole of f at a finite c would give
a pole on the nonempty fibre Q=c. QED.

Corollary 4.2. If every fibre Q=c is irreducible, then the existence of a
rational mate is equivalent to the existence of a polynomial mate.

This is a theorem about rational primitives of a polynomial SUBMERSION.
It does not say that an arbitrary rational constant-J pair has a polynomial
repair, and does not assume that irreducible generic fibres imply irreducible
special fibres. It does NOT license the birational correction as a polynomial
target automorphism: (6) constructs another mate for Q; the target ring of an
already fixed pair is not asserted to be preserved at the rational intermediate
steps. At the FINAL polynomial output, however, literal-ring preservation is
exact: if P0 in S was an existing mate with the same kappa, then (3) and
C(Q) intersect S=C[Q] give P=P0+g(Q), g in C[T]. Thus

    C[P,Q]=C[P0,Q].                                      (6a)

The final pair is related to the original pair by an honest triangular target
automorphism. No strict decrease of degree or delay is asserted by (6a).

## 5. Missing-chart regularity is automatic at horizontal records

Keep any finite list of actual W16 embeddings of the SAME S,

    x=u^(-q), y=phi(u)+u^(q+e)c, q,e>=1,
    J_(u,c)(x,y)=-q u^(e-1),                              (7)

with Q in S intersect C[u,c]. Assume Q(0,c) is nonconstant on each chart
boundary. This is the horizontal condition; it must be checked, not inferred
for an arbitrary candidate Q.

Theorem 5.1. Every rational primitive R satisfying (1) has nonnegative
u-valuation at every chart in (7). Every polynomial mate from (6) consequently
belongs to all those source/chart intersections.

Proof. In C(c)((u)), Q_c is a unit at the generic boundary because
Q_c(0,c) is a nonzero polynomial. Consider differentiation at fixed Q:

    partial_u|Q R = R_u-(Q_u/Q_c) R_c
                  = -q kappa u^(e-1)/Q_c.               (8)

The right side is regular. To justify a Laurent conclusion, solve Q=T
formally near the generic boundary. This may require a finite separable
extension of C(T), not identification of the cover and source fields.
The solution has parameter u and Q_c a unit. A rational R has a Laurent
expansion in u; a negative leading term would differentiate to a nonzero
negative leading term in characteristic zero, contradicting (8). Thus R
is regular at the generic boundary. Equivalently this is the usual pole-order
argument for dR on the smooth generic Q-curve.

Also every nonzero f(Q) has u-valuation zero here: its denominator and
numerator evaluate nontrivially on the transcendental boundary value Q(0,c).
Hence (6) remains regular at this boundary. Since the result P is a SOURCE
polynomial, its pullback in (7) is a finite Laurent polynomial with polynomial
c-coefficients. Nonnegative u-valuation is then equivalent to membership in
C[u,c], with no additional finite c poles. QED.

The theorem covers any e and any mixed beta, but it does not construct Q,
a chart, an actual ramified prime, or a rational primitive. A record on which
Q is constant is not covered; its pole data must be retained separately.
No actual source/cover field or ramification index is identified silently.

Actual-source horizontal selector. For any existing Keller pair (P0,Q0), take
its COMPLETE finite list of actual missing primes in the finite normalizer.
The finite normalizer morphism cannot contract a divisor, so its restriction
to each such prime is nonconstant as a pair. In its function field modulo C,
the pairs (a,b) for which a*P0+b*Q0 is constant form a proper linear subspace
of C^2. A finite union of proper subspaces does not cover C^2. Choose (a,b)
outside all of them, and complete this row to an invertible two-by-two matrix.
The corresponding target linear automorphism gives a new output Q horizontal
on EVERY actual missing prime, while preserving the original source and
literal target ring. The actual chart restrictions remain nonconstant because
the chart maps dominate those primes. Thus the horizontal entrance in this
section is a SOURCE-WIDE choice for a hypothetical Keller pair, not an
unproved q,e,beta selector. It supplies no rational-exactness obstruction.
After solving the finite companion problem for this Q, (6a) preserves this
same literal target ring again.

## 6. A complete finite test for the companion of a specified Q

This section composes the new source-end criterion with the existing complete-
curve exactness interface. The Riemann--Roch pole-order fact is not claimed as
new; see the W16 rational-slice-family review and architecture-fallbacks C1-C2.

Over K=C(T), form the smooth geometrically integral generic Q-curve C and
its smooth projective completion Cbar. Its function field is the original L, with T=Q.
Choose b,a in S with b Q_y-a Q_x=1 and let

    omega = b dx + a dy on C,    omega(D)=1.

Such a,b exist by submersion. On the curve dR=D(R)*omega, so a rational mate
is exactly a solution of dR=kappa*omega. The form omega is regular on the
whole affine generic curve. At every point z of Cbar put

    D_omega = sum_z max(0,-ord_z(omega)-1) [z].            (9)

Only finitely many terms are nonzero, all at source infinity. If R has a pole
of order m>0, dR has order -m-1. Thus every primitive lies in the FINITE-
dimensional K-space L(D_omega). Conversely a solution there is a rational
primitive in L. Accordingly:

1. Test kappa*omega in d L(D_omega) by finite linear algebra over K.
2. If absent, NO rational or polynomial mate exists, at any degree.
3. If present, obtain one complete rational primitive R in L.
4. Compute (4) on every actual component of each polar fibre, including zeros.
5. A nonzero class excludes ALL polynomial mates. Otherwise (6) constructs one.
6. If the actual charts satisfy section 5, the constructed mate is regular
   in every one of them automatically.

Residue vanishing alone is NOT step 1. In positive genus it misses nonexact
second-kind or holomorphic differentials. Equation (9) is not a cutoff on
source polynomial degree; it is a necessary pole-divisor bound on ANY primitive.
The finite linear calculation may be computationally hard. No implementation
of arbitrary curve normalization/Riemann--Roch is claimed by the checker.

This is an exact decision procedure for a FIXED, explicitly given Q over an
exact computable coefficient field, with symbolic field extensions handled
exactly. For arbitrary complex coefficients it is a finite algebraic criterion,
not a claim that uncomputable coefficients can be input to an algorithm.
The unbounded domain of all W16 Q is NOT reduced to finitely many Q.

## 7. Opposed full-source controls, not unrelated fragments of a witness

### 7.1 A pole that really can be repaired

Take Q=x+y^2 and

    R=-y+1/Q+2/(Q-1)^2.

Then J(R,Q)=1. Every fibre is an irreducible parabola. Removing the two common
principal parts gives P=-y, an actual polynomial mate. Non-polynomial R is not
by itself evidence that Q has no polynomial mate.

### 7.2 Full rational exactness but a nonzero source-fibre obstruction

For EVERY integer n>=2 put

    Q=x+x^n*y,      R=x^(1-n)/(1-n).

Then Q is a submersion and J(R,Q)=1 exactly. The fibre Q=0 has TWO disjoint
components

    E0: x=0,       E1: 1+x^(n-1)y=0.

On E0 the full principal part is Q^(1-n)/(1-n); there are no other negative
powers. Indeed

    x^(1-n)-Q^(1-n)
      = [(1+x^(n-1)y)^(n-1)-1]
        /[x^(n-1)*(1+x^(n-1)y)^(n-1)]

is regular along E0. On E1, R is regular, so its principal part is ZERO.
The vector is not diagonal. Thus Q has NO polynomial mate of ANY degree.
This example is used as a falsifier for the extension theorem, not as a new
profile target or a novelty claim about rational polynomials.

Under the exact actual-form chart

    x=u^-1, y=u^n*c-u^(n-1),

we have Q=c and R=u^(n-1)/(1-n). The entire chart Jacobian is -u^(n-2),
while the original-source Jacobian is 1. This retains the full chart, the
full rational primitive and the source submersion simultaneously. The failure
is the single global matching class, not a missing high coefficient row.
It subsumes the retained-pole concern in the preceding simple-ramification
attempt without falsely treating the rational pair as a Keller source.

### 7.3 A submersion that fails already at rational exactness

Take Q=x+x^2(x-1)^2*y. It is a submersion: away from x=0,1 its y derivative
is nonzero; at those two lines its x derivative equals one. On its rational
generic curve, omega=dx/[x^2(x-1)^2]. Its residues at x=0,1 are 2 and -2.
It is not an exact rational differential, so there is no rational mate.
This shows that rational exactness and source-end matching are different gates.

### 7.4 Critical Q is outside the theorem

Q=x^2*y and R=-1/x satisfy J(R,Q)=1, but Q has a critical source line and
its zero fibre is not reduced. Its pole cannot be described by a Laurent
polynomial with integral powers of Q uniformly as in section 3. It does not
refute the theorem, and dropping submersion would be an invalid extension.

## 8. The universal closure attempted, and why it is not certified

A full U1 closure would require proving that EVERY remaining admitted source Q
fails rational exactness, has a nonzero fibre class, or lies in another already
proved exclusion/strict-reduction domain. No such quantified theorem is proved
here. For an actual Keller pair the required primitive is already present and
all classes necessarily vanish; merely naming them does not contradict that.

The completed obligation is narrower and exact: once a complete rational
primitive has been obtained, there is no unresolved search over corrections or
companion degrees. Sections 2-5 decide and construct its polynomial extension,
and section 6 supplies a finite, Q-dependent primitive search. All irreducible
fibres make the source-end gate automatic. These conclusions should prevent
workers from treating the old rational retained-pole controls as universal
no-mate proofs, or repeatedly trying target shears on them.

First hostile review checks: preserve zero principal-part entries on other
components; do not confuse a generic fibre with every special fibre; justify
(2) and the simple uniformizer Q-c; retain horizontal boundary hypotheses in
(8); and do not confuse an exactness test for specified Q with an exclusion
of all Q. The rational intermediate correction is not a polynomial target automorphism;
only its FINAL polynomial output is one by (6a), when an original mate exists.
This endpoint distinction and the complete horizontal-selector proof must be
checked rather than assuming that every rational intermediate is source valid.

The proof is reconstructed here using characteristic-zero curve derivations,
normality, and elementary pole orders. The method is classical in character;
no literature-priority claim is made. The checker verifies displayed identities
and hostile controls only, not the universal proof or an independent review.

Keep U1, W16_INTEGRALITY, W16_SCOPE_ASSEMBLY, and JC2 OPEN.
