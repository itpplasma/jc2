# The first `I=2` equality slice reduces to a boundary polar tail

21 September 2026. Author discovery packet; independent review required.

## Contract and frozen base

This packet was written against `main@550ac6f129992f4705db18320180806a97db298e1`.
It is a new packet under `R1-TUBE`; it does not edit the authoritative plan,
proof graph or ledger. The prior `I2-embedding-control-75bb5782-astra` is not
used as a positive `I=2` example: its displayed curve has four smooth
order-three branches and hence `I=0`.

The exact input files rechecked at this base are:

| input | SHA-256 |
|---|---|
| `source-equality-04b870fa-astra/proof.md` | `14e7c4bd0d3a7f244e71eb03786586ff81fe31119c5c58e9ad540e8ca67eaa52` |
| `retained-embedding-41a2251a-astra/proof.md` | `19962f5e07ac849390aefac5c8e490cc25f8f4ebc130fc9108b4418e20f19fee` |
| `source-equality-04b870fa-astra/boundary-retained-f08caaf8/retained-cover.md` | `26b1530ee4702df36d6b5280886db41a1ff04e829d14018d556b22fab0a33011` |
| `source-equality-04b870fa-astra/local-normalizer.md` | `3e0c56e5fe563281174f782cae1d661588ec4e3d21b22236d8e35ecdf0ac2ced` |
| `source-equality-04b870fa-astra/global-control.md` | `d5e446916d148946b4ba63d59304f8b06c939623443e12210bc58c40bbac5acc` |

The source is an actual polynomial Keller pair

\[
 F=(P,Q):X=\mathbb A^2_{x,y}\longrightarrow T=\mathbb A^2_{U,V},
 \qquad dP\wedge dQ=\kappa\,dx\wedge dy,\quad \kappa\ne0,
\]

with its actual finite normalization `pi:Y -> T`, not a model cover. The
main reduction below is scoped to the first equality face

\[
 I=2,\qquad J=e-1,\qquad L=0,
\tag{0.1}
\]

of the reviewed source identity. In addition to the actual-source
hypotheses, the boundary calculation assumes that the relevant missing
prime `M` is smooth in the chosen local chart, has residue degree one and
normal index `e`, and that no other critical divisor occurs on `Y`. These
are explicit hypotheses of this packet, not consequences of the scalar
equality alone.

The new result is an exact local-to-global identity for the residual
equation after removing `M` from `h(P,Q)`, where `h(U,V)=0` defines the
complete irreducible target divisor `C`. It identifies the first datum not
controlled by the retained-cover census: a finite normal-jet, or
**polar-tail**, section and its order at the unique missing point at
infinity of `M^nu`. A true multiplicity-three finite local normalizer is
also given as a control. It is not a Keller source and is not claimed to
globalize.

## 1. The actual equality slice and its source counts

For one complete irreducible component, the reviewed source identity is

\[
 \mu-1=e+IJ-L,
 \qquad 0\le J\le e-1,
\tag{1.1}
\]

where `I` is the sum of analytic multiplicity excesses and `L>=0` is the
actual local cycle/contact slack. On (0.1),

\[
 \mu=3e-1,\qquad d=\mu-e=2e-1,
 \qquad c=e-J=1.
\tag{1.2}
\]

The equality `c=1` is source-native: the missing generic fibre has one
normalization point, of residue degree one, and normal index `e`. It is not
an assertion about an abstract permutation action.

Let `b_y` be the number of analytic branches of `C` at a finite value `y`
and put

\[
 I_y=\sum_{\beta\ni y}(m_\beta-1).
\]

The same source interface gives, on this equality face,

\[
 n_y=\#F^{-1}(y)=3e-1-b_y e-(e-1)I_y.
\tag{1.3}
\]

This is a useful correction to a tempting but false universal profile:

* an isolated unibranch multiplicity-three point has `I_y=2` and
  `n_y=1`;
* an isolated unibranch multiplicity-two point has `I_y=1` and `n_y=e`;
* a multiplicity-two branch sharing a point with one smooth branch has
  `b_y=2`, `I_y=1` and `n_y=0`, so this profile is not excluded by (1.3);
* two multiplicity-two branches at one point, or a multiplicity-three branch
  sharing a point with another branch, gives `n_y<0` and is excluded;
* a point with two smooth branches has `I_y=0` and `n_y=e-1`, regardless of
  its contact order.

Thus the first concrete subcase below is the isolated unibranch triple
profile. The two-cusp and cusp-plus-smooth profiles remain in the stated
source slice but need their own local normalizer calculation. No finite
Hurwitz census is substituted for (1.3).

