# R12-16 independent hostile review of the Fable terminal packet

Source pin: `itpplasma/jc2@4e547206fa4cb54efb3dbe521851959da1bd8575`.
Review branch: `worker/r12-16-review-fable-terminal-20260916`.
Reviewer: GPT-6 Astra Pro, independent of the Fable author.

This ledger records **paper-level review verdicts only**.  It does not promote
H9, H10, B16, unrestricted JC2, or the Lean theorem.  `review-ledger.yaml` is
the machine-readable dependency ledger; this file gives the proof capsules,
controls, repairs, and exact usable scopes.

## Verdict summary

| ID | Verdict | Reviewed statement | Exact usable scope |
|---|---|---|---|
| F01 | PASS | Keller frame; zero scheme; nondegenerate spectrum | Polynomial Keller pair, positive weights; no completeness conclusion. |
| F02 | PASS | Polynomial constant-cofactor Darboux rigidity | Fixed nonempty zero fibre; polynomial eigenfunctions only. |
| F03 | REPAIRED | local finiteness ⇔ specified algebraic C* action ⇔ `C[x,y]=C[P,Q]` ⇔ four inverse identities | Use finite character support of the coaction; not finite-dimensional arbitrary weight spaces. |
| F04 | FAIL | sign/translation overreach in the eigenfunction route | Correct sign is `V(f)=-c f` for `(V+c)f=0`; target translation changes `V` and needs literal-mark transport. |
| F05 | PASS | polynomial constant-Wronskian / Davenport–Zannier extremal identity and passport | Coprime `m,n>1`, `deg h=mE`, `deg k=nE`, nonzero source, literal polynomial angular data. |
| F06 | CONDITIONAL | H9/H10 angular sign identification | Does not transport the complete literal coefficient/source class, endpoints, rank-drop, or nilpotents. |
| F07 | PASS | exact complete source-row identity | Every Laurent row retained and source at the prescribed index. |
| F08 | REPAIRED | numerical positive-contact canonical order | Normalized divisor over the original infinity boundary; yields the order equality, not universal polynomial DZ data. |
| F09 | FAIL | numerical contact ⇒ universal polynomial DZ package | Refuted by an identity-map birational chart. |
| F10 | REPAIRED | cover/valuation bookkeeping | Ramification and residue degrees must be separated; raw chart orders are normalized before global budgets. |
| F11 | FAIL | automorphism ⇔ negative canonical order at every boundary divisor | Refuted by an identity-map chart with positive canonical order and no escape. |
| F12 | REPAIRED | purity / existence of a horizontal escape divisor | Reproved algebraically through normalization, Zariski main, codimension-one boundary, and surface resolution; no global-flow assumption. |
| F13 | REPAIRED | a generic affine sheet survives over each nonproperness component | Follows from quasi-finiteness and the nonconstant pullback of the component equation. |
| F14 | REPAIRED | sheet-loss formula and intrinsic depth | On normalized valuations: `lambda_Gamma=sum_E e_E f_E`, `1<=lambda_Gamma<=mu-1`, and `kappa_E=e_E-1`. |
| F15 | REPAIRED | generic fibre irreducibility for a polynomial submersion | Generic fibre only; proved via relative algebraic closure/geometric irreducibility. |
| F16 | REPAIRED | deep escape theorem | A Keller nonautomorphism has an intrinsically deep escape divisor; hence `mu>=3`.  Use the exact derivative identity on a generic `P`-fibre. |
| F17 | REPAIRED | place separation / finite generic-`P` different | Different is supported at ramified finite boundary places; shallow escapes contribute zero.  No literal H10 cokernel theorem follows. |
| F18 | FAIL | all-higher-coefficient formula in the deep-escape note | Explicit `J=u` fixture has a nonzero fourth coefficient although the claimed row formula predicts zero. |
| F19 | CONDITIONAL | one entire affine line avoiding `S_Phi` ⇒ degree one ⇒ four inverse identities | The implication is proved, using AMS; existence of the avoiding line remains open. |
| F20 | FAIL | one-place-at-infinity iff avoiding-line geometry | Hyperbola control has two places at infinity yet misses an affine line. |
| F21 | REPAIRED | generic Euler/orbit Euler characteristic | Correct after disjoint stratification; no favorable sign for atypical corrections is assumed. |
| F22 | FAIL | naive componentwise Euler sum at crossings | Must use inclusion–exclusion / constructible-function pushforward. |
| F23 | FAIL | distinguished `y`-free Newton coefficient formula without a max-weight hypothesis | Larger-weight rows can cancel its claimed leading coefficient. |
| F24 | REPAIRED | deep-escape jet straightening | Formal/generic-point normal form only; not a global polynomial coordinate change. |
| F25 | REPAIRED | monomial escape exclusion | Valid for a genuine monomial valuation using the minimum formula; it does not propagate through key-polynomial cancellation. |
| F26 | REPAIRED | coordinate-degree budgets and rectangle bound | Valid with normalization/genericity stated; does not imply `Delta_y=0` or `mu<=2`. |
| F27 | CONDITIONAL | B16 `m0=0` reductions | No uniform emptiness theorem; equation counts are not independence proofs. |
| F28 | CONDITIONAL | basin/global-flow package | Local Euler data does not establish global flow completeness or basin coverage. |
| L01 | PASS | degree-one Keller map has a polynomial inverse | Birational + étale + normality gives the open immersion and regular inverse; all four identities follow. |

