# Cycle leakage: dicritical incidence balance and the corrected end residual

21 September 2026. Astra mathematical discovery author. AUTHOR-PROOF;
independent reconstruction required. Assignment base `06e42a33`, with the
underlying author slot named for `2438a849`. No authoritative state is edited.
Unrestricted JC2 and the universal cycle implication remain OPEN.

## EXACT TARGET

Let `F:X=A2_C -> A2_C` be a polynomial Keller map of field degree `mu>1`.
Use its actual finite normalization `pi:Y -> A2` and open immersion
`X=Y\M` from C/201--202. Its COMPLETE reduced nonproper divisor is
`D=C_1 union C_2`, both components having finite birational normalization
`A1`. Their finite mutual intersections are precisely `y_1,y_2`, ordinary
transverse nodes at smooth points of both components. Other singularities
are intrinsic nodes or unibranch points. Keep all actual primes, not just
ramified primes. Write `e_i=mu-d_i`, and

    r=sum_(z outside {y_1,y_2}) Delta_z,      n=1+r.

The reviewed local orbit partition at the two nodes and C/287--288 give
`#F^{-1}(y_1)=#F^{-1}(y_2)=n`. For an actual C/284 tube connector `tau`
through `C_i`, use the SAME connector for the local groups and sheet sets.
The predecessor identity is

    |A_1 intersect T_tau^{-1} A_2|=n-epsilon_i(tau).

The target sufficient for the two-core consumer is

    exists i in {1,2}, exists tau in the C_i tube:
        epsilon_i(tau)<=r.                                  (T)

This is existence of one common source sheet. It is neither an assertion
about every connector nor a claim of ordinary generation. Generation, or
absence of a common fixed sheet, must separately be established in this
chosen frame before applying C/287--288/C/300 and C/273--274.

## FIRST UNSUPPORTED BRIDGE

The actual boundary tree, its volume and infinity-line divisors, and
retained incidences have not been shown to prohibit the simultaneous
weighted unit flows in Section 5. This packet proves a restriction on
those flows and corrects the predecessor's linking reduction. It does NOT
prove the unrestricted implication (T).

New proved scope: (T) holds if, for either opposite component, `1+r` is
not a bounded signed sum of its actual missing-prime ramification indices,
with bounds given by residue degrees. For immersed components all residue
degrees are one and `r=0`. This closes an infinite structural subclass of
the connector problem; it is not an unconditional exclusion of that
subclass unless the same-frame geometric core consumer is also supplied.

## 1. Source curve components, not free permutation data

Fix `i`, put `j=3-i`, and let `J_j` index the actual missing primes over
`C_j`. Denote their normal ramification indices by `a_Z>=1` and the degrees
of their normalization maps to `C_j^nu=A1` by `f_Z>=1`. Then

    e_j=sum_(Z in J_j) a_Z f_Z.                              (1)