In the isolated triple subcase the reviewed C/126 orbit-to-defect interface
adds a literal action statement. Since `c=1`, there is one missing local
normalization point over the unibranch value. The equality `L=0` forces its
actual missing orbit to have

\[
 |O_y|=3(e-1)+1=3e-2,
 \qquad \operatorname{ind}(\sigma_\beta|_{O_y})=e-1
\tag{1.4}
\]

for each of the three actual branch meridians `sigma_beta`, with zero cycle
surplus. Thus the local control in Section 4 matches not only the analytic
multiplicity and normal index, but also the source-required missing orbit
size. This is still only a local finite-normalizer comparison: it does not
identify the global source action or supply its infinity relation.

## 2. Boundary residual and the exact polar-tail identity

Assume the actual finite normalization is smooth at a point of `M`. Let
`u=0` be a local equation for `M`, let `t` be a parameter on `M^nu`, and
write the actual map in these coordinates as

\[
 \Phi(u,t)=(P(u,t),Q(u,t)),
 \qquad \nu(t)=\Phi(0,t)=(p(t),q(t)).
\]

The target normalization `nu` is the actual restriction `M^nu -> C^nu`,
not a relabelled branch. Let `h(U,V)` be a reduced equation of `C`. Since
the generic normal index of `M` is `e`, in the completed local ring

\[
 h(P(u,t),Q(u,t))=u^e G(u,t).
\tag{2.1}
\]

The restriction `G_0(t)=G(0,t)` is not zero identically because the reduced
residual divisor `E` has no `M` component. At a point `t=t_0` it records the
literal retained-boundary contact:

\[
 \operatorname{ord}_{t_0}G_0
 =\sum_{R\in E^nu,\,\nu(R)=t_0} I_R(E,M).
\tag{2.2}
\]

This is the quantity to which the source-coordinate theorem applies. If
`ell` is an original source coordinate, with boundary value `c_ell`, then

\[
 \operatorname{ord}_{R}(z_ell|_{E^nu})
 =d_ell I_R(E,M),
\tag{2.3}
\]

where `z_ell=ell-c_ell` or `1/ell` according as the common boundary value
is finite or infinite. Equation (2.3) is a condition on the actual
coordinate functions in `X subset Y`; it is not a condition on an abstract
cover.

Put

\[
 J_\Phi(u,t)=\det\frac{\partial(P,Q)}{\partial(u,t)}.
\]

The Keller equation and the fact that `X` has no critical point imply

\[
 J_\Phi=u^{e-1}j(u,t),\qquad j_0(t):=j(0,t)\in\mathcal O_{M,t}^{\times}.
\tag{2.4}
\]

The unit assertion includes special points of `M`: if `j_0` vanished at a
finite point without an additional factor of `u`, the zero set of
`dP wedge dQ` would leave `M` and meet `X`, contradicting the constant
Jacobian. A larger generic power of `u` would contradict the normal index.
The boundary coefficient `j_0` is the source-volume coefficient because

\[
 u^{1-e}\,dP\wedge dQ
 =\kappa u^{1-e}\,dx\wedge dy
\]

on the same actual carrier.

For each normalization branch define the polar coefficient `lambda(t)` by

\[
 h_U(p(t),q(t))=-\lambda(t)q'(t),
 \qquad
 h_V(p(t),q(t))= \lambda(t)p'(t).
\tag{2.5}
\]

The chain rule for `h(p(t),q(t))=0` gives the compatibility of the two
expressions. In a reduced plane branch, `ord(lambda)` is the polar/conductor
exponent on that normalization branch. This can be taken as the definition
of the exponent for the reduction; the usual conductor interpretation
follows by pulling back the dualizing generator `dU/h_V=dV/(-h_U)`.

There is one correction term which must not be silently dropped. It includes
both the change of the target gradient away from `M` and the change of the
tangential jet away from `nu'(t)`. Define the order-`e-1` polar-tail
coefficient

\[
 \Pi_{e-1}(t):=
 [u^{e-1}]\left(
   \nabla h(\Phi(u,t))\mathbin{\cdot}\partial_u\Phi(u,t)
   +\lambda(t)J_\Phi(u,t)
 \right).
\tag{2.6}
\]

The bracket means the coefficient in the completed local ring after the
actual map and the actual parameter `u` have been fixed. Expanding (2.6)
shows the two pieces explicitly:

\[
\begin{aligned}
 \nabla h(\Phi)\cdot\partial_u\Phi+\lambda J_\Phi
  ={}& (\nabla h(\Phi)-\nabla h(\nu))\cdot\partial_u\Phi\\
   &+\lambda\bigl[P_u(Q_t-q')-Q_u(P_t-p')\bigr].
\end{aligned}
\tag{2.6a}
\]

It is invariant as a section after the corresponding changes of
normal/tangential frames; its representative is allowed to change, but the
divisor/order problem is not.

**Boundary polar-tail identity.** In every such actual chart,

\[
 \boxed{\quad eG_0(t)=-\lambda(t)j_0(t)+\Pi_{e-1}(t).\quad}
\tag{2.7}
\]

**Proof.** Differentiate (2.1) in `u`. The coefficient of `u^(e-1)` on
the right is `eG_0`. Add and subtract `lambda(t)J_Phi` on the left. The
coefficient of the added term is `lambda j_0`, while (2.6) is exactly the
coefficient of the remainder. This gives (2.7). The displayed
decomposition (2.6a) follows from (2.5) and makes clear why replacing the
full tangential jet `Phi_t(u,t)` by `nu'(t)` would be an additional, invalid
normal-form assumption. No independent whiskering, model cover, or
replacement of the source occurs. QED.

At a smooth point of `C`, a target normal coordinate and a tangent-preserving
formal source coordinate can be chosen so the polar-tail representative
vanishes. At a singular value this is not automatic: lower normal jets of
`Phi` can be tangent to `C` on the smooth locus and still contribute at the
singular point. Therefore setting `Pi_(e-1)=0` for the whole boundary is an
additional theorem, not a notation change.

If that extra theorem did hold, (2.7) would identify the finite residual
contact divisor (2.2) with the conductor/polar divisor of `C`. In the
actual higher-multiplicity problem the correct missing object is the pair

\[
 (\Pi_{e-1},\;\operatorname{ord}_{t=\infty_M}\Pi_{e-1}),
\tag{2.8}
\]

in the line-bundle frame supplied by the source volume and the compactified
boundary. The finite retained-cover census controls neither component.

## 3. What `I=2` forces on the finite polar divisor

The reduction is already source-geometric before any infinity argument.
For an isolated unibranch triple with parametrization `(p,q)`,
`ord(lambda)` is its full polar/conductor exponent. For the monomial control

\[
 (p(t),q(t))=(t^3,t^n),\qquad n\ge4,\quad\gcd(3,n)=1,
\]

one obtains

\[
 \lambda(t)=\text{unit}\cdot t^{2n-2}.
\tag{3.1}
\]

In particular the first possible plane triple branch has polar order six.
For a two-branch smooth contact of order `r`, the polar coefficient on each
branch has order `r`; for an ordinary node it has order one. For a
multiplicity-two branch `(t^2,t^{2a+1})`, it has order `2a`.

Consequently, on the isolated-triple equality face, the finite divisor of
`G_0` must satisfy the exact equation (2.7), with the triple polar order at
least the value in (3.1) and with every smooth-contact contribution retained.
For the two-cusp face there are two separate multiplicity-two polar orders;
for the cusp-plus-smooth face the shared point has the full reducible polar
module, not the unibranch exponent. This is why a contact-only model cannot
be promoted to an `I=2` source theorem.

The remaining global invariant can be stated without a choice of affine
coordinate. Let `L_G` be the line bundle on `M^nu` in which the residual
section `G_0` in (2.1) lives after the normal equation `u^e` is removed.
After compactifying `M^nu` to `P1`, the source/infinity calculation must
determine the order of `G_0` at its added point `infty_M`; equivalently it
must determine the degree of `L_G` in the frame induced by
`u^(1-e)dx wedge dy`. The exact target is:

\[
 \operatorname{div}_{M^nu}(G_0)_{\mathrm{finite}}
 =D_{\mathrm{contact}},
 \qquad
 eG_0=-\lambda j_0+\Pi_{e-1},
\tag{3.2}
\]

with the order at `infty_M` included. A contradiction would follow from a
source-faithful bound on the infinity order of the right-hand side which is
smaller than the finite polar/contact mass forced by the `I=2` profile.
Conversely, an actual source realization must supply precisely this missing
boundary polar-tail section. This is a sharply scoped source/infinity
invariant, not another abstract monodromy problem.

## 4. A genuine multiplicity-three finite local normalizer control

The isolated triple profile is not locally impossible. For `e>=2`, set

\[
 c_{3,e}=\int_0^1(s^3-1)^{e-1}\,ds\ne0,
\qquad
 H_{3,e}(X,Z)=\frac1{c_{3,e}}
 \int_0^Z(\zeta^3-X)^{e-1}\,d\zeta.
\tag{4.1}
\]