## F01 — zeros of the Euler lift and their spectrum — PASS

Let

`partial_P=-J(Q,-)/kappa`, `partial_Q=J(P,-)/kappa`, and
`V=mP partial_P+nQ partial_Q`.

The Jacobian matrix of `(P,Q)` is invertible everywhere, hence
`partial_P,partial_Q` form a free dual frame and commute.  Since
`V(P)=mP`, `V(Q)=nQ`, a zero of `V` is equivalent to `P=Q=0`: in the dual
basis the coefficients are exactly `mP,nQ`.  At such a point `(P,Q)` are
analytic/formal parameters and

`V=mP d/dP+nQ d/dQ`

**exactly**, so the zero is nondegenerate with tangent eigenvalues `(m,n)` and
the completed local ring has monomial weights `im+jn`.

Hidden assumptions checked: only `kappa!=0` and positive weights are used.
Finiteness of the zero fibre follows from quasi-finiteness of the étale map.
This theorem says nothing about global completeness of the holomorphic flow.

## F02 — polynomial Darboux rigidity — PASS at restricted scope

Assume the fixed zero fibre is nonempty and `f in C[x,y]` satisfies
`V(f)=lambda f`.  Expand `f` in the local parameters `(P,Q)` at one zero.
Every nonzero coefficient has weight `im+jn=lambda`.  There are only finitely
many pairs `(i,j)` of nonnegative integers with that weight, hence locally

`f=sum_{im+jn=lambda} c_ij P^i Q^j`.

Both sides are polynomials, so local equality implies global equality.  Thus
`lambda` lies in the numerical semigroup generated by `m,n`, and `f` belongs to
`C[P,Q]`.  In particular no nonzero **polynomial** negative-weight eigenfunction
exists.

Scope warning: this is not a rational eigenfunction theorem.  Even for the
identity map with `V=2x d/dx+3y d/dy`, the rational function `1/x` has weight
`-2`.

The sign in the source packet must be read carefully: `(V+c)f=0` means
`V(f)=-c f`, not `+c f`.

## F03 — local finiteness, C* action, and inverse identities — REPAIRED

The locally finite subalgebra is exactly `C[P,Q]`: finite-dimensional
`V`-stable spaces decompose into generalized eigenspaces; the local diagonal
form kills nilpotent Jordan parts, and F02 puts every eigenvector in `C[P,Q]`.
Conversely `C[P,Q]` is spanned by weight vectors.

Hence `V` is locally finite on all of `C[x,y]` iff `C[x,y]=C[P,Q]`.  The
associated integer weight decomposition defines the algebraic C* coaction
because every **individual ring element** has finite character support.  The
source packet's blanket statement that arbitrary C* weight spaces are
finite-dimensional is false (e.g. the action `(x,y)->(tx,t^-1 y)` has infinite
weight-zero space `C[xy]`).  This does not affect the repaired implication.

`C[x,y]=C[P,Q]` makes the comorphism `C[r,s]->C[x,y]`, `r->P,s->Q`, an
isomorphism.  Its inverse gives `g1,g2` and all four identities separately.

## F05/F06 — extremal angular theorem and H9/H10 bridge — PASS / CONDITIONAL

For literal polynomials `h,k` of degrees `mE,nE`, set

`W=n h' k-m h k'`, `C=k^m-c h^n`,

where `c` matches the leading coefficients.  The exact identity

`-k^(m-1) W = C' h-n C h'`