The primes with `a_Z=1` remain in this sum. At either chosen node every
distinguished branch is smooth. The C/299 local cyclic-extension argument
(C/126's orbit factorization, followed by normal extension) therefore
gives, at each point of `Z` over that node, coordinates with

    pi(u,v)=(u^(a_Z),v),   Z={u=0},
    C_j={first target coordinate=0},
    C_i={second target coordinate=0}.                       (2)

Coordinates can be chosen because the two branches are transverse. The
point is smooth in `Y`, its residue map is locally an isomorphism, and
exactly ONE retained `C_i` branch is present: `{v=0}`. It meets `Z`
transversely and has degree `a_Z` over `C_i` there. There is no retained
`C_j` branch in this local orbit component. In particular, above either
`y_k`, the prime `Z` has exactly `f_Z` distinct such points.

Let `Gamma_alpha` run over the irreducible components of `F^{-1}(C_i)`
in the ORIGINAL affine source. Their closures in `Y`, then normalizations,
are finite over `C_i^nu=A1`. Indeed each closure is finite over `C_i`, and
normalization of an affine complex curve is finite; factoring through the
normalization of `C_i` preserves finiteness. Let the resulting degrees be
`d_alpha`. Define

    n_(alpha,k)=#(Gamma_alpha intersect F^{-1}(y_k)),
    m_(alpha,Z,k)=#(points of Z over y_k lying on the closure of Gamma_alpha).

These are literal source incidences. At a source point over `y_k`, etaleness
and smoothness of the target `C_i` branch give multiplicity one and a unique
`Gamma_alpha`. At a missing point the same facts follow from (2). Thus

    d_alpha=n_(alpha,k)+sum_Z a_Z m_(alpha,Z,k),     k=1,2,    (3)
    sum_alpha m_(alpha,Z,k)=f_Z.

There are no other points in these finite normalization fibres. Missing
primes over `C_i` cannot contribute a retained `C_i` branch at this smooth
point, by the last assertion after (2).

Removing the finitely many points above the total singular locus from the
normalization of each `Gamma_alpha` leaves a connected curve. Hence a
`C_i` tube connector takes some sheet of `A_1` to some sheet of `A_2` iff
some `Gamma_alpha` contains a point over EACH of `y_1,y_2`. Project a path
on that connected normalized curve and use C/284's pathwise retained
transport. No independent rewhiskering of a generating tuple is performed.

## 2. Bounded signed-incidence obstruction

For actual indices and residue degrees define the finite set

    B_j={sum_(Z in J_j) a_Z c_Z : c_Z in Z, |c_Z|<=f_Z}.      (4)

**Theorem.** If `n=1+r` does not belong to `B_j`, then there is a connector
in the `C_i` tube with `epsilon_i(tau)<=r`.

Proof. Suppose no such connector exists. By Section 1, no `Gamma_alpha`
meets both selected source fibres. Let `W` be the set of components meeting
the first source fibre. Then

    sum_(alpha in W) n_(alpha,1)=n,
    sum_(alpha in W) n_(alpha,2)=0.

Subtract (3) at the two endpoints and sum over `W`. This gives the exact
identity

    n=sum_Z a_Z c_Z,
    c_Z=sum_(alpha in W)(m_(alpha,Z,2)-m_(alpha,Z,1)).          (5)

Each of the two sums contributing to `c_Z` lies between zero and `f_Z`,
because a missing point belongs to precisely one retained component. Thus
`|c_Z|<=f_Z`, contradicting `n notin B_j`. A common source sheet gives
`epsilon_i(tau)<=n-1=r`, as required. QED.

This is a bounded incidence condition, not just an integer-lattice
condition. Replacing `|c_Z|<=f_Z` by unrestricted coefficients destroys
information. It includes the old numerical sufficient condition
`1+r>e_j`, since `B_j subset [-e_j,e_j]`, and also excludes holes inside
that interval. It retains the original source field degree and Euler
ledger; no quotient cover is assigned Euler characteristic one.

**No double charging.** Equation (5) counts each actual point over `y_1`
or `y_2` once. A prime meeting `W` at both endpoints cancels to the extent
of that repeated incidence. One may not add this signed difference as a
second positive defect, or charge the same prime a further `e_j` after
using (5). It is a conservation equation, not extra Euler reserve.

## 3. Immersed consequence and its actual incidence graph

If both components are immersed at every finite branch, C/299 gives
`Y` smooth, missing primes pairwise disjoint affine lines, `f_Z=1`, and
`r=0`. Write `p_k` for the unique source point over `y_k`. Then

    B_j={sum_Z a_Z c_Z : c_Z in {-1,0,1}}.                   (6)

Theorem 2 proves `X_i^E` whenever `1 notin B_j`. In particular it proves
that implication in each of the following structural cases:

* all `a_Z` over `C_j` have a common divisor greater than one;
* there is just one missing prime over `C_j`, with index greater than one;
* the bounded signed sum excludes one even though the gcd is one, for
  example indices `(2,5)`.

These are conditions on the actual missing primes, not on the target
projection degree or on a guessed cycle passport.

For the full residual retain more than the sum (6). Form an incidence
multigraph `G_i`: its vertices are the retained components `Gamma_alpha`,
and each actual prime `Z` over `C_j` is one directed edge of weight `a_Z`,
from the component meeting `Z` over `y_1` to the component meeting it over
`y_2`. Loops are allowed and cancel from divergence. Equation (3) is

    weighted outdegree(alpha)-weighted indegree(alpha)
       =[p_2 in Gamma_alpha]-[p_1 in Gamma_alpha].          (7)

If `X_i^E` fails, the two marked vertices differ, and this graph carries
the displayed unit imbalance between them. Every separating cut satisfies
the corresponding signed weight equation. In particular, an edge which
is a bridge separating those two vertices must have weight one. If all
indices exceed one, such a failure requires the marked vertices to remain
connected after all bridges are deleted. To see connectivity itself, sum
(7) over any connected component of the graph; its divergence is zero.

This graph is an ACTUAL retained/dicritical incidence graph. It is not the
boundary dual tree, and the tree property for the latter does not make
`G_i` a forest: its vertices include affine retained curves. The graph is
an economical record of the new residual, not an independently generated
complement presentation.

## 4. Correct completion and linking formula

For the immersed case choose a smooth projective completion `S` containing
the SAME smooth `Y`, and resolve its boundary at infinity without changing
`Y`. This is obtainable from the C/201 resolution by contracting the
exceptional curves over smooth finite `Y`, then resolving at infinity.
Its full source boundary is `E=S\X=B union (union Zbar)`, where
`B=S\Y` is connected. Each `Zbar` has one attachment to `B` and is a leaf;
there are no finite exceptional tails in this chosen model. One can blow
up further at infinity to separate the finitely many retained curves
being compared. These operations leave all incidences in (7) unchanged.

Let `Q=(E_v.E_w)` be the ACTUAL intersection matrix, with the complex
orientation; it is not its negative. The boundary components form a basis
of `Pic(S)`: generation follows from `Pic(A2)=0`, and a relation would be
the divisor of a rational function whose restriction to `A2` is a unit,
hence a nonzero constant. The rational surface intersection pairing is
unimodular. For a retained curve `Gamma` let

    nu(Gamma)_v=Gamma_bar.E_v.

The coefficient vector of its class in this basis is `Q^{-1}nu(Gamma)`.
For two distinct retained curves therefore

    I_A2(Gamma,Gamma')
      =nu(Gamma)^t Q^{-1}nu(Gamma')
         -sum_(q in E) I_q(Gamma_bar,Gamma'_bar).            (8)

After separating their boundary germs the last sum is zero. The
complex-oriented linking number of their full links in a large source
sphere equals their total affine intersection multiplicity, by the
intersection definition of linking in the enclosed four-ball. It therefore
equals the POSITIVE `Q^{-1}` expression in (8). The plumbing boundary of
a neighborhood of `E` has the opposite boundary orientation to that of the
compact affine core; using its orientation changes the linking sign.

**Sign control.** Two transverse affine lines have one finite intersection.
For `S=P2`, `E=L_infinity`, `Q=[1]` and both incidence vectors are `[1]`.
The formula with `-Q^{-1}` in predecessor Lemma D gives `-1`, so cannot
equal its displayed positive finite intersection number without explicitly
reversing the orientation or redefining `Q`.

Now let `Gamma_i` be the retained component through `p_1`, and put
`delta_i=[p_2 in Gamma_i]`. All intersections of these two curves in `X`
map to the two mutual nodes, and `F` is an analytic isomorphism at those
source points. Consequently

    lk(L_Gamma1,L_Gamma2)=1+delta_1 delta_2.                 (9)

Thus linking TWO means both existential connector statements hold.
Linking ONE means AT LEAST ONE fails. It is not equivalent to both
failing, and does not refute the desired `X_1^E OR X_2^E`.

If both fail, let `Gamma_(i,k)` be the DISTINCT components of family `i`
through `p_k`. After boundary separation, the full residual satisfies

    (nu(Gamma_(1,k))^t Q^{-1}nu(Gamma_(2,l)))_(k,l=1,2)
        = [[1,0],[0,1]].                                  (10)

This paired record, together with the two unit flows (7), replaces the
single scalar `lk=1` as the exact immersed failure target.

## 5. What the actual infinity and volume data add

The corrected matrix is necessary but not the whole source. Put

    H=phi^*L_infinity=sum_v h_v E_v,
    div(dx wedge dy)=sum_v k_v E_v.

Here the rational form is the original source volume, transported without
altering the source. The Keller identity gives its actual canonical
coefficients. The following are exact constraints in the chosen model:

    h_v>=0, supp(h)=B, H nef, H^2=mu;
    h_Z=0, k_Z=a_Z-1.

If `b(Z)` is the unique boundary neighbor of a missing leaf and it maps
to `C_j`, projection formula and residue degree one give

    (Qh)_Z=h_(b(Z))=deg(C_j).                              (11)

Adjunction on its smooth rational closure gives

    (Qk)_Z=-2-Q_ZZ,
    k_(b(Z))=-2-a_Z Q_ZZ.                                (12)

Equivalently, with augmented coefficient `kappa=k+1`,
`kappa_Z=a_Z` and `kappa_(b(Z))=-1-a_Z Q_ZZ`. The finite points used
in (7) are literal transverse incidences on these leaves; their degrees
`a_Z` in (3) are not independently selectable from (12).

For each retained `Gamma` mapping with degree `d_Gamma` onto `C_i`,
projection formula also imposes

    h^t nu(Gamma)=d_Gamma deg(C_i).                        (13)

The full `Q` is the actual plumbing lattice and carries its actual gluing.
No Seifert structure for the entire boundary is inferred from a piece,
and no filling slope is chosen to make a determinant work. A proposed
Seifert shortcut would still need its marked actual corner and peripheral
map, as in T123/actual-gluing/04; those hypotheses are not automatic here.

**First remaining source implication.** Prohibit simultaneous marked unit
flows (7) and the four effective retained-curve classes (10), with their
actual finite maps, nonnegative incidences, and (11)--(13), in one original
plane-source completion. This is stricter than the predecessor's scalar
linking target. This packet neither proves that prohibition nor constructs
a finite polynomial Keller map realizing those records.

## 6. Exact controls and stopping boundary

### A. Full source-plane end topology alone permits the matrix (10)

In the actual affine plane with coordinates `(x,y)` take

    A_1={x=0}, A_2={x=1},
    B_1={(x-1)y=1}, B_2={xy=1}.

The cross-intersection matrix is exactly (10): diagonal intersections
are `(0,-1)` and `(1,1)`, each transverse, and off-diagonal intersections
are empty. Both within-family pairs are disjoint. Resolve their closures
at infinity as follows. Blow up the common vertical direction, then its
two points labelled `x=0,1`; independently blow up the horizontal direction
and two successive points of common contact of the hyperbolas. In vertex
order `(L,V,V0,V1,H,H2,H3)`, the weights are

    (-1,-3,-1,-1,-2,-2,-1),

and the edges are `L-V,V-V0,V-V1,L-H,H-H2,H2-H3`. Incidences are

    nu(A_1)=V0, nu(A_2)=V1,
    nu(B_1)=V1+H3, nu(B_2)=V0+H3.

The exact `Q^{-1}` calculation gives (10). These are actual blowups of
`P2`, so the source is exactly `A2` and the boundary end is the actual
source sphere. This decisively rules out a contradiction from that matrix
and the undecorated source boundary alone. It is NOT a Keller control:
it supplies no finite `pi`, no complete nonproper divisor, and no index
decoration satisfying (2),(7),(11)--(13). In particular the `V0,V1`
volume coefficients are `-1`, not `a_Z-1>=0` for hypothetical missing
leaves. That missing hypothesis is explicit, not suppressed.

### B. The surviving signed sum occurs in exact finite curve covers

Set

    t(z)=4z^3/(27(z-1)).

This is a degree-three finite map
`P1\{1,infinity} -> A1`, with fibres

    t=0: 3[0],
    t=1: 2[3/2]+[-3].

Indeed `4z^3-27z+27=4(z-3/2)^2(z+3)` and
`t'(z)=4z^2(2z-3)/(27(z-1)^2)`. Delete `0,3/2` from its source;
one endpoint retains a point and the other does not. Combine this cover
with a disjoint copy of `1-t(z)`. The total degree is six, each endpoint
has exactly one retained point, the two missing indices are `(2,3)`, and
the retained points lie in different connected components. Each retained
component has Euler characteristic `-2`; the total `-4` is `1-(2+3)`.
The unit balance is exactly `3-2=1`, with no order-one missing index.

Each retained component is an actual smooth affine plane curve:
`w*z*(z-1)*(2z-3)=1`. On it the same function is the polynomial
`(4/27) z^4(2z-3)w`. Its finite completion above `A1` is the punctured
projective line just specified. This strengthens the predecessor's curve
control `(1,2)` without a permutation scan. It does NOT assemble the two
copies, either family of missing primes, or both families of retained
curves into the required finite smooth surface normalizer of a Keller
source. Its scope is the finite-curve/interface obstruction only.

### C. Mutation controls and evidence

The companion checker independently derives the blowup intersection
matrix from six blowup operations, verifies the matrix against direct
affine intersections, and verifies the rational cover by exact polynomial
factorization and differentiation. It rejects the negative inverse sign,
and exhibits the quantifier error using `(delta_1,delta_2)=(1,0)`.
It checks that `(2,5)` has gcd one but cannot make the bounded signed sum
one, whereas `(2,3)` can; allowing an extra copy of index two would
incorrectly admit `5-2-2=1`. These checks test independent geometric and
arithmetic oracles, not repository status or the wording of this packet.

No predecessor low-index enumeration was rerun, no filling slope was
guessed, and no independent review is claimed. BP21's overlap identity is
compatible with the source-sheet identity used here; it supplies no
additional geometric bound on the new unit flows. The imported BP21
support claims are not needed for the proof.

## SCOPE, CONSUMER, RESIDUAL, NON-CLAIMS

SCOPE: author proof of (T) under the explicit bounded signed-incidence
obstruction; in particular its all-immersed common-divisor subclass.
Author repairs of the boundary sign and of the scalar-linking quantifier.

CONSUMER: a chosen tube connector with one common source sheet. Supply
ordinary joint generation, or no common retained fixed sheet, in precisely
that chosen frame to use C/287--288/C/300. The packet supplies no such
generation theorem, and choosing the connector does not preserve an
unrelated pre-existing generating tuple.

RESIDUAL: generally `1+r in B_1 intersect B_2`, with actual component
assignments realizing (3),(5) if both connector directions fail. In the
immersed case, both families have distinct components through `p_1,p_2`,
their cross matrix is (10), and each actual prime incidence graph has
the unit divergence (7), with the SAME volume/infinity records (11)--(13).

NON-CLAIMS: no universal cycle bound, no source-faithful Keller
counterexample, no refutation of (T), no theorem turning the prime
incidence graph into a forest, no reconstruction from a lattice, no
arbitrary-connector generation, and no unrestricted JC2 result. Novelty
is unresolved; the degree conservation and intersection arguments are
elementary rederivations, not claims of new general geometry.