The finite analytic map

\[
 \Psi_{3,e}:(X,Z)\longmapsto (U,V)=(X,H_{3,e}(X,Z))
\tag{4.2}
\]

has degree `3e-2` in the second coordinate and

\[
 \det D\Psi_{3,e}=\frac{(Z^3-X)^{e-1}}{c_{3,e}}.
\tag{4.3}
\]

Its critical prime is the smooth curve `X=Z^3`, with normal index `e`.
Putting `X=t^3,Z=t` gives

\[
 H_{3,e}(t^3,t)=t^{3e-2},
\]

so the critical prime maps to the plane branch

\[
 C_{3,e}: V^3=U^{3e-2}.
\tag{4.4}
\]

The local degree `3e-2` is exactly the missing orbit size in the isolated
triple equality count: the full source fibre has `3e-1` points after adding
the one retained identity germ at the target singular value. This is an
actual finite local normalizer with the correct multiplicity-three profile,
not the previous four-smooth-branch control.

For the residual equation, exact division gives

\[
 H_{3,e}(X,Z)^3-X^{3e-2}
 =(Z^3-X)^e R_{3,e}(X,Z),
\]

where

\[
 R_{3,e}(t^3,t)=\text{nonzero constant}\cdot t^{6e-6}.
\tag{4.5}
\]

For the all-e divisibility, set D=Z^3-X. On each root of D one
has H_(3,e)=Z^(3e-2), hence H_(3,e)^3-X^(3e-2)=0. Its Z-derivative
is 3H_(3,e)^2 D^(e-1)/c_(3,e), whose coefficient along D=0 is
nonzero away from the origin. Thus the vanishing order along the smooth
prime D=0 is exactly e, so the polynomial division is valid and the
quotient does not vanish identically on that prime. Weighted homogeneity
then gives the exponent in (4.5): the numerator has weight 9e-6, D^e
has weight 3e, and the restriction X=t^3,Z=t has weight one.

The exponent `6e-6` is the polar/conductor order of (4.4). If
`n=3e-2`, then

\[
 h_U(t^3,t)=-n\,t^{3n-3},\qquad
 h_V(t^3,t)=3t^{2n},\qquad p'(t)=3t^2,
\]

so directly `lambda=h_V/p'` gives
`lambda=unit*t^(2n-2)=unit*t^(6e-6)`.

This control deliberately fails the global Keller premise: its Jacobian
vanishes on the critical prime, as any finite normalizer model must. It has
no original `X=A2`, no global `dP wedge dQ=kappa dx wedge dy`, no complete
target divisor or infinity plumbing, and no claim of a JC2 counterexample.
It only shows that the isolated triple local profile and its polar mass can
be realized locally. Any global exclusion must therefore use the actual
source-volume coefficient and the polar-tail/infinity invariant in (2.7).

## 5. First gap, consumer, controls, and review request

The first invalid bridge is now explicit:

> replace the actual pair `(P,Q)` by a normal-form finite map, or set the
> order-`e-1` polar-tail `Pi_(e-1)` to zero, and infer a contradiction from
> the retained contact census.

Neither replacement is justified. The old carrier control also does not
test this bridge: it has `I=0` and its natural finite map has an affine
critical divisor and the wrong normal index.

The named consumer is H_A's same-retained-geometry producer. A successful
follow-up must do one of the following on the SAME finite normalization:

1. compute the normal-jet section `Pi_(e-1)` from the actual Keller pair and
   prove that its finite zeros/pole at `infty_M` cannot satisfy (2.7); or
2. compute the source-induced degree of `L_G` and the infinity order of
   `G_0`, proving that the finite polar/contact mass in the `I=2` equality
   slice is too large; or
3. construct the full marked source/infinity packet realizing (2.7), which
   would identify the exact data that any later same-frame group consumer
   must use.

No abstract Hurwitz count, independent rewhiskering, or model surface meets
this consumer. Reducible support, singular `Y`, multiple missing primes,
`L>0`, `J<e-1`, special infinity, and universal R1 coverage remain outside
this packet.

Fresh review should reconstruct: the equality profile (1.2)--(1.3); the
divisor factorization (2.1); the unit statement (2.4) from the actual
constant Jacobian; the polar coefficient/conductor interpretation; the
coefficient extraction proving (2.7); and the finite local control (4.1)--
(4.5). It should specifically test whether the stated smooth-boundary
normal chart is available at every singular value, and if not, retain the
polar-tail term rather than deleting it. All results here are
AUTHOR-PROOF pending that review.
