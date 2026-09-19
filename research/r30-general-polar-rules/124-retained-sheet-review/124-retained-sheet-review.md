# Scoped proof audit: retained sheets and the original-polynomial residue

19 September 2026. This is the fresh RS-1/RS-2 review of
05-multibranch-retained-sheet-and-inertia.md. The audit is deliberately
limited to the retained-sheet theorem and its source-polynomial residue
argument. Section 5 of packet 05 (the local monodromy adapter and the
equal-edge rule) is RS-3 and is not certified here.

## Frozen candidate and controls

The candidate was read at:

    main@0da885758373ed8543542ad9749020c5a39a70f7

The frozen SHA-256 digests are:

| input | SHA-256 |
|---|---|
| frontier-cross-domain-20260919/05-multibranch-retained-sheet-and-inertia.md | 9ee44e60905b93605bd381347fa212318830a74d723c946240e210e45543d5a3 |
| frontier-cross-domain-20260919/02-trace-image-point-defect-and-node-moments.md | 5d4f00b02fcb1cffeb587749a3794b7ee86203574923c8345d4d9841abe49c49 |
| r25-terminal-algebraization/13-local-finite-flat-node-saturation.md | 396f5aef94fb1a34253a3e515f70b2727c41aa03bfdc000836694104292bd94f |
| r25-terminal-algebraization/14-nodal-complement-branch-forcing.md | b4efc9028f8bc6517c5028f37f4f412e5ce51e71c5ad59219ac407a2409190e6 |
| frontier-cross-domain-20260919/07-trace-ideal-codifferent-and-valuative-test.md | 4875db32054d70bfe4e4aec8e133269652923449f4002c3d024497bf8a0172f0 |
| 122-trace-defect-review/trace-image-point-defect-review.md | 064eaffdbc14803ec376430bacbbd0da3ffb40a1a90946612ee0f0e47bfa17db |

Packet 02 is used only as the reviewed ordinary-node control. The R25
separate-factor model is used as a boundary control, and the torus/non-A2
cover in packet 05 is used as a counterexample to any attempt to remove the
source A2 exactness hypothesis.

## Verdict

VERDICT: PASS

REVIEWED SCOPE:

* the finite normalizer S of A in L, its inclusion in B, the open
  normalization X subset Y, and finite flatness;
* the set-theoretic retained-sheet inclusion over a finite multibranch
  target point;
* ideal separation in the finite fiber, divisibility of h^k by d(P,Q), and
  the Artin-fiber trace calculation;
* exactness of every traced polynomial source two-form, including target
  multiples of the constructed b;
* the two-branch analytic partition, the Grothendieck residue identity,
  finite-jet choice of H, and the contradiction.

FIRST BAD BRIDGE: none within RS-1/RS-2. The first open implication after
this theorem is route-level coverage: the packet does not prove that an
arbitrary nonfinite Keller configuration supplies a finite multibranch
value p and a fiber point q outside C_ret (nor does it cover the
unibranch or infinity alternatives). That is not a defect in the reviewed
conditional theorem.

## Evidence

### 1. Normalization and flatness

After the stated target scaling, J(P,Q)=1. Hence dP and dQ are linearly
independent over the function field, so P and Q are algebraically
independent and A is a polynomial ring C[U,V]. Since B and A have the same
transcendence degree, L/K is a finite algebraic extension. The integral
closure S of A in L is finite over A (A is an excellent/Japanese
polynomial ring).

Every element of S is integral over A and therefore integral over B. Since
B=C[x,y] is integrally closed in its fraction field L, S is contained in B.
The Keller map is etale, hence separated and quasi-finite. Zariski Main
then gives the open immersion X into Y=Spec(S), and the induced map
pi:Y -> Spec(A) is finite and dominant.

The flatness sentence in the packet is valid in this dimension, but its
reason is the finite miracle-flatness criterion: a normal two-dimensional
S is Cohen-Macaulay (normal implies S2), while the target A is regular of
dimension two. A finite dominant map from this CM surface to the regular
surface is flat. Consequently every fiber at a target point is a
finite-dimensional Artin C-algebra. No smoothness or reducedness of the
special fiber is being assumed. Away from the nonfinite divisor, the open
source is finite etale and the corresponding localized normalization is
finite etale as well.

### 2. Separating one fiber point

Let p be a finite target point in the multibranch locus and let
q=q_1,q_2,...,q_l be the closed points of the finite fiber. If
q is not in the reduced retained union C_ret, let I be its radical ideal
in S and put

    J = I intersect m_(q_2) intersect ... intersect m_(q_l).

The zero set of J is C_ret union the other listed fiber points and does not
contain q. Thus J is not contained in m_q. An element h in
J minus m_q can be scaled over C so that

    h|C_ret = 0,       h(q) = 1,       h(q_j) = 0 for j > 1.

This is ordinary affine ideal separation; it does not assume a local
section or a surjectivity statement for global functions.

### 3. Divisibility in the original source ring

Write the reduced target equation d as a product of irreducible factors in
B after substitution, with multiplicities retained. Each prime factor of
d(P,Q) defines a one-dimensional component of F^{-1}(D): quasi-finiteness
prevents a source divisor from contracting to a point, and its image is
therefore a component of D. Its closure in Y is one of the retained
divisors. Since h vanishes on C_ret, each such irreducible source factor
divides h in the UFD B.

If k is at least the largest multiplicity in d(P,Q), unique factorization
therefore gives

    b = h^k / d(P,Q) in B.

