# Exact controls for the proposed geometry reduction

21 September 2026. FALSIFY / REPAIR; author packet awaiting independent
review. No repository edits or finite-stratum scan. Consumer: prevent an
invalid universal reduction in torsion/22--24 while retaining the ordinary
graph-dual exclusion and the distinct maximal-cusp universal-space route.

Frozen claims read: torsion/22 and torsion/23 at
`f09ea62834f5086383bcc85a5b315aba7c3e58b6`; subsequently torsion/24 at
`6c5532b4b64b1c74e04f502672a8788cb84eb1fd`.
At checkpoint `f6540e0aa98ab3d4c4053ed9c1260f9881740b6a`, note 22 had
only added scan data and notes 23--24 were unchanged at the relevant claims.
Established geometric input: the exact canonical
quartic complement calculation in C/14, independently checked in C/20.
The current fixed RNS frame has `1<r<s`, coprime; this restriction is
explicit in `docs/literature.md`, section B. A polynomial target
automorphism need not preserve that degree-reduced frame.

## Outcome and first invalid implications

1. Literal A' is false for the coprime polynomial curve `(t^3,t^5)`.
   This control belongs to the already treated common-power/link sector.
2. The unqualified extension in note 23 to all irreducible polynomial
   curves, and its assertion that every `m'>1` component is abelian, are
   also false for a non-link family obtained by an explicit polynomial
   target shear of the canonical quartic. That family has reduced degree
   ratio `(1,2)` and therefore does not refute a conjecture restricted to
   the fixed RNS frame `1<r<s`.
3. Even geometric membership in the graph-dual stratum **including all
   degenerations** does not imply a `B_n` complement. Monomial graph
   duals give torus-knot groups. Thus the group conclusion in note 23
   needs another hypothesis besides A' and its proposed product property.
4. The note-24 implication “the value-braid image contains a half twist,
   therefore the complement is abelian” fails without further structure.
   The same canonical quartic supplies an exact countercontrol, even
   with full permutation monodromy.

No counterexample to the narrowly stated ordinary, primitive, fixed-frame
conjecture below is claimed. Nor is any target curve a Keller source.

## 1. The common-power control already defeats literal A'

Take `p=t^3`, `q=t^5`. This is the primitive polynomial normalization of
`y^3=x^5`, with coprime degree pair `(3,5)` in `1<r<s`, one infinity
place, and

    q'/p'=(5/3)t^2.

Its complement group is the `(3,5)` torus-knot group

    <u,v | u^3=v^5>.

The quotient obtained by also killing the common central element is
`C_3 * C_5`, so the group is nonabelian. This directly contradicts
torsion/22's unrestricted coprime-degree A'. The singularity is not an
ordinary cusp: it has branch type `(3,5)`. The reviewed common-power
adapter already supplies its marked link-group model, so it is excluded
as a complete Keller nonproper divisor. That exclusion does not make
the geometric conjecture as written true.

Likewise “r=2, always abelian” in note 22 is false without qualifiers:
`(t^2,t^3)` has trefoil group `B_3`. It is another treated link control.

## 2. An exact non-link family off the literal graph-dual condition

Use the canonical quartic

    p(t)=t^3-3t,            q_0(t)=t^4-2t^2,
    F(x,y)=x^4+(6y-2)x^2-y(y-3)^2.

C/14--20 establish that its complete affine complement is `B_4`.
For every integer `k>=2`, apply the polynomial automorphism

    Phi_k(x,y)=(x,y+x^k),       Phi_k^(-1)(x,y)=(x,y-x^k).

The resulting curve is defined exactly by `F(x,y-x^k)=0` and has
primitive polynomial normalization

    p(t),       q_k(t)=q_0(t)+p(t)^k.

It has the same two ordinary cusps and one ordinary node. Its complete
complement, component meridian, and actual peripheral group are carried
by the ambient automorphism; in particular its group is still `B_4`.
Its coordinate degrees and derivative ratio are

    (deg p,deg q_k)=(3,3k)=3(1,k),
    q_k'/p'=(4/3)t+k p(t)^(k-1),
    deg(q_k'/p')=3(k-1)>1.                             (1)

For `k=2` the explicit control is

    p=t^3-3t,
    q_2=t^6-5t^4+7t^2,
    q_2'/p'=2t^3-(14/3)t.

