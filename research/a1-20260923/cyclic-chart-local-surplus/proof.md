# Local surplus at cyclic quotient points of the actual normalizer

23 September 2026. **AUTHOR-PROOF; independent review required.**
Owner: `big_picture_a1_f`. Frozen source base:
`7e9f1db64f242a8872d14a2663e8136d46a5027a`.

This packet extends the reviewed smooth-source inverse-line Milnor formula
through the reviewed A1 cyclic chart. It does not change covering authority,
prove literal chart integrality, or exclude positive-loss singular sources.

## Exact claim and carrier

Let `(P,Q):X=A2_C -> T=A2_C` be an actual polynomial Keller map. Put
`R=C[P,Q]`, `S=C[x,y]`, and let `Y` be the normalization of `T` in
`Frac(S)`, with its finite map `pi:Y -> T` and original open `X subset Y`.
All missing primes and local sheet orbits below belong to this same map.

Use the quoted characteristic-zero BGV normalizer structure and the reviewed
actual-source cyclic-chart adapter listed below. Thus the reduced missing
primes `M_j` are disjoint affine lines. At any missing point `z`, the analytic
pair `(Y,M_j,z)` has a finite local presentation

```text
rho:(C2_(u,c), {u=0}, 0) -> (Y,M_j,z)
```

by a cyclic quotient of order `g=g_z`; set `g=1` at a smooth point. At a
singular point `g>=2`, the action is `(u,c) -> (eps*u,eps^(-e)*c)`,
`gcd(g,e)=1`, where `e` is the normal ramification index of `pi` along
`M_j`. This quotient is free away from the origin. Its restriction to
`u=0` has degree `g` and local form `c -> c^g` after choosing parameters.

Let `beta` be the distinguished target branch under `z`, let `m` be its
multiplicity, and let `f_z` be the local degree of
`M_j -> beta^nu`. Write `ell_z` for the local degree of the finite map
`pi:(Y,z)->(T,pi(z))`. The reviewed same-source orbit adapter identifies
`ell_z=|O_z|` and the meridian index `j_z=(e-1)f_z`. Define its existing
cycle surplus, without changing its meaning, by

```text
b_z = m(e-1)f_z - ell_z + 1.
```

**Theorem.** For a generic target line through `pi(z)`, let `H` be its
pullback to the smooth cover germ `(C2,0)`. Then `H` is reduced with
an isolated singularity (or is smooth), and

```text
mu_0(H) = g*b_z-g+1,
b_z     = (mu_0(H)+g-1)/g.                              (1)
```

Consequently every singular point of the actual normalizer contributes
`b_z>=1`. If `B=sum_z b_z` is the complete source cycle-surplus sum, then

```text
B >= #Sing(Y); in particular B=0 implies Y is smooth.   (2)
```

The theorem allows arbitrary target Puiseux depth, every cyclic quotient
index supplied by the adapter, any number of missing primes, and local
residue degree `f_z>=1`. It does not require coprime infinity or a global
residue-one theorem. Formula (1) uses the Milnor number on the smooth cover,
not a Milnor number of the singular surface or the target branch.

## Source inputs and the hypothesis removed

All repository references here are pinned to the source base above.

* `research/autonomous-20260922/singular-chart/01-singular-source-retained-chart.md`
  and `review-luna/review.md`, especially the review's sections on external
  applicability, generic etaleness and the stabilizer, give the actual
  cyclic chart. The pulled-back target functions are polynomial on that
  entire chart and their Jacobian is `-q*kappa*u^(e-1)`.
* `research/unblock-round-20260920/torsion/workers-20260921/ADM-singular-residue/02-result.md`
  sections 0, B0--B5 and C2, with `review-luna-20260922/review.md`, give the
  same local quotient, local degree/orbit convention, and complete surplus
  ledger. They are admission results, not the present positive-surplus
  conclusion.
* The reviewed predecessor is section 3 of
  `research/unblock-round-20260920/torsion/workers-20260921/SI-stein-trace/bridge-b-astra/b-nonzero-continuation/nori-source-continuation/proof.md`,
  with section 2 of its `review-luna-20260922/review.md`. It proves
  `b_z=mu_0(H)` for a smooth sole-critical-axis residue-one source germ.
  Its plane polar identity is reused unchanged. The new step is its
  application on the actual finite cyclic cover with both degree factors
  retained. Ambient smoothness and local residue one are removed from
  this local identity; no filling is transferred through a resolution.

