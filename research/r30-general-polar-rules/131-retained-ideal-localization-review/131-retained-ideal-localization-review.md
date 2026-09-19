# Scoped proof audit: retained-ideal localization

19 September 2026. This is the independent review of
frontier-survivor-gluing-20260919/01-retained-ideal-localization.md. The
packet is an interface repair for the first application gap identified in
review 126. This review checks equations (1)--(4), symbolic versus
reflexive powers, the open-embedding valuation correspondence, smooth-local
principalization, analytic base change, and the cyclic-node control.

## Frozen candidate

The candidate was read at:

    main@6f2ad61f89ec3df842b4767bef761b4da8ffc9fe

Its SHA-256 digest is:

    54a292126be86bd6c8a9c747c9d20ba9581517048f005c543937a71124b9b985

The consumed trace/codifferent input is packet 07 at
4875db32054d70bfe4e4aec8e133269652923449f4002c3d024497bf8a0172f0.
The preceding review 126 is consumed only for its conditional
trace-dual/module containment, not re-reviewed here.

## Verdict

VERDICT: PASS

REVIEWED SCOPE:

* equations (1) and (2) for the global retained-prime ideal;
* valuation transfer through the given open immersion;
* smooth-local equality (3), including symbolic powers and multiplicities;
* faithful analytic/formal base change and its smooth-point limitation;
* the cyclic-node localization control;
* the deduction of (4) and the exact scope of the resulting valuation
  inequality.

FIRST BAD BRIDGE: none inside equations (1)--(4) under the packet's stated
normal-domain and open-embedding hypotheses. The first open downstream
bridge is application to actual global data: one must identify the retained
height-one primes and, if using algebraic rather than analytic valuations,
provide the analytic-to-algebraic valuation adapter. The packet does not
claim either step.

## Evidence

### 1. Open-embedding valuation correspondence

The open immersion identifies every point of X with an open point of Y and
identifies the corresponding local rings. In particular, a height-one prime
of B corresponds exactly to a height-one prime p of S whose point lies in
X, with

    S_p = B_p

inside the common fraction field L. There are no additional height-one
primes of B lying over a prime omitted from X.

Because B is a Noetherian normal domain,

    B = intersection_(ht(q)=1) B_q

inside L. For s in S, hence in B, the condition s/d^k in B is therefore
equivalent to nonnegative valuation at every height-one prime of B. At a
prime not dividing d this is automatic. The remaining primes are exactly
the retained p_i, and the local-ring identification gives

    ord_(p_i)(s) >= k m_i,
    m_i = ord_(p_i)(d).

This proves

    J_k = S intersect d^k B
        = intersection_i p_i^(k m_i, symbolic).

The omission of height-one divisors of d whose generic points are outside X
is essential and is correctly implemented: such a divisor can contribute no
valuation condition to membership in B.

### 2. Divisorial and reflexive powers

There are finitely many p_i because a principal divisor on a Noetherian
normal affine scheme has finitely many height-one components. The valuation
description is precisely the section description of the divisorial sheaf:

    J_k = Gamma(Y, O_Y(-k C)),
    C = sum_i m_i V(p_i).

At every height-one prime other than the p_i, localizing the finite
intersection gives the unit ideal. Hence J_k is a nonzero divisorial
rank-one S-ideal and is reflexive. The same height-one calculation gives

    v_p(J_1^k) = k v_p(J_1)

for every height-one p. Taking the reflexive hull, which is determined by
these height-one valuations in a normal domain, yields

    J_k = (J_1^k)^(double dual).

This is a reflexive-power statement, not an assertion that J_k equals the
ordinary product J_1^k. The packet keeps that distinction. At a singular
point the symbolic/divisorial formula remains valid, while ordinary
principal powers require a separate Cartier or Q-Cartier hypothesis.

The argument also handles the empty retained set: the intersection and C
are then the unit ideal and zero divisor respectively, consistently with
the possibility that d is a unit on the open source.

### 3. Smooth-local principalization

At a smooth point q of Y, S_q is a regular local UFD. Every retained
height-one prime through q has a local equation c_i, and localization of
the finite intersection in (1) gives

    (J_k)_q = intersection_i (c_i^(k m_i)).

Distinct height-one primes give nonassociate irreducibles in the UFD, so
the intersection of these principal powers is their product. With

    c = product_i c_i^(m_i),

