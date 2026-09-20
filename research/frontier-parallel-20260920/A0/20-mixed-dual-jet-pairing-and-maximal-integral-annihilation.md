# A0-20 — Mixed-dual jet pairing and maximal integral annihilation

20 September 2026. **AUTHOR-PROOF; fresh independent Luna review required.**
Historical novelty: **NOVELTY-UNRESOLVED**.

Initial main: `cefdd4148f0bad3754df1905c4257dd896d2d8c6`.
Pre-write main: `47bb9c8028f987f8cf8dee7d4ec49f041509f2ec`.
The comparison from c35affeab adds A0-19, an E control review, and other E
work; the source/open, codifferent, divisorial and primitive inputs below
are unchanged. A0-19 author commit: `e854fd026a57aabafc8f82229bcb47aaa4f4d79c`,
blob `fb522e28a77091b3a637f8381f614a0e8bf94a99`.

## 0. Actual question and result

A0-15 kills centered brackets of two INTEGRAL normalization elements. The
boundary frame has one factor only in a trace dual. This note treats that
factor directly rather than assuming it integral. It computes an exact
finite-jet pairing for EVERY signed divisorial lattice and its trace dual,
proves the maximal one-factor uniform extension of the integral theorem,
and gives an explicit restricted primitive for mixed terms with vanishing
pairing. The calculation allows genuine nonintegral terms.

For the actual boundary frame the computed pairing is nonzero. Consequently
this does not supply the terminal annihilation; it identifies the exact
finite part which a new coupled source argument would have to contradict.
The maximality statement excludes a uniform extension to arbitrary dual
factors even after arbitrary polynomial exact corrections. It is not the
older assertion that arbitrary source multipliers preserve Hsat.

## 1. One polynomial source and actual finite lattices

Fix P,Q in B=C[x,y], J(P,Q)=1. Use A=C[P,Q], K=Frac(A), L=Frac(B),
S=the ACTUAL finite normalization of A in L, and Spec(B) open in Spec(S).
Use H=D_A S, Hsat=its height-one saturation INSIDE B, Hsat_0=Hsat intersect
ker Tr, and M=B/Hsat as in A0-19. Let E_j be all missing components, with
image h_i=0, ramification e_j and residue field k_j over k_i=C(V(h_i)).

For any signed divisor D=sum n_j E_j put

    I_D=Gamma(Spec S,O(D)),
    I_D^vee={b in L : Tr(b I_D) subset A}.

A0-10, with the finite-Cohen--Macaulay repair recorded in A0-12 and inserted
in A0-13, gives finite A-free modules I_D,I_D^vee, both contained in B, and

    I_D I_D^vee subset S^vee subset Hsat.                    (1.1)

The finite-freeness proof includes target closed points: a rank-one reflexive
module over the normal surface S is maximal Cohen--Macaulay; a target
parameter pair is regular on all its localizations above a target closed
point; Auslander--Buchsbaum over A_m gives local freeness, then
Quillen--Suslin gives global freeness. This is not inferred from a bare
codimension-one comparison.

Consider finite sums of literal polynomial one-forms

    theta=sum_l b_l dg_l,  g_l in I_D, b_l in I_D^vee.        (1.2)

The terms in a sum can use different D; all following formulas are then
summed with each term's own n_j. The source maps and branch labels remain
fixed. The use of arbitrary local jets below COMPUTES (1.2); it does not
invent arbitrary polynomial lifts of local functions.

## 2. Exact finite symbol on one completed branch

At a target DVR choose (h,v), xi,eta exactly as in A0-19. After a faithful
finite separable coefficient extension, one actual factor has

    h=t^e, O_t=k'[[t]], I_D=t^-n O_t,
    I_D^vee=t^(n+1-e) O_t.                                  (2.1)

The second identity is the tame codifferent formula. Retained factors have
e=1,n=0. For g=t^-n G(t), b=t^(n+1-e) B(t), write

    G(t)=sum_(r>=0) G_r t^r, B(t)=sum_(l>=0) B_l t^l.

