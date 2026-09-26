# Source-center invariant through boundary contractions

24 September 2026. **AUTHOR-PROOF; independent review pending.** This is a
scoped source-classification result for actual divisors over the m=9 target
component `Gamma_3`. It does not admit an equation-level curve slot as an
actual prime, bound the residual contact budget, exclude m=9, or promote a
parent claim.

## Claim and exact carrier

Use the repository convention
\[
R=\mathbb C[P,Q]\subset S=\mathbb C[x,y],\quad
K=\operatorname{Frac}R,\quad L=\operatorname{Frac}S,
\]
with `X=Spec(S)` the original plane in the actual finite normalizer
`Y=Spec(A)`, where `A` is the integral closure of `R` in `L`. Let
`f_3\in R` be a reduced equation of `Gamma_3`. For each actual height-one
prime `B` of `Y` above the generic point of `Gamma_3`, let
\[
v_B=\operatorname{ord}_B,\qquad
v_B|_K=\epsilon_B v_{\Gamma_3},\qquad
\delta_B=[\kappa(B):\kappa(\Gamma_3)].
\]
The generic index `epsilon_B`, residue degree `delta_B`, and pointwise residue
ramification `e_b` remain distinct. The source/target setup and the reviewed
normalizer transfer are those of the m9 prime-admission proof; no new map or
carrier is introduced here.

### Theorem: two-coordinate center signature

For every such **actual** prime `B`,
\[
\boxed{B\text{ is retained in }X\iff v_B(x)\ge0\text{ and }v_B(y)\ge0.}
\]
Consequently, `B` is missing from `X` exactly when at least one original
source coordinate has a pole along its valuation:
\[
\boxed{B\text{ is missing}\iff v_B(x)<0\text{ or }v_B(y)<0.}
\]
These values are attached to the valuation of the unchanged field `L`; they
are unchanged by any point blowup or boundary contraction of a model of the
same source.

**Proof.** If `B` is retained, its generic point lies in the original affine
plane, where `x` and `y` are regular, so both valuations are nonnegative.
Conversely suppose both are nonnegative. Since `S=\mathbb C[x,y]`, every
polynomial in `S` is then nonnegative under `v_B`. Its center on `X` is the
prime
\[
\mathfrak p_B=\{g\in S:v_B(g)>0\}.
\]
This center is nonzero because `v_B(f_3(P,Q))=\epsilon_B>0`, and its
contraction to `R` is exactly `(f_3)`, the generic point of `Gamma_3`.
It cannot be maximal: the image under the polynomial map
`F=(P,Q):X\to\mathbb A^2` of a closed point is closed, whereas `(f_3)` is
not maximal. Thus `mathfrak p_B` has height one. The valuation ring at this
source divisor and the normalized DVR of `v_B` are valuation rings of the
same field, one dominating the other, hence coincide. The generic point of
`B` therefore lies in `X`, so `B` is retained. Taking the contrapositive
proves the missing-prime criterion. \(\square\)

This uses the two **original** source coordinates, not a coordinate system
chosen after contraction. For the marked primes, the reviewed chart gives
\(x=d_r t^{-2},\ y=t^3d_r^{-1}\), with \(d_r|_{t=0}=1\), hence
\[
(v_{M_r}(x),v_{M_r}(y))=(-2,3),\qquad r=0,1.
\]
In particular both `M_i` are missing. The signed value
`a_B=v_B(xy)=v_B(x)+v_B(y)` is only the sum of the two coordinates: by itself
it cannot decide the center signature. A source certificate should retain
the pair, not replace it by `a_B`.

## What contractions preserve

Represent every divisor on every model by its valuation on the fixed field
`L`. Under a source point blowup, strict transforms of noncontracted curves
carry the same valuations. If a later model contracts a curve, its valuation
does not cease to exist: retain it in the divisorial valuation ledger and
record that its center on that model is a point. Thus the following labels
are model-independent:

* the target center of `v` (generic `Gamma_3` versus a closed target point);
* for generic primes, `(epsilon_B, delta_B)` and the two values
  `(v_B(x),v_B(y))`;
* the retained/missing classification given by the boxed criterion.

An exceptional curve contracted by the proper map to `Y` has image a point
`y\in Y`; since `Y\to\mathbb A^2_{P,Q}` is finite, its target center is a
closed point. Its valuation is therefore not an extension of the generic
valuation `v_{Gamma_3}` and it is **not** another summand in
\(\mu=\sum_{B\mid\Gamma_3}\epsilon_B\delta_B\). It can still contribute
with its full total-transform coefficient to a local finite-root contact.
If a boundary component maps dominantly to a target curve instead, it is not
an exceptional correction: its generic image is an actual prime, classified
as retained or missing by `(v(x),v(y))`.

