# Whole-plane contraction versus finite-mate escape

MODE / RESULT: DISCOVER -> REPAIR; actual-source constraints and precise block.
Consumer: B0_NEW_GLOBAL_INPUT. Worker evidence, unreviewed; no promotion.
Base commit: `d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa`.
Tracked full-patch SHA256 (`git diff HEAD --binary`): `3e22c72aedc2a206dc029a0cb01c060215256b090ff3b1d64ce9238b6d088229`.
Input SHA256:
- `docs/agent/mathematical-contract.md`: `9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5`
- `literature/chau-2014-two-rational-polynomials-0804.3172v3.pdf`: `1d7866640620f426e47c6ba151242edc74306c5475ac8a45b58b4d50ab9e5acd`
- `research/jobs/B0/sol-global-pencil-20261002/sol-primary-audit.md`: `bba870bd3db8ab58d0899bc721fe249597ae77bcc4b297bb6408b98d731ea702`
- `research/jobs/B0/sol-global-pencil-20261002/sol-vanishing-cycles.md`: `1a32f91948d082cf4bc45326b885ca386beccffe9fdf36b6e6db616a7060b348`

TERMINAL CLAIM: Exploit the full polynomial Keller source X=A2, its
H1(X,Z)=0, global polynomial pencil primitives, and commuting Hamiltonian
lifts, to rule out all source-infinity escape over finite target values.
FIRST GAP: source contractions need not stay in the covering complement;
polynomial horizontal vector fields need not have established complete
flows. Proving completeness here would prove the inverse theorem.
FALSIFIER: the full-source identity Keller map already defeats avoidance
of a retained divisor by contraction. No full Keller noninverse is claimed.
CHECK: exact algebra, actual-source divisor/homology argument, and the
primary theorem at its literal branch scope.

## 1. A genuinely full-source retained-divisor constraint

Write F=(P,Q):X=A2 -> T=A2, J(P,Q)=kappa nonzero. F is dominant and
quasifinite. For any irreducible target polynomial h in C[u,v], the
nonconstant polynomial h(P,Q) cannot be a unit of C[x,y]. Thus

    D=V(h(P,Q)) is a nonempty affine source divisor.

Every irreducible component of D maps dominantly onto V(h): it cannot
map to a point because F is quasifinite. At a generic smooth target point,
etaleness makes the pullback vanish to order one. Hence h(P,Q) is
squarefree, and every component is a genuine retained unramified prime,
not an arbitrary mark assigned after monodromy.

In particular, no target curve can be wholly omitted. More strongly,
the constructible omitted-image set has dimension zero: if it contained
an open subset of an irreducible curve, the source divisor just produced
would have to map into its finite complement, contradicting quasifiniteness.
This does not exclude loss of some sheets over a curve.

Let D have s irreducible components. Since H1(A2,Z)=H2(A2,Z)=0,
the relative-homology/excision sequence for an affine divisor gives

    H1(X\D,Z) = direct sum_(j=1..s) Z [meridian(D_j)].

Singular points do not alter these degree-one meridian generators. For a
single irreducible target divisor, each meridian maps to its positive
unramified target meridian. Thus the induced map on these H1 groups is
surjective. This uses the actual entire plane, no source pole divisor,
and every retained preimage component. It is not an ordinary-generation
claim for the nonabelian complement group, nor a covering-sheet argument.

The exact same sequence identifies the obstruction to a proposed source
contraction: a meridian is nullhomologous in X by a disk meeting D once,
while its class in X\D is nonzero. H1(X)=0 does not produce a disk avoiding D.

## 2. Named falsifier of the precise contraction inference

Use the actual polynomial automorphism F=(x,y), and the target divisor
E={v=0}; its actual retained source divisor is D={y=0}. In the punctured
fiber {x=c,y!=0}, the loop gamma(t)=(c,exp(it)) has nonzero integral H1.
It bounds the standard disk in the full plane and even the full fiber,
but every such homological filling has intersection number one with D.
Its canonical differential eta_x=-dy has zero period nevertheless.

This FULL A2 Keller control refutes exactly

    H1(X)=0 + global polynomial primitives
    => source contractions can be chosen in X\F^(-1)(E).

Here E is a test divisor, not a nonproper curve. Therefore this does not
refute a theorem using additional special properties of the actual
nonproper curve. It shows that those properties must enter before the
contraction is lifted; ambient contractibility alone is insufficient.
No localized control is reused as a substitute for the original source.