Define the normalized normal residue pairing

    rho_(e,n)(b,g)
       =(1/e) [t^(e-1)] B(t)(t G'(t)-n G(t))
       =(1/e) sum_(r=0)^(e-1) (r-n) B_(e-1-r) G_r.          (2.2)

This uses ONLY G and B modulo t^e. It is an exact truncation theorem,
not a degree cap inferred from experiments.

**Theorem MJ.** Modulo the local hull-valued one-forms, b dg is exactly

    rho_(e,n)(b,g) dh/h,                                    (MJ1)

with zero tangential coefficient. The pairing on the two e-dimensional
jet spaces has rank

    e-1 if n belongs to {0,...,e-1},
    e   otherwise.                                         (MJ2)

If n lies in that set, its G-side radical is the line t^n and its B-side
radical the line t^(e-1-n). There is no omitted e=1 exception: at e=1 the
pairing is -n B_0 G_0, with rank zero for n=0 and rank one otherwise.

### Proof of the finite bound and quotient identity

Since xi=(e t^(e-1))^-1 partial_t and eta(t)=0,

    b xi(g)=(1/e)t^(1-2e) B(t)(tG'(t)-nG(t)),
    b eta(g)=t^(1-e) B(t) eta(G(t)).                         (2.3)

The ordinary sector projection removes all exponents not divisible by e.
The first expression starts at exponent 1-2e; the ONLY possible negative
multiple of e in this range is -e. Its coefficient is exactly (2.2).
The second expression starts at 1-e, so it has NO negative multiple of e.
All other negative sectors belong to

    H_e=k'[[h]] plus direct_sum_(1<=r<e) k'((h)) t^r.

This proves MJ1, using the same normal projection as A0-19. The coefficient
of dt/t on the SOURCE factor is e times rho; confusing dt/t with dh/h
would give the wrong normalization.

The matrix of (2.2) is antidiagonal with entries (r-n)/e for 0<=r<e.
These entries have exactly the zeros stated in MJ2, proving its rank and
radicals for every integer n. Higher jets cannot alter them. QED.

Before splitting, normalized trace to the maximal unramified subextension
identifies rho with an element of the actual k_j. The scalar field trace
of the logarithmic coefficient is e_j Tr_(k_j/k_i)(rho_j). It is NOT a
branchwise maximum. Distinct E_j and all their residue degrees are retained.

## 3. Global membership, closedness and a larger annihilation theorem

Let rho_j(theta) be the sum of (2.2) for (1.2) at E_j, viewed in k_j.
By MJ1 and the DEFINITION of the height-one saturation,

    theta is Hsat-valued iff rho_j(theta)=0 for all j.       (3.1)

Indeed all negative ordinary coefficients at every target DVR have been
computed, and the tangent ordinary coefficients are integral. On retained
factors e=1,n=0 all coefficients are integral. This proves membership in
the actual global Hsat coefficientwise; no singular endpoint is discarded.

If d theta=c dP wedge dQ, then

    c belongs to Hsat iff eta_j(rho_j(theta))=0 for all j
                       iff rho_j(theta) belongs to C for all j. (3.2)

The first equivalence follows by differentiating MJ1 in the SAME local
complex: its derivative is -eta_j(rho_j) dh/h wedge dv. The normal derivative
of a tangent coefficient has zero residue. The second uses the constants
of the one-variable field k_j, as proved in A0-19.

When (3.2) holds, Tr(c) belongs to A, since Tr(Hsat)=A. More precisely,

    lambda=Tr(theta)-sum_i kappa_i dh_i/h_i is polynomial,
    kappa_i=sum_(j over h_i) e_j f_j rho_j(theta).             (3.3)

At every target divisor, subtraction removes the entire polar coefficient
by MJ1; the remaining one-form has regular rational coefficients at every
height-one prime, hence polynomial coefficients by normality of A. Also

    d lambda=Tr(c) dU wedge dV.

The ORIGINAL polynomial form

    theta^0=theta-(1/mu)F^*lambda

has curvature c^0=c-Tr(c)/mu in Hsat_0. Its complete obstruction vector is

    R^full(c^0)=(rho_j(theta))_j.                            (3.4)

If every rho_j is zero, (3.1) and (3.3) yield the EXPLICIT stronger primitive

    theta^0=theta-(1/mu)F^*Tr(theta)
      in Hsat_0-valued polynomial one-forms.                (3.5)

This extends A0-15 beyond pairs with both factors integral: genuinely polar
NONRESONANT dual terms are allowed. It applies to sums with cancelling
individual pairings as well. If the constant vector is nonzero, the class
of c^0 is nonzero by A0-19 (or by polynomial Poincare integration followed
by the individual normal-residue test). Mere cancellation after the scalar
sum in (3.3) does not suffice for (3.5).

The integral theorem is a special case: for n=0 and b in S, B(t) is divisible
by t^(e-1). The only potential contribution has r=0, whose coefficient
r-n is zero. Thus all rho_j vanish.

## 4. The maximal uniform factor is exactly S, even with exact corrections

This statement is about every test g, rather than about a single cancellation
in (1.2). Put

    Z={b in S^vee : for every g in S there exist f in B and
          an Hsat-valued polynomial one-form omega with b dg=df+omega}.

**Theorem MU.**

    Z=S.                                                    (MU)

Furthermore, if b in S^vee is not in S, some element of ANY fixed finite
A-module generating set of S already witnesses failure of the displayed
property. This supplies an ORIGINAL POLYNOMIAL witness, not only a formal
choice g=t^r. No bound on the degrees of the chosen generators is asserted.

Proof. If b in S, then b dg has coefficients in S^vee by D_U(S),D_V(S)
subset S^vee and S-module stability of the codifferent. Thus f=0 suffices.

Conversely, b is already polynomial by the Keller codifferent adapter. If it
is not integral over A, normality of S detects a pole at a normalization
height-one prime. That prime is missing, and its e must exceed one, since
S^vee is integral on every e=1 prime. On the split factor, write b=t^(1-e)B.
By MJ2 at n=0, the condition rho_(e,0)(b,g)=0 for every integral g holds
exactly when B modulo t^e is a multiple of t^(e-1), namely when b is integral.
The polar b therefore gives a nonzero residue for some local g.

Let g_1,...,g_N be a finite A-generating set of S. If all b dg_i had zero
residue at this prime, then so would b dg for every localized/completed
integral g. Indeed, differentiating g=sum_i r_i g_i gives

    b dg=sum_i r_i b dg_i + sum_i b g_i dr_i.

The second sum is codifferent-valued with REGULAR target-coefficient
one-forms, hence hull-valued. The first has residue sum_i (r_i mod h)
 rho(b,g_i). This remains true after completion and faithful finite
coefficient extension. The g_i span the whole completed finite S, including
its product factors, so all local tests would vanish, a contradiction.
Thus some original g_i has nonzero individual residue.

Finally an exact polynomial df has zero such residue, even after going to
the completed field: the ordinary projection commutes with the normal
derivative and a Laurent derivative has no h^-1 term. An Hsat-valued form
has zero ordinary normal residue too. Hence b dg_i cannot have the proposed
correction. This proves MU, including the polynomial witness assertion. QED.

This is more precise than saying that products of integral and dual elements
may have poles. It proves that NO entire extra dual direction can be admitted
to the integral primitive recipe by test-dependent polynomial exact
corrections. A coupled, specially structured sum can still cancel the
pairing; MU does not turn a one-vector condition into uniform preservation.

## 5. The all-missing dual lattice is an actual reduced ideal

There is an additional exact source-algebra identification. The codifferent
has divisor R=sum_j(e_j-1)E_j: all retained codimension-one extensions are
etale, and characteristic zero gives the tame exponent at missing primes.
Thus, with the actual divisorial lattices,

    I_D^vee=I_(R-D).                                        (5.1)

Proof: locally a fractional ideal t^-n S has dual t^(n+1-e)S; intersect these
lattices over all height-one primes. Both sides are the finite reflexive
modules identified by finite trace duality, so their divisorial lattices
agree globally. This is an S-divisorial equality; it does not require S-
principality or replace the finite-A-freeness argument.

For D_full=sum_j e_j E_j from A0-10/11, (5.1) becomes

    I_(D_full)^vee=I_(-sum_j E_j)=ideal of the REDUCED missing
       codimension-one boundary inside S.                  (5.2)

This ideal is the intersection of the actual height-one missing prime
ideals; isolated omitted points, if allowed in an abstract model, are not
silently added to it. In particular this half of the all-missing trace
frame IS integral and vanishes on every missing component. The other half
is in I_(D_full) and need not be integral.

For a frame and its trace dual the local sum of (2.2) is

    rho_j(alpha_D)=((e_j-1)/2-n_j)/e_j.                      (5.3)

At n_j=e_j the jet pairing is nondegenerate (rank e_j). Thus the vanishing
of the integral half along E_j does NOT erase the remaining dual coupling.
For beta_full=alpha_0-alpha_(D_full), (5.3) gives rho_j=1 for every missing
component. This retains unramified e_j=1 as well.

Equation (5.2) reduces the identity of one frame half to a literal finite
normalizer ideal. It does not make the other frame half integral: I B=B for
this missing ideal is precisely the source-unit/normalizer-proper situation
already isolated by A0-16. Taking the wrong tensor base would falsely delete
its complementary determinant defect.

## 6. Controls and exact review targets

All calculations here are paper proofs, not claimed computer runs.

1. At e=3,n=0, b=t^-2 and g=t give b dg=t^-2 dt. Its normal coefficient
   is (1/3)t^-4, a nonordinary sector, so rho=0 despite b being nonintegral.
   With b=v t^-2 the same primitive has nonzero curvature but still lies in
   the hull. This is an exact local mixed-annihilation control.
2. At e=3,n=0, b=t^-1 and g=t give dt/t and rho=1/3. No exact correction
   or hull-valued form can erase that residue. At e=3,n=1 the pairing has
   radical r=1; at n=3 it is nonsingular. At e=1,n=1 it is -B_0 G_0.
3. These local expressions can be tested on the literal localized exact-
   Jacobian family U=t^e, V=z/(e t^(e-1)), source
   C[t,t^-1,z]=C[t,t^-1,V]. Its Jacobian in t,z is 1. This is NOT the
   whole polynomial plane, and its H^1 contains dt/t. Curvature nonvanishing
   from source H^1=0 is not applied there.
4. For F_m=(x,xy^m+y), the local different calculation at u=0 is allowed;
   globally the codifferent may have retained critical poles and fails the
   polynomial source adapter. No global MU/BR conclusion is imported for it.
5. P=x+x^2y remains a P-only torsion control without a supplied Keller
   mate; none of these two-target finite-lattice theorems applies to it.
6. An automorphism has S=S^vee=B and no missing jets, so MU reduces to
   Z=B and (3.5) to ordinary trace-centered polynomial exactness.
7. On every frame term with g=t^(r-n), b=t^(n-r)/e, its individual normalized
   residue is (r-n)/e^2. Summing gives (5.3), not e times that number. Test
   separately source dt/t coefficients and target dh/h coefficients.

Luna obligations: J1 reconstruct both bounds in (2.3), including the zero
and nonzero n cases; J2 verify exact rank/radicals for all signed n and
residue-field descent; A1 check global coefficientwise hull membership and
(3.2), not merely scalar regularity; A2 verify the polynomial regular part
lambda and centered primitive (3.5); M1 independently reconstruct the
finite-global-generator witness and the exact-correction exclusion in MU;
D1 verify the dual divisor (5.1) and the reduced missing ideal in (5.2),
including all e=1 components and non-Cartier endpoints.

## 7. Remaining gap and proposed integration

The mixed annihilation subspace is now larger and exactly computed at the
finite jets relevant to these paired lattices. A proposed decomposition
into centered integral brackets can no longer hide the trace-dual issue:
its surviving contribution is the explicit matrix (2.2). But the actual
all-missing frame has vector (1,...,1), not zero. Its coefficients being
polynomial, one half being integral, and its trace-dual sum being one do
not prove zero of this pairing. No terminal primitive has been constructed.

The next independent input must exploit a property beyond this finite
trace-dual data and ordinary source exactness. This note does not label
another proof of nonvanishing as annihilation. Proposed nodes, pending
review: A0_MIXED_DUAL_FINITE_JET_PAIRING, A0_MAXIMAL_UNIFORM_INTEGRAL_PRIMITIVE,
and A0_ALL_MISSING_DUAL_IDEAL. A0 remains OPEN.

No new external theorem is imported; finite-divisorial duality, local
codifferent and the actual polynomial adapter are the reviewed A0-04/05/10
inputs with their explicit depth repair. All new calculations and source
witness arguments are proved above. No CAS, Lean, gate, or independent
review was run; no shared dashboard was edited.