is direct differentiation.  If `W` is a nonzero constant, coprimality forces
`h,k` squarefree, degree comparison gives
`deg C=E(mn-m-n)+1`, and the standard critical-point count gives the stated
Belyi/DZ passport.  Conversely, if `C!=0` and its degree is at most that bound,
the same identity forces `W` to be constant, and nonzero follows from
coprimality.  The `(2,3,1)` family
`h=z^2+a`, `k=z^3+3az/2`, `W=-3a^2` is an exact calibration; `a=0` is precisely
the excluded zero-source degeneration.

What does **not** follow is the full H9/H10 theorem.  Equality of the angular
Wronskians is only a leading polynomial identity; it does not identify the
literal raw source map, its coefficient-ring cokernel, both endpoints,
rank-drop strata, or nonreduced fibres.  Therefore the H9/H10 bridge remains
CONDITIONAL at the terminal-source level.

## F07 — complete source row — PASS

In a radial chart with `u=1/t`,

`x=A(1/u)+z u^(-R)`, `y=u^H`,
`P=sum p_i(z)u^i`, `Q=sum q_j(z)u^j`,

one has exactly

`dx^dy = H u^(H-R-1) dz^du`

and

`P_z Q_u-P_u Q_z = sum_nu W_nu u^(nu-1)`,
`W_nu=sum_{i+j=nu}(j p_i' q_j-i p_i q_j')`.

Thus Keller is equivalent to

`W_nu=kappa H delta_(nu,H-R)`

for **every** row.  The prescribed source index is essential.  The non-Keller
map `(x,y^2)` in the chart `x=z/u,y=u^3` also has a single nonzero constant row,
but at the wrong index; “one constant row” by itself is not a Keller
diagnostic.

## F08/F09/F11 — contact order survives; two global overreaches fail

For a normalized horizontal divisor at infinity with
`ord_E(P)=-mD`, `ord_E(Q)=-nD`, the row source cannot lie below the leading row,
so

`kappa_E >= -((m+n)D+1)`.

The adjunction/Riemann–Hurwitz bookkeeping, after normalization (F10), forces
equality at the positive `D>0` horizontal divisors.  This numerical statement
is usable.

Two stronger source claims are false:

1. **Numerical contact does not force a universal polynomial DZ angular pair.**
   For the identity map, the birational chart
   `x=z/u^2`, `y=z/u^3` has `D=1`, numerical displacement zero and
   `y^2/x^3=1/z`, but its leading residues are `h=k=z`, with common factor and
   bracket `3h'k-2hk'=z`, not a nonzero constant.  Additional H6/U1 chart and
   source marks are indispensable.
2. **Positive canonical order does not characterize nonproperness.**  Again for
   the identity map, `x=u^-1`, `y=z u^3` has
   `dx^dy=u dz^du`, hence canonical order `+1`, while `x` has a pole and there
   is no escape divisor.  Therefore the equivalence
   “automorphism iff every boundary canonical order is negative” is rejected.

## F10/F12/F13/F14 — purity and sheet loss — REPAIRED

Raw chart orders must not be confused with normalized divisorial valuations.
For a finite cover of ramification degree `r`,

`kappa_raw = r kappa_E + (r-1)`, `D_raw=rD`,

and the map of boundary curves can separately have residue degree `delta`.
Global budgets must be divided by the appropriate `r` and `delta` before
assigning intrinsic multiplicities.

For a dominant étale polynomial map, take the normalization of the target in
the finite function-field extension.  It is finite.  The source embeds as an
open subset by Zariski main; normality/height-one extension identifies any
nonproper codimension-one boundary with a divisor of the normalization.  After
resolving the surface boundary, such a divisor is horizontal over an
irreducible nonproperness curve.  This gives the required purity/rational
boundary component without assuming completeness of the Euler flow.

Let `Gamma` be such a target curve and let `E` run over normalized boundary DVRs
dominating it.  If `e_E` is the ramification index and `f_E` the residue degree,
the generic sheet loss is

`lambda_Gamma = sum_E e_E f_E`.

At least one affine sheet survives generically: if all `mu` sheets disappeared,
a reduced equation `F_Gamma(P,Q)` would have no source zero over a generic point
of `Gamma`; but its zero divisor in the source is nonempty and quasi-finiteness
prevents an irreducible source curve from contracting to a point.  Therefore

`1 <= lambda_Gamma <= mu-1`.

In characteristic zero the boundary Jacobian order is intrinsic
`kappa_E=e_E-1` at a generic smooth point.  These normalized statements replace
the packet's ambiguous chart-cover formulas.

## F15/F16 — deep escape theorem — REPAIRED, with `mu>=3`