this is exactly

    (J_k)_q = c^k S_q.

All retained components through q must be included; a chosen boundary
equation alone is not enough. At a singular q the packet does not promote
this formula. If ell*C is separately proved Cartier near q, then the
subsequence identity

    (J_(ell*k))_q = (c^k)

is valid for a local equation c of ell*C. No global Q-factoriality is
silently assumed.

### 4. Analytic and formal base change

At a smooth complex algebraic point, the map from the algebraic local ring
to its analytic local ring is faithfully flat, and completion is faithfully
flat as well. Therefore the finite principal equality above extends to

    (J_k)_q tensor O_(Y,q)^an = (c^k)

and likewise formally. The algebraic finite intersection is taken before
base change; no infinite intersection is exchanged with completion.

An algebraic prime equation may factor into several analytic branches.
The image of c must retain every such branch and its multiplicity. This
does not alter the extended principal ideal. The packet also correctly
keeps packet 07's category warning: analytic target branch factors f and g,
after pullback, live in the meromorphic function field of the analytic
source germ. They cannot be assigned values in C(x,y) without a separately
proved adapter.

### 5. Cyclic-node control

The stated control is an exact check of why missing primes are omitted.
Take

    S = Q[s,t],       B = S[s^(-1)],
    U = s^e,          V = t,           d = U V = s^e t.

The open source is D(s), so the s-axis is missing and the t-axis is
retained. Directly,

    J_k = S intersect s^(e k) t^k B
        = S intersect t^k B
        = (t^k) S.

The last equality follows from the t-adic valuation in the UFD S; inverting
s cannot remove the required t^k factor. Thus the control's retained
equation is t, while inserting the missing factor s^(e k) would be wrong.
This agrees with the packet's symbolic formula and with the separate TD-3
cyclic membership control. The symmetric orientation is identical after
exchanging the two coordinates.

### 6. Deduction of (4) and the valuation scope

Review 126 supplies, conditionally on this retained-prime equality, the
finite-module containment

    J_k S_O contained in (f^k,g^k) S_O^vee.

At a smooth q, substitute (J_k)_q=(c^k). The codifferent is finite after
localization, so one fixed nonzero a in the analytic source local ring T
clears its denominators for every k. This gives

    a c^k in (f(P,Q)^k,g(P,Q)^k) T

for all k, which is equation (4). For any centered divisorial valuation v
of the meromorphic function field of T, membership in the right-hand ideal
implies

    v(a) + k v(c)
      >= k min(v(f(P,Q)), v(g(P,Q))).

The same a works for all k. Dividing by k and letting k grow yields

    v(c) >= min(v(f(P,Q)), v(g(P,Q))).

If the right side exceeds v(c) by a positive integer Delta, an integer
k > v(a)/Delta contradicts (4). This is a valid finite witness once the
actual retained primes, local ring, and valuation have been supplied.
It is not a proof that Delta is positive for any global Keller map.

The packet's warning that the valuative inequality is weaker than the
all-k ideal containment is correct. Passing the inequality cannot be used
to reconstruct (4).

REPLACEMENT ARGUMENT: none required.

CONDITIONAL SUFFIX THAT SURVIVES:

Under the stated open-embedding hypotheses, equations (1)--(3) give the
exact retained divisorial ideal and its smooth-local principalization.
Combined with review 126's trace-dual containment, equation (4) and its
analytic valuation consequence follow at every supplied smooth source
point. This closes the localization interface only.

UNNECESSARY DEPENDENCIES:

* No ordinary-power equality is needed at singular points.
* No global Q-factoriality or global principal equation for C is needed.
* No completion/intersection interchange is used.
* No algebraic valuation is needed for the analytic inequality itself.

NON-CLAIMS:

* The packet does not identify retained primes from a graph or abstract
  local cover.
* It does not prove a positive valuation deficit or a source-uniform
  deficit.
* It does not silently convert analytic branch factors into rational
  functions in C(x,y).
* It does not identify the finite-pencil cokernel with M_P or establish
  unrestricted JC2.

REOPENING CONDITION:

Any downstream use must provide the actual retained/missing height-one
labels and pullback multiplicities. A use of algebraic function-field
valuations for f(P,Q), g(P,Q) additionally requires a certified
analytic-to-algebraic model. Only after those checks can a positive Delta
be treated as a finite obstruction.