Its cusps are `(-2,3),(2,3)` and its node is `(0,3)`. An affine
reparametrization cannot turn the cubic derivative ratio into a linear
polynomial. This refutes note 23's literal `m'>1 => abelian` consequence.

This is outside every meridian-preserving classical link-group sector,
not merely outside the displayed common-power equation. Here is an exact
group obstruction. In `B_4`, the three commuting pure braids

    sigma_1^2,   sigma_3^2,   Delta_4^2

generate `Z^3`: their pairwise linking vectors are respectively
`e_12`, `e_34`, and the all-ones vector in `Z^6`, which are independent.
Also `H_1(B_4;Z)=Z`. A classical link group with this abelianization would
have one component and hence be a knot group. Nontrivial classical knot
groups have cohomological dimension 2; the unknot group is cyclic.
Neither can contain `Z^3`, since cohomological dimension cannot increase
on taking a subgroup and `cd(Z^3)=3`.

The classical dimension statement was checked directly in the opening
paragraph of Jonathan Hillman's primary paper
[*The groups of fibred 2-knots*](https://www.maths.usyd.edu.au/u/pubs/publist/preprints/2010/hillman-11.pdf),
page 1; the statement there concerns ordinary classical knots, not just
the higher-dimensional knots studied subsequently. The linking-vector
calculation above is independent of that import.

Thus no polynomial target automorphism can turn this family into a
common-power curve with the reviewed marked link model: such an
automorphism would preserve its non-link complement group.

### Exact fixed-frame limitation

Equation (1) has reduced slope `(r,s)=(1,k)`. The current RNS survivor
frame assumes `1<r<s`. Therefore this family is not an off-stratum
counterexample **inside that fixed reduced frame**. Undoing `Phi_k`
returns the ordinary `(3,4)` graph dual, so it is already within the
ordinary-family exclusion after faithful coordinate transport. It is
new control of the coordinate quantifier, not a new unexcluded source
family. No claim that every target automorphism preserves Chau degree
data, or that every polynomial curve occurs as a Keller nonproper curve,
is made.

Under an actual polynomial target automorphism the source map must be
changed to `Phi_k o (P,Q)` and its labels transported. Its Jacobian
remains unchanged because `det D Phi_k=1`, but the RNS degrees and the
common ratio must then be recomputed. Keeping the old degree passport
after this shear would be an invalid source adapter.

## 3. Graph-dual degenerations need their own complement theorem

For every `n>=4`, take `p=t^(n-1)`, `q=t^n`. Then

    q'=[n/(n-1)] t p'.

This satisfies the literal graph-dual derivative condition, and is a
degeneration obtained from a monomial polynomial graph. Nevertheless
its group is the `(n-1,n)` torus-knot group, not `B_n`. The latter
contains the `Z^3` subgroup just exhibited in its first four strands;
the former is a classical knot group of cohomological dimension 2.

Consequently the geometric assertions A' and P, even if suitably
repaired, do not alone give note 23's displayed product of braid groups
when “and its degenerations” is included. The ordinary-family theorem
requires squarefree `H=f'' disc(q_t)`; the monomial has
`H=constant*t^((n-2)^2)` and explicitly violates this hypothesis.
A finite subgroup fingerprint for one `E_6` degeneration cannot remove
this boundary. These monomial cases are link-excluded, but other
degenerate members require an actual group or source exclusion theorem.

## 4. Exact control of the proposed half-twist shortcut in note 24

Keep the canonical quartic but use the invertible linear target change

    u=p+q_0,       v=q_0.

Its complement is still `B_4`, and `F(u-v,v)` is monic of degree 4
in `v`, so projection onto `u` is a legitimate monic braid projection.
On the normalization,

    u(t)=t^4+t^3-2t^2-3t,
    u'(t)=(t^2-1)(4t+3).

At `t_0=-3/4` the curve is smooth, and

    u''(t_0)=-7/4 != 0,       v'(t_0)=21/16 != 0.

Thus the local projection is an ordinary smooth vertical tangency. Two
nearby `v`-punctures exchange once, and its actual braid monodromy is
a conjugate of a positive half twist. The ramification values of the
degree-4 normalization map `u(t)` are

    u(1)=-3,       u(-1)=1,       u(-3/4)=261/256,

which are distinct. Its covering is connected, and the three simple
ramifications give transpositions; their connected edge graph therefore
generates `S_4`. The node has value `u=3` and contributes a pure braid,
so it does not change that permutation conclusion.

We have therefore exhibited an actual monic plane-curve braid image
which contains a half twist and has full permutation image, while its
van Kampen quotient is nonabelian `B_4`.

The missing implication in note 24 is not repaired by transitivity or
by full permutation image. A half twist supplies one identification of
transported fibre meridians. Proving all generators equal requires
additional common-path/normal-generation structure. This control does
not refute abelianity of the particular universal spaces `X_b`; it
refutes the stated general reason for deriving it from one half twist.

## 5. Nonlinear envelopes and the critical locus of b

The envelope heuristic in note 22 is also false literally. Given any
polynomials `p,b`, set

    q=integral b(t)p'(t) dt,       R=b p-q.

Then `R'=b'p`, and the line family `y=b(t)x-R(t)` has the polynomial
envelope `(p(t),q(t))` wherever `b'!=0`. There is no requirement that
`b` be linear. For example,

    p=t^3-3t, b=t^2, q=(3/5)t^5-t^3,
    R=(2/5)t^5-2t^3.

