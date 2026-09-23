# The actual cyclic chart and the rooted finite tail

23 September 2026. AUTHOR-PROOF; independent review pending.
Base: `286cddefa9f3eaef27bfee988c9fe58b2d3f8dbc`.
Owner: chart-tail-dictionary-low. No authoritative status change.

## Statement and source carrier

Let R=C[P,Q] subset S=C[x,y] come from an actual plane Keller pair,
and let Y be the normalization of Spec R in Frac S. Fix ONE actual
missing prime M of X=Spec S in Y. Apply the reviewed singular-chart
construction to V=X union M, retaining the repairs in its Luna review.
Write its action as (u,c) -> (epsilon u,epsilon^(-e)c), of order g,
where e is the generic normal ramification index along M. The Kummer
degree is q=-v_M(x); g divides q but g need not equal q.

Use the relatively minimal plane-source resolution of reviewed
actual-gluing/02, with the same M as root and its finite type-4 arm
Mtilde--E_1--...--E_s. Write E_i^2=-b_i, b_i>=2, and put

    alpha=det tridiag(b_1,...,b_s; -1),
    beta_tail=det tridiag(b_2,...,b_s; -1).

For an empty arm use (alpha,beta_tail)=(1,0). Then

    H := alpha = g,             beta_tail*e = -1 (mod g).

The second congruence is vacuous when g=1. When g>1, beta_tail is
the representative in {1,...,g-1} of (-e)^(-1), not of -e.
The tail order is read from the end adjacent to Mtilde.

## Exact premises, novelty, and the potential bad bridge

Inputs at the above base are:

* `research/autonomous-20260922/singular-chart/01-singular-source-retained-chart.md`
  and `review-luna/review.md`: the actual pair near its unique possible
  singular point is (C^2,{u=0})/1/g(1,-e), with gcd(g,e)=1;
  for g>1 one has g<e. We use the repaired reviewed scope.
* `research/frontier-parallel-20260921/T123/actual-gluing/02-minimal-source-caps-and-meridians.md`
  and `review-opus/review.md`: the actual minimal source arm, its ordering,
  and the continuants. We use its reviewed Borisov arm premise. Its
  repaired collar identification is compatible but unnecessary here.

The novelty check finds alpha=local quotient order already asserted in
`research/frontier-prompts-20260921/T123-GLUING/proof.md` section 8,
and the oriented congruence already derived in actual-gluing/04 section 3.
Theorem QS in `docs/ramification-controls-normalization-singularities.md`
already has the local character and endpoint identification at author level.
This note reconstructs the same-source bridge and extracts the congruence
without the extra marked infinity corner of packet 04. It claims no new
excluded Keller class and does not promote QS or the old section 8 suffix.

The first bridge requiring proof is that the tail contracts in THIS Y to
the point uniformized by THIS chart. Merely matching cyclic numerical
passports or choosing a lens-space filling would not establish it.

## Same-source contraction and determinant

Let T be the resolved projective plane source and phi:T->P2 the resolved
map. Restrict to T_aff=phi^(-1)(A2_target). This is proper over the affine
target. Its Stein factor is Y: its function field is Frac S, and its
finite normal Stein factor is the integral closure of R in that field.
Thus there is a proper birational morphism rho:T_aff->Y.

On the original plane rho is its given open embedding into Y. A curve
contracted by rho is also contracted by phi, because Y->A2_target is
finite. Conversely, a curve contracted by phi is contracted by rho.
The only such curves on T_aff are the finite constant/type-4 curves:
there are none in the original plane, where the map is etale, and the
infinity/type-1/type-2 components have been removed. A type-3 component
maps onto a curve and is not contracted.

By the reviewed arm premise, all exceptional curves attached beyond the
chosen Mtilde form exactly the displayed connected arm, and no such arm
joins different type-3 curves. The proper birational map to a normal
surface has connected fibres and is an isomorphism off its exceptional
locus. Its nontrivial fibre over M is therefore exactly that arm. This
identifies its contraction with the singular point on M in Y, hence in
the open V. The chart is a uniformization of this same germ, not a
new finite normalization. Minimality b_i>=2 excludes a nonempty
exceptional chain over a smooth point: a nontrivial birational morphism
between smooth surfaces factors through a (-1)-curve in its exceptional
locus. Thus an empty arm is precisely the smooth case g=1.