The external premise is Borisov--Gabber--Vasiu,
[arXiv:2609.05746v1](https://arxiv.org/pdf/2609.05746v1), Theorem 11.2 and
Corollary 11.4, printed pp. 52--55. The primary statement and the
characteristic-zero quotient argument on p. 54 were reread for this packet.
Corollary 11.4(1) assumes a connected affine normal surface containing
`A2` openly and makes its missing components themselves affine lines;
it is stronger than the normalization-only conclusion of G0. These
hypotheses apply to the actual finite normalizer `Y`. This quoted premise
and the existing chart review are explicit dependencies, not a new
literature-registry promotion. Neither proves that `Y` is smooth.

## Proof of the local identity

Translate the target point to the origin, and complete a generic linear
target function to linear coordinates `(L,K)`. Let

```text
Phi=pi o rho, H=L o Phi, G=K o Phi.
```

The map `Phi` is a finite germ. Genericity makes `L=0` transverse to the
distinguished branch `beta`, with intersection multiplicity `m`, and
meeting that branch only at the origin in the chosen germ. The actual
chart or, equivalently, the codimension-one different and the local
quotient cover gives

```text
J(H,G) = u^(e-1) times an analytic unit.               (3)
```

There is no further critical divisor: off `u=0`, the quotient is etale
and its image is in the original Keller source. At a smooth missing
point the same conclusion follows from the different. An additional
zero of the quotient coefficient in (3) would have a divisorial zero
leaving `u=0`; an additional factor of `u` would change the generic
ramification index. The exact global chart Jacobian supplies (3)
directly at a quotient point.

Every point of `H=0` other than the origin in this germ lies off `u=0`;
there `Phi` is etale. Thus `H=0` is smooth and reduced away from the
origin. A repeated component would be nonreduced generically, so `H`
is reduced. Its Milnor number `mu_0(H)=dim_C C{u,c}/(H_u,H_c)` is finite.

There are two different degree factors to check.

1. On the boundary, `c -> c^g` is followed by the residue map of local
   degree `f_z` and the parametrized target branch. Since `L` is
   transverse to that branch,
   `I_0(H,u)=ord_c H(0,c)=g*f_z*m`.
2. The local quotient germ has degree `g`, not the global Kummer degree
   `q`. Local degrees of finite germs multiply, so `Phi` has local
   degree `g*ell_z`. Because its source is the smooth plane germ,
   `I_0(H,G)=dim_C C{u,c}/(H,G)=g*ell_z`. Equivalently this follows
   from finite-map intersection multiplicity. No length of an invariant
   Artin quotient is divided by `g` in this argument.

Using (3), these give

```text
I_0(H,J(H,G)) = (e-1)*g*f_z*m,
I_0(H,G)      = g*ell_z.                              (4)
```

The reviewed plane polar identity, applicable to this reduced plane
curve and finite pair, is

```text
I_0(H,J(H,G)) = mu_0(H)+I_0(H,G)-1.                   (5)
```

Substituting (4) into (5) gives
`mu_0(H)=g*m*(e-1)*f_z-g*ell_z+1=g*b_z-g+1`, proving (1).
All intersections are local on the same cover germ; none concerns an
unrelated polynomial map or a different normalization.

For `g>1`, neither character of the action on `(u,c)` is trivial.
The invariant function `H`, vanishing at the origin, has no linear term.
Hence `mu_0(H)>=1` and (1) gives `b_z>=1`. At smooth points `g=1`,
(1) gives `b_z=mu_0(H)>=0`, including arbitrary `f_z`. All singular
points of `Y` lie in its missing locus, since `X=A2` is smooth; the
BGV decomposition includes every such point. Summing over the complete
source ledger proves (2). In particular `mu_0(H) == 1 (mod g)` is a
necessary numerical calibration, not an additional premise. QED.

## Exact hostile calibrations and the cheapest falsifier

The reviewed ADM index-three germ is

```text
P=c^4+u*c,
Q=c^6+(3/2)*u*c^3+(3/8)*u^2,
J_(u,c)(P,Q)=-(3/4)*u^2.
```

It is invariant under `(u,c)->(-u,-c)`. On the quotient, `g=2`, `e=3`,
the boundary parameter is `s=c^2`, and the image is `(s^2,s^3)`:
`m=2`, `f_z=1`. A lexicographic Groebner basis, with variable order
`u,c`, is

```text
u^2-(4/3)c^6, u*c+c^4, c^7.
```

Its standard monomials are `1,c,...,c^6,u`, so the cover degree is eight
and the quotient local degree is four. The gradient ideal of `P` is
`(u,c)`, so its generic transverse inverse-line Milnor number is one.
Thus `b_z=2*(3-1)-4+1=1=(1+2-1)/2`. This is a sharp positive-loss
singular control, not an original plane Keller source. Using eight for
the quotient degree while retaining `f_z=1` would give the impossible
value `-3`; it is the cheapest test for a lost degree factor.

For comparison the reviewed smooth germ

```text
P=c^2+2u,
Q=c^5+5u*c^3+(15/2)u^2*c,
J_(u,c)(P,Q)=15u^2
```

has local degree five, `g=f_z=1`, `e=3`, `m=2`, and `mu_0(P)=b_z=0`.
Therefore the argument does not exclude smooth zero-loss germs. Both
displayed Jacobians, ideals and involution invariance were replayed
with exact rational arithmetic using SymPy on 23 September 2026; these
finite checks calibrate the proof and do not establish its quantifiers.

A decisive falsifier must preserve the actual local quotient, sole
critical divisor and distinguished-branch degree, while violating one
of (4). An invariant arbitrary germ without these source properties is
not such a falsifier. The independent review should first check the
identification of `ell_z` with the original orbit size and the use of
local quotient degree `g` rather than Kummer degree `q`.

## Consumer and remaining frontier

The complete ledger in ADM C2 has `B=sum b_z`. Its formulation as
`L=sum[(c_i-t_beta)+sum_z b_z]` also shows that zero total loss forces
`B=0`, since every summand is nonnegative. Thus every actual zero-loss
source admitted by these interfaces has smooth normalizer. This applies
in particular to the first `I=2`, `J=e-1`, `L=0` equality face
`mu=3e-1`, `d=2e-1`; it is not limited to the example `g=2,e=3`.

For complete coprime irreducible `C`, the reviewed connector Theorem R
supplies residue one and the reviewed CAP_hM/Stein composition excludes
the smooth-normalizer sector. Conditional on fresh acceptance of the
present adapter, those consumers therefore exclude its zero-loss
singular entrance as well. The external BGV result also removes the
putative cuspidal-missing-curve alternative; it does not remove cuspidal
target branches. Covering-authority integration belongs to its owner.

The remaining singular-normalizer sector must have positive loss.
No Stein or rational-blowdown structure at quotient points, no positive-
loss contradiction, no special-infinity entrance, no reducible-curve
exclusion, and no universal A1 integrality theorem is proved here.