This does not automatically give a nonabelian complement: for a critical
point `t_0` of `b`, the two root equations of the line family have a
fixed extra discriminant line `y=b(t_0)x-R(t_0)`. A comparison with a
full discriminant complement must include what happens when those
extra lines are filled. The special linear case has no such finite
critical points of `b`.

For note 24, the local root-value difference can be checked without
any stratum scan. Put `p(x)=(x-t_0)^2-epsilon^2` and `Q_b'=p'b`.
Then

    Q_b(t_0+epsilon)-Q_b(t_0-epsilon)
      = integral_(-epsilon)^epsilon 2s b(t_0+s) ds
      = (4/3)b'(t_0) epsilon^3
        +(2/15)b'''(t_0) epsilon^5+... .              (2)

Thus the generic cubic coefficient depends on `b'`, not `b`. At
`b'(t_0)=0`, the local value collision changes type; this is a genuine
caustic/Maxwell interaction that the new `X_b` route can investigate.
For higher r, write locally
`p(x)=((x-t_0)^2-epsilon^2)h(x)`, with `h(t_0)!=0`. Integration by parts
gives `Q_b(t_+)-Q_b(t_-)=-integral_(t_-)^(t_+) p(x)b'(x)dx`, since
the endpoint p-values are zero. Its leading cubic coefficient is
`(4/3)h(t_0)b'(t_0)`. Thus factoring off the other roots only multiplies
that generic coefficient by a unit; it does not justify treating
`b'=0` as an ordinary generic collision.
Equation (2) and the half-twist control should be incorporated before
claiming a uniform abelianity consequence. The `X_b` route itself is
preserved as open; no attempt to duplicate its proof is made here.

## 6. A narrowly repaired conjecture and its limits

A statement not contradicted by these controls is the following **open
conjecture**, essentially the ordinary scope of the earlier note 07:

    Let D be an irreducible polynomial curve with primitive normalization
    (p,q), in a specified degree-reduced target frame, with coprime
    degrees 1<r<s and only ordinary affine nodes and cusps. If its marked
    complement is nonabelian and is outside the already treated complete
    link-group sector, then its affine tangent-direction map has degree 1.

For this exact ordinary class, C/28 proves

    deg(gamma)=s-r+(r-1-c),
    deg(gamma)=1 <=> s=r+1 and c=r-1,

where `c` is the cusp count and `gamma=[p':q']` after cancellation.
The last condition gives the actual affine graph-dual adapter. The
degree of `gamma` is invariant under affine target changes and affine
normalization reparametrizations, but not under polynomial target
automorphisms: section 2 changes it from 1 to `3(k-1)`.

This repaired conjecture is not established by the sampled cells. It
does not cover higher singularities, `m'>1` in a reduced `1<r<s` frame,
or reducible divisors. In particular, the complete-divisor link
exclusion cannot simply be applied separately to a link-type component
of a larger divisor. Note 23's universal product reduction therefore
does not follow from this repair.

MODE / RESULT: FALSIFY / exact failures of literal A', the unrestricted
`m'>1` claim, uniform braid groups for all graph-dual degenerations, and
the lone-half-twist abelianity shortcut; a fixed-frame ordinary conjecture
is retained explicitly as open.
FIRST GAP FOR THE SURVIVING CLASS: no theorem forces tangent-map degree 1
from nonabelianity in the repaired fixed-frame ordinary class.
NON-CLAIMS: no new Keller source, no fixed-RNS non-link counterexample to
that repaired conjecture, no classification of other nonabelian families.

Exact bounded validation: ran `python3 /tmp/astra-geometry-reduction-check.py`
with Python 3.14.7 / SymPy 1.14.0, exit status 0. It checks shear identities
and implicit equations for `k=2,...,6`, the monic projection and tangency
values, independence of the three linking vectors, and (2) through degree 7.
It performs no curve-group scan and does not replace the group proofs.
Checker SHA-256:
`b57cf2ccb26bac1bad261ac71e80bbdd2a199c8b4b6f279ba646d9c631520c07`.