For a polynomial submersion `P:C^2->C`, the generic fibre over `C(P)` is
geometrically irreducible.  One route is to show that the relative algebraic
closure of `C(P)` in `C(x,y)` is trivial: a nontrivial finite intermediate
curve would make `P` factor generically through a finite map of curves; the
resulting ramification or multiple-fibre behaviour conflicts with `dP` being
nowhere zero.  In characteristic zero, relative algebraic closedness gives
geometric irreducibility of the generic fibre.

On its smooth projective model, `Q` has degree `mu` and no affine ramification,
since the tangent Keller derivation satisfies `partial_Q(Q)=1`.  If there were
no finite-value ramification at infinity, Riemann–Hurwitz gives

`0 = B_fin = 2g-2+mu+r_infty`,

forcing `(g,mu,r_infty)=(0,1,1)`, hence degree one and an automorphism (L01).
Thus every nonautomorphism has some ramified finite-value boundary place.

At a generic point of an escape divisor, solve `P(z(u),u)=p`.  The exact chain
rule gives

`d/du Q(z(u),u) = J_(z,u)(P,Q) / P_z`.

If the intrinsic boundary ramification index is `e`, then the right side has
order `e-1`, so `Q-q0` has order exactly `e`.  Therefore some escape divisor has
`e>=2`.  Combining with F14,

`2 <= e <= lambda_Gamma <= mu-1`,

so every Keller nonautomorphism satisfies the useful reviewed constraint

`mu >= 3`.

This is not a proof of JC2; it narrows the enemy.

## F18 — advertised all-higher-coefficient formula — FAIL

Take

`r=z+u^4/4`, `P=r^2+u^2/2`, `Q=-r`.

Then `J_(z,u)(P,Q)=u` exactly.  On the branch `P=1`,
`z=sqrt(1-u^2/2)-u^4/4`, so

`Q=-1+u^2/4+u^4/32+...`.

The source-row data has only the degree-two source, yet the fourth coefficient
is nonzero.  Hence the note's formula expressing every coefficient directly as
`W_nu/(nu p0')` is false.  F16's derivative identity is the valid replacement
and is sufficient for the ramification index.

## F17 — place separation / different — REPAIRED

On the generic irreducible `P`-fibre, affine points are unramified for `Q`.
Boundary points with `Q` a pole belong to the pole contribution and not the
finite different.  Finite-value boundary places are escape places, and their
characteristic-zero different exponent is `e-1`.  Thus the finite generic-fibre
different is supported exactly at the **ramified** finite escape places; shallow
`e=1` escapes contribute zero.

This geometric statement does not identify the literal H10 source vector with a
cokernel class.  The complete coefficient-ring/nonreduced H10 theorem remains
open.

## F19/L01 — avoiding line implies degree one — CONDITIONAL implication proved

Assume an entire affine target line `L` through a regular value avoids the
nonproperness set.  The restriction of the Keller map over `L~=A^1` is proper
and étale, hence a finite étale cover of degree `mu`.  Since `C` is simply
connected, the preimage is the disjoint union of `mu` affine lines, each mapped
isomorphically to `L`.

By the quoted Abhyankar–Moh–Suzuki theorem one component is a coordinate line.
Every other disjoint `A^1` component is then a parallel coordinate line, so the
pencil member cutting out the union is, up to a unit,
`prod_i (X-a_i)`.  If `mu>=2`, its derivative in `X` has a complex root, giving
a critical point, contradicting the Keller/submersion property.  Hence `mu=1`.

For completeness, degree one gives all four inverse identities without a
properness assumption: a degree-one dominant map is birational; étaleness makes
it quasi-finite, Zariski main gives an open immersion into the normal target,
and regular functions on the source identify with the polynomial coordinate
ring by the height-one/Hartogs intersection property.  Thus the inverse is
polynomial.

The missing theorem is **existence** of such an avoiding line.  This review does
not supply it.

## F20 — one-place-at-infinity criterion — FAIL

The claimed geometric equivalence is too strong.  The hyperbola `pq=1` has two
distinct places at infinity in its projective closure, yet the affine line
`p=0` misses it entirely; projectively the intersection is concentrated at one
infinite point with multiplicity two.  The correct condition is about the total
intersection divisor of the chosen line with the entire projective curve, not
about the curve having globally only one place at infinity.  The parabola
remains a valid control showing that an avoiding line is not automatic for an
arbitrary rational curve.

## F21/F22 — Euler characteristic — REPAIRED

For a generic weighted orbit, the preimage is a finite étale cover away from
nonproperness crossings.  Stratify the target orbit into disjoint open pieces
and special points, and push the constructible function “number of affine
sheets” along the map.  The loss at a transverse crossing of `Gamma` is
`lambda_Gamma`; weighting by the degree with which the generic orbit meets
`Gamma` gives the repaired generic formula