## 3. The actual polynomial frame isolates the remaining analytic gap

The global polynomial horizontal lifts are

    V_P=(Q_y partial_x-Q_x partial_y)/kappa,
    V_Q=(-P_y partial_x+P_x partial_y)/kappa.

They satisfy V_P(P)=1,V_P(Q)=0,V_Q(P)=0,V_Q(Q)=1 and commute:
their bracket kills P,Q, whose differentials form a basis everywhere.
They are a global frame on X. All complementary polynomial primitives
are uniform across parameters, but that says nothing further about how
long an integral curve of this frame remains inside X.

Lifting a finite target path (u(t),v(t)) is exactly solving

    z'(t)=u'(t)V_P(z(t))+v'(t)V_Q(z(t)).

There are no coefficient poles at finite source points. Failure of
continuation can still mean |z(t)| tends to infinity in finite time with
both u(t),v(t) bounded. Contractibility does not give an a priori bound
for this differential equation. Local commuting flows supply a local
affine structure, not complete global path lifting.

An exact useful equivalence survives: both polynomial frame fields are
complete for all complex times if and only if F is an automorphism.
For the forward direction, the complete commuting flows give a C2-action.
All its orbits are open because the frame spans TX; connectedness gives
one orbit. F intertwines the action with target translations, so isotropy
is trivial. The orbit map is a global holomorphic inverse. Hence F is
bijective; it is birational, and its rational inverse is regular everywhere,
therefore polynomial. The reverse direction is conjugation of the two
complete constant target translation fields by a polynomial inverse.
Consequently asserting completeness from this frame alone is the missing
inverse producer, not an already-established consequence of no source poles.

## 4. Chau's producer cannot rotate away the remaining finite-mate germs

Primary read: Nguyen Van Chau, Plane Jacobian Conjecture for rational
polynomials, arXiv:0804.3172v3 (23 May 2010), author pp.2-3, Theorem4
and its complete proof. The local PDF was used, not an earlier version.
The statement is unconditional for a Keller pair: for each finite c0,
there are Delta and R such that the mate-polar germs

    F^(-1)(Delta x {|Q|>R}) -> Delta

are analytically fibred. The proof uses the nonproper curve's simultaneous
approach to (infinity,infinity) and an actual unbranched covering of the
strip. Apply this separately to each fixed GL2 frame (f,g).

Now take any source-infinity escape germ with P -> p0 and Q -> q0 finite.
For every fixed GL2 frame, f -> ap0+bq0 and g -> up0+vq0 are both finite.
Such a germ NEVER becomes mate-polar by changing pencil direction. This
is a universal geometric invariance, not a selected-direction example.
The global polynomial primitives, being linear combinations of P,Q,
also have finite limits on this germ. Their exactness does not conflict
with it. Chau's pole-strip transport therefore leaves precisely these
finite-mate escape germs untouched in every frame simultaneously.

Nor does Stokes provide positivity: dx wedge dy is an exact holomorphic
two-form, not a positive area form on a real filling disk. A zero integral
of it does not rule out a source filling intersecting the retained divisor
or going through a finite-mate infinity degeneration.

## 5. Repaired boundary and next distinct action

The full-source premises force real retained-divisor and polynomial-frame
constraints; neither was discarded. The exact first unsupported bridge is
extending a source nullhomotopy or horizontal transport THROUGH the actual
finite-mate exceptional target locus without source escape. No affine
critical point exists, but that does not supply continuation at infinity.

The surviving suffix is complete: an a priori boundedness/continuation
argument for this joint polynomial frame over every finite target path
would make the local inverse global and finish. Chau already supplies the
mate-polar strip case; the remaining required estimate must explicitly
control BOTH bounded outputs while x,y escape. It cannot be obtained by
rotating a finite-mate germ into a polar germ, or by contracting in X and
silently retaining complement avoidance.

NEXT DISTINCT ACTION: seek an original-source a priori bound for this
specific commuting polynomial frame near a joint finite-target escape,
or a compactification inequality eliminating all such germs. Covering
sheet-permutation integration belongs to the controller's covering team.
NON-CLAIMS: no nonproper Keller example, no complete-flow proof, no new
normal-generation/ordinary-generation transfer, no theorem promotion.
