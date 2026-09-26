# Y-side fibration: valid structure, missing map, and all-component controls

23 September 2026. ChatGPT connector session. **AUTHOR-PROOF / independently
unreviewed.** Frozen read base: `e0a0211c7253999c5506388e1dae6072dd1a9013`.
This is an additive contribution. It changes no authoritative cell status.

## Contract and outcome

The proposed R1/R2/R4 attack is in
`research/coord-20260922/fable-advice/advice.md`, sections 1, 2 and task T2.
The actual target is a finite morphism `pi:Y -> A^2` whose restriction to a
specified open `U = A^2_(x,z)` is Keller. Its missing curves are `M_j`.

**Outcome:** the proposed surface-only shortcut does not close those cells.
The affine ruling must be distinguished from a ruling over `P^1`, and the
existence of a suitable surface/fibre configuration is not an exclusion.
Below there are smooth affine controls with **any number h >= 1 of disjoint
missing affine lines**, `U=A^2`, `pi_1(Y)=1`, `chi(Y)=1+h`, an affine-base
ruling with total fibre excess h, positive canonical coefficients on all
missing lines, and even an exact extension of the original volume form.
No finite Keller morphism to the target is supplied by these controls.

These controls refute a contradiction from that conjunction of surface
properties. They do NOT refute the possibility of obtaining new information
by coupling the SAME surface to its actual finite map and marked target.

## 1. What follows, and what was not justified

For smooth Y containing U=A^2 as a dense open:

* Y is rational and already contains an A^1-cylinder (U itself).
* Every loop in Y can be moved away from its divisor complement U, so the
  inclusion induces a surjection on fundamental groups; hence pi_1(Y)=1.
* For h disjoint missing A^1-curves, Euler additivity gives chi(Y)=1+h.
* Divisor localization gives Pic(Y)=direct_sum_j Z[M_j]. Indeed Pic(U)=0,
  and units of U are constants, so there are no relations among these
  boundary classes coming from units of U.

An A^1-fibration on an affine surface need not have affine base. The
surface theorem permits affine AND complete type. In particular
`pi_1(base)=1` leaves both `A^1` and `P^1`; it cannot select A^1.
For a fibration with generic fibre A^1 and every special reduced fibre a
disjoint union of r_b affine lines, the correct topological identity is

    chi(Y) = chi(base) + sum_b (r_b - 1).                 (1)

Thus the sum is h over A^1 but h-1 over P^1. This says nothing about which
missing curves lie in which fibre unless their verticality is established.
Multiple fibres enter (1) by their reduced support, not their multiplicity.

For a true Keller map on a smooth Y, the source volume extends as

    omega = kappa^(-1) dP wedge dQ,
    div_Y(omega) = sum_j (e_j-1) M_j.                    (2)

In addition omega is exact. These stronger facts are ALSO satisfied by the
controls below, with specified positive coefficients interpreted as would-be
`e_j-1`. Still missing are the functions P,Q, their finite joint map, and the
prescribed residue maps and target curves.

## 2. An explicit one-boundary model, including exact source volume

Fix an integer a>=2. In P^1_x x P^1_w let S be the graph of the degree-a
map x -> x^a. Put Y_a=(P^1 x P^1) minus S. Its divisor S has bidegree (a,1)
and is very ample. Embedding by O(a,1), Y_a is closed in the affine
complement of the hyperplane defining S. Hence Y_a is smooth and affine.

Let M be the fibre x=infinity with the point on S removed. Then M=A^1.
The complement U=Y_a minus M is exactly A^2 with coordinates

    x,              z=1/(w-x^a).

The value z=0 means w=infinity. The inverse in homogeneous coordinates is
`w=[x^a z+1:z]`, so this is an actual isomorphism, not a birational chart.

Over the other base chart u=1/x use

    c=w/(u^a w-1).

It parametrizes every point of the fibre except S; its homogeneous inverse
is `w=[-c:1-u^a c]`. The transition between the two whole affine charts is

    x=u^(-1),           z=u^(2a)c-u^a.                  (3)

M is u=0 in this chart. In particular

    omega=dx wedge dz=-u^(2a-2) du wedge dc,             (4)

so omega is regular with divisor (2a-2)M. More strongly, the original
primitive beta=-z dx extends regularly:

    beta=(u^(2a-2)c-u^(a-2)) du,        d beta=omega.    (5)

The condition a>=2 is used in (5). There is no inference here from a
vanishing generic period to a global regular primitive: (5) IS that primitive.

The projection x:Y_a -> P^1 is a locally trivial A^1-bundle. Therefore
pi_1(Y_a)=0, chi(Y_a)=2 and H_2(Y_a,Z)=Z. This is a concrete warning against
selecting an affine base merely from simple connectivity.

There is ALSO a compatible affine-base ruling z:Y_a -> A^1. For z!=0 the
fibre lies in U and is the complete source line with x arbitrary. At z=0,
(3) gives the scheme-theoretic fibre

    L + a M,                                            (6)