`chi(generic orbit fibre) = -sum_Gamma w_Gamma lambda_Gamma`.

At intersections/singular points of components one must use disjoint strata.
Summing component Euler characteristics directly double-counts points (the two
coordinate axes already provide the control).  Therefore formulas for atypical
corrections require explicit signed point corrections; no favorable sign is
reviewed here.

## F23 — first Newton step as written — FAIL; maximal-face version survives

The packet singled out the `j=0` row and asserted that cancellation of its
weight can only come from rows satisfying a specific index arithmetic.  This
requires that the `j=0` weight actually be maximal among **all** rows.
Without that hypothesis, a higher-weight row can contribute lower terms after
its own leading cancellation.

Exact control: with `x=t^2+zt`, `y=t^-2`, set
`F=x(xy-1)^2` and `f=F+yF^3`.  The pullback of `F` is
`z^2+z^3/t`, and `f` is regular at infinity.  The `y`-free row is `x`, but no
row has the advertised partner degree; nevertheless the coefficient at the
claimed `t^2` level cancels.  Thus the statement is false as written.

Usable repair: take the **actual maximal Newton face** of the full support.  On
that face the equal-weight index arithmetic and leading coefficient polynomial
are valid.  This still does not provide a well-founded descent.

## F24/F25/F26 — normal form, monomial exclusion, budgets — REPAIRED

The jet-straightening argument is valid in the completed local ring at the
generic point of an escape divisor: successive changes tangent to the identity
kill lower normal jets because the homogeneous source rows vanish.  It is not a
global polynomial change of coordinates, and higher rows transform during the
process.  The first nonzero normal bracket is invariant at the required order.

The monomial exclusion is also valid when `ord_E` is a genuine monomial
valuation: the valuation of a polynomial is the minimum of its monomial
weights, with no cancellation in the associated graded ring.  If both `P,Q`
were regular for a mixed-sign monomial valuation compatible with
`ord(dx^dy)>=0`, specialization to the coordinate axis forces the constant
Jacobian to vanish.  This argument does not propagate through a nonmonomial
key-polynomial tower, where cancellation is exactly the issue.

Coordinate-polar budgets and the Newton-rectangle bound survive after normalized
valuation multiplicities and the usual genericity conditions are stated.  They
bound contact/escape integers but do not imply `Delta_y=0`, `mu<=2`, H9, or H10.

## F27/F28 — B16 and basin claims — CONDITIONAL

The reviewed B16 algebra contains useful reductions, but counting equations
against coefficients is not an independence theorem and no uniform emptiness is
proved.  This review only checked low-coefficient redundancy and does not
promote either `m0` sector.

Likewise, the global basin picture is not obtained from the local Euler lift.
A polynomial vector field need not have a flow defined for all complex/real
negative time.  Any route using the basins globally must first prove the
relevant completeness/continuation statement independently; otherwise the
argument is circular with the automorphism conclusion.

## Exact negative controls preserved

The review explicitly preserves the controller's dead-route list:

- no `Delta_y=0` shortcut;
- no fixed formal Euler-correction termination;
- no purely local escape exclusion;
- no contact-only selector;
- no scalar divisorial-budget contradiction.

Additional rejected inferences from this review are: canonical-order
properness, numerical-contact⇒universal-DZ, the all-higher-row ramification
formula, the unqualified distinguished Newton-row formula, componentwise Euler
summing at crossings, and one-place-at-infinity⇔avoiding-line.

## What may be frozen and what remains open

The small independently reviewed inputs suitable for controller consideration
at their **exact scopes** are F01–F03, F05, F07–F08, F10, F12–F17, F21,
F24–F26, L01, plus the *implication* in F19.  They still require the repository's
normal independent-review/freeze procedure before any main-branch status label
is changed.

The following remain open and unpromoted: universal H9 full-source incidence,
universal H10 literal source nonmembership, the stable-lattice/source-class
bridge, formal-to-rational eigenfunction globalization, existence of the
avoiding line, B16 uniform emptiness, unrestricted JC2, and the final Lean
producer.

## Verification provenance

`check_review.py` supplies 161 exact symbolic assertions and a deliberate
mutant that must fail.  The checks validate identities and explicit
counterexamples; they do not substitute for the universal proofs above.
`source-manifest.json` pins all 36 Fable files.  Four checker names mentioned in
late notes are absent from the pinned tree.  The original source checkers were
read but not rerun.  No full repository gate or Lean build is claimed by this
worker packet.
