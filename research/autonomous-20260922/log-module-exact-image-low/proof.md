# Exact-image avoidance and a nonsingular plane countercontrol

22 September 2026. Author: `log_module_exact_image_low`, Astra Low.
Status: AUTHOR-PROOF; independent review required.
Writing base: c7307765403ec04acf50539f8a392af6524b4509.

## Scope and checkpoint

Original carrier: S=C[x,y], B=C[u], K=C(u), with the actual logarithmic
module of `../unrestricted-producer-next/proof.md`, Sections 1–3, at its
`review-astra/review.md` scope. The added implication is that this module
avoids the image of D=Jac(u,-), even after passing to the generic rational
function field. The checkpoint asks whether adding that condition to
finite freeness, saturation, fibre injection, source-unit-ideal generation,
and base-function avoidance forces a contradiction. It does not. An
explicit nonsingular noncoordinate u below has a rank-two module with all
these properties. This is not a Keller pair or a geometric realization of
the actual logarithmic module. No universal producer is claimed.

## 1. The actual generic assertion

Let L=C(x,y). For the actual reviewed module M, one has

    M_K intersect D(L) = 0 inside L,       M_K=K tensor_B M.       (1)

Here D extends uniquely to L and kills K. Indeed, a coefficient a=D(h)
corresponds under du wedge eta=a dx wedge dy to eta=d_(L/K)h.
On the smooth geometrically integral complete generic curve, eta has at
most simple poles at the marked points and no other poles. A pole of h
of order m>0 produces a pole of dh of order m+1 in characteristic zero.
Thus h has no pole anywhere on that complete curve. After algebraic
closure it is constant, so dh=0 and a=0. This proof also handles arbitrary
K-linear combinations of sections. In particular M intersect D(S)=0.

Reducible special fibres do not enter this argument: it takes place on
the smooth complete generic fibre, and M embeds in its generic fibre.
One must not replace it without proof by avoidance of exact forms on
every singular special fibre. A dualizing differential can acquire poles
of order greater than one on the normalization at singular points.
For example, on a rational cuspidal cubic with normalization coordinate t
and cusp t=0, dt/t^2 is a global dualizing differential, regular at infinity,
and equals d(-1/t) on the smooth locus. Thus the naive statement that every
exact dualizing differential on a complete singular curve is zero fails
when the primitive is only regular on a retained smooth open.

For every smooth complete special fibre the same pole argument works.
More generally it works if pullbacks of the relevant dualizing sections
to every normalization component have at most simple poles everywhere:
then the primitive is constant on each component, its differential is
zero on the retained dense opens, and torsion-freeness finishes. This
includes the usual nodal simple-pole situation, but no such singularity
hypothesis is imported into the reviewed actual theorem.

## 2. Coordinate calibration

For u=x, D=partial_y and D(S)=S by termwise polynomial integration.
Thus no nonzero M can satisfy the added condition. Applying this fact to
an arbitrary submersion would already assume a missing coordinate or
surjectivity theorem. The preceding M_r controls are defeated, but this
does not prove the desired universal assertion.

## 3. Exact noncoordinate countercontrol

Set

    u=x+x^2 y^2,    t=xy,    B=C[u],    K=C(u),
    M=B t + B(t^2-1) subset S=C[x,y].                         (2)

The partial derivatives are 1+2xy^2 and 2x^2y. Vanishing of the latter
forces x=0 or y=0; either makes the former equal to 1. Hence u is a
submersion. Its zero fibre x(1+xy^2)=0 is reducible, so u is not a
polynomial coordinate.

The identities

    x=u-t^2,       y=t/(u-t^2)

show that u,t are algebraically independent and L=K(t). Furthermore

    S_K=K[t,1/(u-t^2)],

since 1/x=(1+xy^2)/u lies in S_K. Direct differentiation gives

    D(t)=x=u-t^2,       D=(u-t^2) partial_t on K(t).           (3)