This is the load-bearing original-polynomial step. It is global
divisibility in B, not merely regularity of a fraction on a neighborhood
of q or on the normalization.

### 4. Artin-fiber trace nonvanishing

Because h^k belongs to the finite locally free A-algebra S, its module trace
equals the field trace

    a(U,V) = Tr_(L/K)(h^k) in A.

Trace commutes with base change to the Artin fiber S/m_p S. On the local
factor at q, h is 1 plus an element of the maximal ideal, so multiplication
by h^k is the identity plus a nilpotent operator and has trace equal to the
length of that factor. On every other local factor, h is in the maximal
ideal, hence multiplication by h^k is nilpotent and has trace zero. Since
the constant field is algebraically closed of characteristic zero, this
gives

    a(p) = length_C((S/m_p S)_q) > 0.

Thus a is a unit in the analytic local ring at p. Field-trace
linearity then gives

    Tr(b) = a / d.

The characteristic-zero and algebraically closed hypotheses are genuinely
used here: the length is a nonzero scalar, and the fiber factors are
indexed by C-rational closed points.

### 5. Exactness of traced source forms

For c in B, the polynomial two-form c dx wedge dy has a polynomial
primitive because the algebraic de Rham H2 of affine A2 is zero. Since the
Jacobian is one, dP,dQ are a B-basis of polynomial one-forms. Writing the
primitive as s dP + t dQ with s,t in B and applying the lifted target
derivations gives

    Tr(c) dU wedge dV
      = d(Tr(s) dU + Tr(t) dV).

The inverse-Jacobian derivations preserve B, and derivations commute with
the separable field trace. Off D the source is finite etale, so the traced
coefficients are regular there; the displayed primitive is a single-valued
meromorphic one-form with poles supported on D. The argument applies to
every c in B, in particular to

    c = H(P,Q) b

for an arbitrary polynomial target multiplier H. This is why the later
finite-jet adjustment does not leave the original polynomial category.

### 6. Local residue and exactness

At p, split the distinct analytic branches of the reduced D-germ into two
nonempty groups. Their reduced equations f and g have no common component,
and d = u f g for an analytic unit u. In the two-dimensional regular
analytic local ring O=C{U,V}, the ideal (f,g) is m-primary and therefore has
finite colength. Its Jacobian determinant is

    J_fg = f_U g_V - f_V g_U.

The standard complete-intersection residue formula gives

    Res_(f,g)(J_fg dU wedge dV / (f g))
      = dim_C(O/(f,g)) > 0.

The residue depends only on the numerator modulo (f,g). This remains true
for tangencies; the intersection multiplicity is the quotient length, not
the number of branches. An exact meromorphic two-form whose poles are
supported on f g = 0 integrates to zero on the local closed residue torus,
because its meromorphic primitive is smooth on that torus and Stokes
applies.

Both a and u are units at p. Choose K with m_p^K contained in (f,g).
The analytic class of (u/a) J_fg modulo (f,g) is then represented by a
finite Taylor polynomial H(U,V). Equivalently,

    H (a/u) = J_fg modulo (f,g).

For the source polynomial c=H(P,Q)b, the trace identity becomes

    Tr(c) dU wedge dV
      = H (a/u) dU wedge dV / (f g).

Its residue is the positive complete-intersection length above, while the
exactness identity forces the same residue to be zero. This contradiction
proves pi^(-1)(p) is contained in C_ret for every finite multibranch p.
No global factorization of the analytic branch groups or equality between
the finite-pencil cokernel and a full source module is used.

## Controls and surviving suffix

The independently reviewed packet 02 node theorem is the f=U, g=V
special case: its no-mixed-moment conclusion is consistent with the
nonzero U^(-1)V^(-1) residue here. The R25 separate-factor local model
realizes the corresponding branch ramification and intersection lengths
without a contradiction; it is only a semilocal model and is not a global
Keller map from A2. The torus/non-A2 covers can have equal branch inertia,
but their logarithmic two-form periods show exactly why the polynomial
source exactness used above fails. They do not refute the theorem under the
A2 hypothesis.

The conditional suffix that survives is therefore the full retained-sheet
inclusion and the original-polynomial residue obstruction, for finite
multibranch target points under the stated Keller, normalization, flatness,
and characteristic-zero hypotheses.

REPLACEMENT ARGUMENT: none required.

UNNECESSARY DEPENDENCIES:

* Packet 02 is not needed to prove the general residue argument; it is a
  node calibration only.
* The native-pencil cutoff and the full trace-D-module statement are not
  used.
* The special Artin fiber need not be smooth, reduced, or split as a
  product of fields.
* No CAS replay is needed for the new identity: the only local identity is
  the standard complete-intersection residue formula, with the exact
  tangency length already exposed by the quotient O/(f,g).

NON-CLAIMS:

* This review does not certify packet 05 section 5 (RS-3), its monodromy
  adapter, or the equal-edge consequence.
* It does not show that every nonproper value is multibranch, or that a
  multibranch value has a point outside C_ret.
* It does not treat unibranch cusps, target infinity, or a configuration in
  which every normalization point lies on a retained divisor.
* It does not identify any finite-pencil cokernel with the full module
  M_P, and it supplies no degree bound or unrestricted JC2 conclusion.

REOPENING CONDITION:

To consume this theorem in the global route, supply an independent geometric
input producing a finite p in the multibranch locus and q outside C_ret, or
an argument covering the retained-companion, unibranch, and infinity cases.
Any use of the local orbit statement or equation (9) requires a separate
RS-3 review.