For a nonempty arm, the oriented boundary of its negative-definite
plumbing is the link of this singularity. Its first homology is the
cokernel of the intersection matrix: this follows by the relative
homology sequence of the plumbing, whose spheres freely generate H_2
and whose H_1 is zero. Its order is alpha. On the chart, gcd(g,e)=1
makes the cyclic action free on the unit 3-sphere. The link is S^3/mu_g,
with fundamental group and first homology Z/g. Hence alpha=g.
This comparison uses the actual exceptional neighbourhood; it does not
replace an unknown cap by a filling with matching homology.

## Rooted congruence by adjunction

Let D be the full reduced source boundary on T. The pulled-back target
volume form omega=dP wedge dQ is a rational canonical form and has no
zero or pole on the original plane. Thus

    div(omega)+D = sum a_C C

is an integral representative of K_T+D supported on boundary curves.
At the generic point of Mtilde its coefficient is a_M=e, since
ord_M(omega)=e-1. Put a_i=a_(E_i). Adjunction on the rational SNC
boundary gives

    (K_T+D).E_i = valency(E_i)-2.

The interior tail vertices have valency two; the terminal vertex has
valency one. Consequently, with B the positive tail matrix,

    B*(a_1,...,a_s)^t = e*(1,0,...,0)^t+(0,...,0,1)^t.

For s=1 this means b_1*a_1=e+1, with both contributions present.
Cofactor expansion gives (B^-1)_(1,1)=beta_tail/alpha and
(B^-1)_(1,s)=1/alpha. Hence

    alpha*a_1=beta_tail*e+1.

Integrality of a_1 proves the claimed congruence. This proof uses no
target knot, Seifert fibre, residue-degree-one assumption, collar matrix,
or special-infinity corner form. It also fixes the endpoint orientation.

## Hostile calibration and character check

For g=5,e=7 the second weight is a=-7=3 modulo 5. Rooting at the image
of {u=0}, the fan lattice is N=Z^2+Z*(1,3)/5. Its successive primitive
rays from that divisor to the other axis are

    v_0=(1,0), v_1=(2,1)/5, v_2=(1,3)/5, v_3=(0,1).

Adjacent determinants are 1/5, so each cone is smooth in N.
The equations v_0+v_2=3v_1 and v_1+v_3=2v_2 give the rooted minimal
chain [3,2]. Thus alpha=5, beta_tail=2, a_1=(14+1)/5=3,
and a_2=2. Direct adjunction is 3*3-2=7 and 2*2-3=1.
Reversing the chain gives [2,3], beta_tail=3 and
beta_tail*e+1=22, not divisible by 5. Silently replacing the second
weight by its inverse likewise changes the marked pair; the normal
character of u is fixed as weight one. Inverting the generator changes
BOTH weights and is harmless only when they are renormalized together.

This exact local calibration is not an assertion that a Keller source
with these values exists. It checks the marking, not global existence.

## Consumer and limits

Consumers may now substitute the local chart g for the actual finite
tail determinant H=alpha on this same prime and use beta_tail*e=-1.
In particular g<e for a singular chart gives alpha<e without any
identification of g with the global Kummer degree q. It gives no cap
filling order or exterior slope unless the relevant marked collar and
corner hypotheses are independently supplied.

No cap surgery, covering authority, inverse identity, new JC2 exclusion,
or universal integrality theorem is proved. The dimension-two input is
the exceptional curve chain and surface adjunction. Nothing asserts
invertibility of the three-dimensional control in
`docs/control-normalization.md`; that control has no such surface-tail
argument. This is a dictionary, not a universal proof attempt.

Review freeze: `frozen.patch` contains this author proof as a new-file
patch; `freeze.json` records its SHA-256 and exact base, along with
hashes of the source inputs. The manifest and patch are excluded from
their own digest. No independent review is claimed.