The two displayed generators are B-independent. Their source ideal is
the unit ideal, by t*t-(t^2-1)=1. A combination
A(u)t+B(u)(t^2-1) belongs to K only if its t^2 and t coefficients vanish;
therefore M intersect K=0, also after localization.

For every c in C, the substitution

    S/(u-c) -> C(t),      x |-> c-t^2, y |-> t/(c-t^2)

is well-defined. The images t and t^2-1 are C-linearly independent.
Consequently M/(u-c)M -> S/(u-c)S is injective for every c, including
c=0 where the source fibre is reducible. The familiar cancellation
argument then proves B-saturation: if (u-c)s is in M, reduction gives
(u-c)s in (u-c)M and cancellation gives s in M. Factor a general
nonzero polynomial of B to obtain full saturation.

Finally, suppose a t+b(t^2-1)=D(h), with a,b in K and h in L=K(t).
Then the rational differential

    [a t+b(t^2-1)] dt/(u-t^2)                               (4)

is dh. Extend constants to K(s), s^2=u. The residues at t=s and t=-s
must both vanish. Since these are distinct simple roots, this gives

    a s+b(u-1)=0,      -a s+b(u-1)=0.

Both s and u-1 are nonzero in K(s). Therefore a=b=0. This proves

    M_K intersect D(L)=0,                                  (5)

strictly stronger than the requested global polynomial-image avoidance.
The argument is exact, with no degree bound or numerical calculation.
It uses residues as an independent obstruction to rational primitives,
not a finite ansatz for a primitive.

## 4. What the control does not preserve; next checkpoint

At u=1, t^2-1=-D(t) on the fibre, so the specialized module meets the
exact-image space nontrivially. The residue matrix for the two generators
at the finite punctures t=+s,-s has determinant proportional to
(u-1)/s. The generator remains a nonzero function on that fibre; fibre
injection and saturation do not protect cohomological injection.

The stronger possible producer is therefore precise: prove that the
actual M_c injects into the relative de Rham quotient on every retained
fibre, with a justified treatment of singular points of its complete
model. For smooth complete fibres this follows from Section 1; for
singular ones the cusp warning prevents the bare dualizing argument.
Then seek a theorem excluding a finite B-module that generates the
source unit ideal and has this uniform cohomological injection. Neither
part is established here in the full reviewed singular-fibre scope.

The cheapest modification of this control is already obstructed. Replace
t^2-1 by t^2-f(u). A root f(c)=0 gives a common zero with t at (x,y)=(c,0);
conversely a common zero forces f(u)=0. Thus unit-ideal generation
requires f to be a nonzero
constant. But its residue determinant then vanishes at u=f, a nonzero
value whose fibre is smooth and irreducible. Extra components of the
special fibre u=0 cannot absorb that failure. This proves only failure
of this displayed family of modules, not all possible modules for u.
A useful next exact test is a different basis/module whose residue
matrix degenerates only at u=0, coupled to a full calculation of the
special-fibre cohomology including its extra component. A geometric
application must separately prove the actual complete-polar module has
the required fibrewise injection; generic avoidance alone cannot supply it.

## 5. Dimensional and evidence boundary

The actual proof in Section 1 uses poles on complete curves, a genuinely
two-dimensional source step; no surface-fibre analogue is asserted for
`docs/control-normalization.md`. The countercontrol uses no mate and
therefore does not refute any actual-source geometry beyond the listed
abstract algebraic properties. It retires only the upgrade from those
properties plus generic/global exact-image avoidance to impossibility.
No new genus exclusion, unrestricted inverse identity, or characteristic-
zero Keller counterexample is obtained. The actual unit-section consumer
from the reviewed source remains valid and its producer remains open.

Read source proof and scoped review, PLAN/frontier, the carrier contract,
and the relevant dimensional control. No literature theorem or CAS result
is required for the decisive calculation; all identities and residue
obstructions are displayed above. Only the assigned directory was written.