where L={z=0} in U is reduced and disjoint from M. There are no other
special fibres. Thus the exact proposed one-degenerate-fibre shape is
consistent, even with the exact regular volume in (4)-(5).

For a=2 this is a smooth affine A^2 extension with K=2[M], the coefficient
required by a would-be normal ramification index e=3. It is not a Keller
counterexample: no appropriate finite map pi has been constructed.

## 3. Any number of missing curves, with the same strong properties

Choose h>=1 distinct points p_1,...,p_h on M. Blow up these points:

    b: Yhat -> Y_a,

write M' for the strict transform and E_j for the exceptional curves, and
put

    Y_(a,h)=Yhat minus M'.

This surface is affine. To verify that assertion locally on Y_a, choose a
local equation t of M, and let I be the ideal of the selected centres in
an affine neighbourhood. The element t belongs to I. The complement of M'
in Bl_I(Y_a) is the standard affine blowup chart

    Spec(A[I/t]).

At a centre, M is smooth and I=(t,v); the chart adds v/t and deletes exactly
the strict transform of M. Away from the centres on M it is empty, and away
from M it is unchanged. These local descriptions make the morphism
Y_(a,h)->Y_a affine, hence its source affine. Smoothness follows from the
blowup of distinct smooth points and passage to an open subset.

The original U is unchanged. Each added curve is
`E_j minus (E_j cap M') = A^1`, and they are disjoint. Thus

    Y_(a,h) minus U = disjoint_union_j (E_j cap Y_(a,h)),
    pi_1(Y_(a,h))=0,              chi(Y_(a,h))=1+h.       (7)

Pull back omega and beta from (4)-(5). A blowup at a smooth point of a
zero divisor of order k adds an exceptional zero of order k+1. Here

    div_Y_(a,h)(b^*omega)=(2a-1) sum_j E_j,
    d(b^*beta)=b^*omega.                                 (8)

This can be checked directly: in the chart u=t, c-c_j=t v,
`u^(2a-2) du wedge dc=t^(2a-1) dt wedge dv`.
Consequently every coefficient in (8) is positive; the would-be indices
are e_j=2a. These are coefficients of the explicit source form, NOT
ramification indices of an unspecified morphism.

The compatible affine ruling z has exactly one special fibre

    L + a E_1 + ... + a E_h.                             (9)

Its components are disjoint affine lines, its multiplicities have gcd one
because L is reduced, and its component excess is exactly h. This meets the
proposed R2 statement for h=2 and its proposed extension to arbitrary h.

Hence smoothness, an A^2 interior, all missing components A^1, simple
connectivity, Euler number, affine ruledness, the exact fibre excess,
positive canonical coefficients and a regular exact original volume do
not alone exclude one, two, or arbitrarily many missing components.

## 4. The actual cross-cell obligations that remain

R1/R2: derive information about the finite pair (P,Q) on this very Y, not
just its A^1-fibration type. The cap contract is not supplied by (1)-(9).
R3: the number of missing components is not bounded by this surface package.
R4: `z|M_j=constant` concerns a SOURCE ruling. It says nothing by itself
about the unrelated finite residue degree of `pi|M_j` onto a TARGET curve.
See `corank_one_residue.md` for a valid all-index derivative restriction.
R5: no singular-normalizer conclusion is proved here.

The original 65% prediction for a multi-cell closure from the unverified
Y-side shortcut is not mathematical evidence and should not guide a status
promotion. No whole FA/06 cell is declared closed by this note.

## Synchronization with the concurrent R1 result

Before publication, main advanced to `827092b880452a8117444864cf4b86f4e44c39db`.
The new packet `research/coord-20260922/w7r2-r1-yside-fibration-cap/`
and its fresh `review-opus/review.md` discharge the I>=2 restriction in
R1's CAP adapter at the explicit smooth one-prime residue-one coprime
scope. They explicitly do NOT use the incomplete fibration argument.
This note does not reopen or contradict that map-dependent cap result.
Its controls concern the weaker surface-only shortcut, and explain why
the finite map and the actual marked cap cannot be omitted.

## Sources, prior art, and checks

* Dubouloz--Kishimoto, *Families of affine ruled surfaces: existence of
  cylinders*, Nagoya Math. J., DOI 10.1017/nmj.2016.22, introduction and
  section 1.2 (full HTML read): affine versus complete type is explicit.
* The general Hirzebruch-section consistency construction was independently
  located in the public research note `alok/jacobian-two`,
  `docs/smooth-normalization-hostile-models.md`, section 1. It is an
  unreviewed research source, not an imported theorem. The concrete charts,
  exact primitive, and all-h affine modification above are proved here.
* Existing internal source charts already use a P^1 ruling:
  `research/final-assembly-20260921/06-coverage-refresh-20260922.md`, section 7,
  (E4). This note does not call that a new reduction.
* `check_constraints.py` uses exact QQ arithmetic for the chart determinant,
  primitive and multiplicities; topology and affineness are justified above,
  not by the finite checker. No independent mathematical review was performed.