Direct intersection edges do not enjoy this invariance. For a blowup
`sigma:W'->W` at `p`, if `C,D` have no common component, then
\[
C'\cdot D'=C\cdot D-\operatorname{mult}_p(C)\operatorname{mult}_p(D).
\]
The lost term is carried by the exceptional divisor in the **total** pullback.
For the complete local divisor of a finite target equation `g_i\circ F`,
write \(D_i=\operatorname{div}(g_i\circ F)\) on the finite-target
neighborhood. Its total transform is
\[
\sigma^*D_i=D_i^{\rm strict}
 +\Big(\sum_D c_{i,D}\operatorname{mult}_p(D)\Big)E_p.
\]
For a strict transform `C'` not contained in this divisor, the projection
formula gives
\[
C'\cdot\sigma^*D_i=C\cdot D_i.
\]
Locally, the exceptional contribution restores exactly the intersection
removed from the strict components. Under a blowdown the same equality runs
in reverse. Therefore individual terms labelled retained, missing, or
exceptional can move between local rows as the model changes; their complete
Cartier contact cannot be recomputed by dropping the contracted terms.

For actual distinct missing primes, the reviewed separation theorem gives
the stronger invariant conclusion `B cap M_i = empty` on the same normalizer
`Y`; any common source resolution mapping to `Y` therefore has no point over
the affine target on both strict transforms. A tree edge or crossing on an
intermediate model that does not itself map to `Y` is not such an incidence.
The theorem gives no corresponding disjointness for a retained prime, so
`I_{i,B}` and every retained contribution must remain for retained `B`.

## Consequence for the surviving m=9 ledger

The reviewed complete finite-sheet identity, for each actual `B`, is
\[
4\delta_B=3I_{i,B}+T^{\rm ret}_{i,B}
 +T^{\rm miss}_{i,B}+T^{\rm exc}_{i,B}.
\]
All terms include their actual coefficients and local intersection
multiplicities. If `B` is missing, separation of distinct missing primes
removes `I_{i,B}` and `T^{miss}_{i,B}` over finite target points, leaving
\[
\boxed{4\delta_B=T^{\rm ret}_{i,B}+T^{\rm exc}_{i,B}.}
\]
If `B` is retained, no such deletion is justified: the `M_i` incidence and
the other missing, retained, and exceptional terms remain. The two-coordinate
center signature makes this partition invariant under source blowdowns, but
it supplies no upper bound on either retained or exceptional contact.

The equation-level maps \(q_0(u)=a+u^3\) and \(q_1(v)=b+v^3\) specify
residue extensions and their root/Riemann--Hurwitz rows. They do **not** give
`v_B(x)` or `v_B(y)` in one common actual field `L`. Consequently they do not
say whether a hypothetical corresponding prime is retained or missing.
For the exact marked rows, actual missing-prime admission is impossible by
the reviewed separation result. A retained-prime realization is outside
that theorem's scope and must keep its full contact terms. Neither case is
settled by assigning a label to an abstract slot.

## Exact no-go, first gap, and next test

**Result.** The source-center signature is a genuine contraction-invariant
condition from the original plane. Together with the reviewed no-crossing
theorem it classifies which generic m=9 prime contacts can be deleted from a
root ledger. It does not distinguish the remaining equation-level
no-crossing profile because that profile contains no values of
`v_B(x),v_B(y)` and no actual retained/exceptional placement. This is a
no-go for extracting a new exclusion from tree, intersection, and generic
DVR data alone, not a realization of a residual profile.

**Nearest hostile controls.** The reviewed source-tree result permits
separate private branches; the intersection-form result needs actual
adjacency/proximity; the same-field DVR certificate provides
\(\mu=\sum\epsilon_B\delta_B\) but no ceiling; and the complete finite-sheet
review leaves `4 delta_B = T^ret + T^exc` for a missing prime. These controls
are all preserved here; the new invariant adds the source-coordinate center
test but no missing contact bound.

**First missing input.** For every actual prime over `Gamma_3`, supply the
common-source values `(v_B(x),v_B(y))`, its actual center, and the complete
root-by-root contacts on one model. For every exceptional divisor retain its
target-point center and coefficient even when it is contracted. Then prove
an independent uniform bound on the weighted retained-plus-exceptional
capacity (and include retained `B` terms), or derive a direct contradiction
from the resulting source-coordinate valuations and the full Jacobian
identity.

**Decisive next test.** Audit the source-boundary formulas for whether they
determine the pair `(v_B(x),v_B(y))` rather than only their sum
`a_B=v_B(xy)`. A successful result must classify every actual `B` by the
boxed criterion and then bound or contradict the complete contact sum. A
finite root ledger or an abstract degree-three map is not such a certificate.

**Consumer:** `NORMALIZER_DIVISOR_BRIDGE` / `ROW8C_CONTACT`. The result is
scoped to the reviewed m=9 literal source carrier, is not an actual-prime
realization theorem, and makes no m=9 or JC2 exclusion.
