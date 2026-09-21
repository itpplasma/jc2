# Multibranch selected points in the tube-aligned source-Euler consumer

Author: Fable/Claude lane-5 agent, 2026-09-21, research HEAD
`a785a0c69bd8d3961820d587183dfcd6e1d677bc`. Status: **AUTHOR-PROOF**, not
reviewed, not promoted. Consumer only: it produces no joint generation.

## 0. Contract

    CLAIM: For a complete reduced nonproper divisor D (irreducible or not) of an
      actual plane Keller map of degree mu>1, with finitely many selected points
      T (some multibranch), local groups K_y whiskered by the connectors of an
      aligned-incidence forest, the source sheets A_y satisfy
        |intersection_(y in T) A_y| >= 1 + sum_(z in S\T) Delta_z
                                        + sum_(i: a_i=0) e_i - sum_i u_i e_i,
      where a_i (u_i) counts aligned (unaligned) branches of C_i at selected
      points. If the right side is >=1 and <rho(K_y): y in T> is transitive on
      the mu sheets, then mu=1.
    SOURCE: original F:A2->A2, D=A_f complete reduced, components C_i with
      normalization A1, actual finite normalization Y, X=A2=Y\M (C201--202).
    INPUTS (established, INDEPENDENT-PASS-WITH-SCOPE): C201--202; C31; C126 (L);
      ledger (B) of C/287 s.2 (reviewed C/288); transport lemma C/284 s.3
      (reviewed C/285); forest basing lemma C/300 s.3 (reviewed C/300 review).
      AUTHOR (used only for context, not in the proof): one-fibre-source-
      saturation-unions s.2 (blob b093a98f71a48383c9c7443a3185fceaa947bc6b).
    DELTA: C/284 handles unibranch selected points on one curve; C/300 handles
      component-simple selected points with forest incidence; C/287 (3) handles
      arbitrary selected points with unaligned connectors at cost
      sum_i (c_i-1)e_i. This note aligns ONE branch per component at each
      selected point (including intrinsic multibranch points) and prices every
      remaining branch exactly: cost sum_i u_i e_i - sum_(a_i=0) e_i.
    FIRST GAP (for a cost-free multibranch selection): the holonomy of the
      branch-comparison loop of an unaligned branch is a global element of
      rho(G) not known to preserve the aligned retained set (section 5).
    CONTROLS: finite-set sharpness instances (check_aligned_core_budget.py);
      the C/300 cycle/intrinsic-multibranch controls; C/285 S3 control.
    OUTPUT: Theorem 3.1, consumed by 03-conditional-assembly.md (H_A, H_C).
    CHECK: independent reconstruction of Lemma 2.1 and of the set identity
      (3.2); replay of the checker with mutation controls.

## 1. Setting and the exact reviewed inputs

`F:A2->A2` Keller, `mu>1`, `D=C_1 cup...cup C_h` the complete reduced
nonproper divisor, each `C_i` with normalization `A1` (interface I1 of
`01-coverage-tree.md`, gap G0 applies). `pi:Y->A2` the finite normalization,
`X=Y\M`, no isolated omitted points (C201--202). `V=A2\D`, `G=pi_1(V,b)`,
`rho:G->Sym(Omega)`, `|Omega|=mu`, transitive. `d_i` the generic retained
degree of `C_i`, `e_i=mu-d_i>0` (a missing prime dominates every component of
the complete divisor; C/267 s.1, C/287 s.2).

`S subset D` finite, containing every singular point of `D` and the selected
points; `b_(i,y)` the number of analytic branches of `C_i` at `y`,
`b_y=sum_i b_(i,y)`, `n_y=#F^(-1)(y)`.

* **(C31)** For every `y in D` and every basing of the local group
  `K_y=image(pi_1(B_y\D,b_y)->G)` by a connector `tau_y:b->b_y`: the fibre
  `F^(-1)(y)` is in bijection with the sheets `sigma in Omega` that are fixed by
  `rho(K_y)` and retained along every branch of `D` at `y`. Write `A_y` for
  this set, transported to `b` by `tau_y`; `|A_y|=n_y`, and `rho(K_y)` fixes
  `A_y` pointwise.
* **(C126, L)** In the local frame at `b_y`, for every choice of local paths
  from `b_y` to normal circles of the branches `j` of `D` at `y`, the branch
  retained sets `R_(y,j)` have `|R_(y,j)|=d_(c(j))` and pairwise disjoint
  complements; hence `|intersection_j R_(y,j)|=mu-sum_i b_(i,y)e_i` and
  `Delta_y := mu-sum_i b_(i,y)e_i-n_y >= 0`. (C/126 review lines 141--150;
  the disjointness is orbitwise, hence independent of the local path choice.)
* **(B)** `sum_i e_i + sum_(y in S) Delta_y = mu-1` (C/287 (B), reviewed
  C/288 s.1; also C/263).
* **(Transport)** Along any path inside the oriented normal circle tube
  `P_i` over `C_i^o=C_i\Sing(D)`, parallel transport of the complement cover
  maps the retained set at the start circle bijectively onto the retained set
  at the end circle (C/284 s.3, reviewed C/285; C/300 s.3 notes it applies to
  a component of a union after deleting every total singularity).
* **(Forest basing, C/300 s.3)** Given a forest `Q` with component vertices
  and point vertices, one edge `i--y` per chosen branch of `C_i` at `y`,
  there are connectors `eta_i:b->v_i in P_i`, `tau_y:b->b_y`, local paths
  `lambda_(iy):b_y->v_(iy)` (in `B_y\D`, to a normal circle point of the chosen
  branch) such that for every edge the branch retained set at `v_(iy)`, pulled
  back along `lambda_(iy)` then `tau_y`, is the single set `R_i:=` pullback of
  the retained set at `v_i` along `eta_i`. Put `E_i=Omega\R_i`, `|E_i|=e_i`.
  The C/300 construction chooses, for each edge, "a smooth point on that
  analytic branch close to y"; it never uses that a point vertex has at most
  one branch of a component except through the edge set. We use it with an
  explicitly chosen branch per edge.

## 2. Local lemma: source sheets at a multibranch point

**Lemma 2.1.** Fix `y in D` and any connector `tau_y`. (a) `A_y` is well
defined: a sheet `sigma` fixed by `rho(K_y)` corresponds to a point `P_sigma`
of `Y` over `y` at which `pi` has local degree one, and `sigma in A_y` iff
`P_sigma in X`; this does not depend on the local paths used to define the
branch retained sets. (b) For every branch `j` at `y` and every local path
choice, `A_y subset R_(y,j)` (transported by `tau_y`). (c) In the frame `b`,

    Omega \ A_y = ( disjoint union over branches j of (Omega\R_(y,j)) )
                  disjoint_union V_y,      |V_y| = Delta_y.              (2.1)

*Proof.* Since `Y` is normal, its points over `y` are analytically
irreducible, so for a small ball `B_y` the connected components of
`pi^(-1)(B_y)` biject with `pi^(-1)(y)`, and (restricting the cover to
`B_y\D`) with the `rho(K_y)`-orbits on `Omega`; the orbit size is the local
degree of `pi` at that point. A fixed sheet is a singleton orbit, i.e. a point
`P_sigma` of local degree one, where `pi` is a local isomorphism onto `B_y`.
If `P_sigma in X`, then `F` is a local isomorphism at `P_sigma`, the lifted
germs of all branches at `P_sigma` lie in `X`, so `sigma` is retained along
every branch for every local path (the lifted germ is unique because the
local degree is one), and C31 counts `sigma` in the fibre. If `P_sigma in M`,
then since `M` has no isolated points and `pi` is a local isomorphism at
`P_sigma`, `M` near `P_sigma` is a union of lifted branch germs of `D`, so
`sigma` is missing along at least one branch and C31 excludes it. This proves
(a) and (b). For (c): by (L) the sets `Omega\R_(y,j)` are pairwise disjoint,
`A_y subset intersection_j R_(y,j)` by (b), and
`|intersection_j R_(y,j)|-|A_y| = mu-sum_i b_(i,y)e_i-n_y = Delta_y`
defines `V_y`. QED

Remark. This is exactly the local count used in C/287 s.4 ("C31 gives
|A_y|=n_y and K_y fixes A_y pointwise") and in C/300 s.4 for component-simple
points; the only addition is the explicit path-independence in (a), which is
what allows one branch of an intrinsic multibranch point to be aligned while
the others are not.

## 3. The aligned-core budget theorem

**Data.** A finite selected set `T subset S`. An *alignment* is a set `E` of
incidences `(i,y,beta)` with `y in T`, `beta` an analytic branch of `C_i` at
`y`, at most one incidence per pair `(i,y)`, such that the graph `Q_E` with
component vertices `i`, point vertices `y in T`, and one edge `i--y` per
incidence in `E`, is a forest (isolated vertices allowed). Branches at
selected points not in `E` are *unaligned*. Put

    a_i = number of incidences of E on component i,
    u_i = sum_(y in T) b_(i,y) - a_i   (unaligned branches of C_i at T),
    cost(E) = sum_i u_i e_i - sum_(i: a_i=0) e_i.

Use the C/300 forest-basing connectors for `Q_E` (section 1), with the branch
of each edge chosen as its incidence prescribes; whisker every `K_y`, `y in T`,
by the resulting `tau_y`, and transport `A_y` by the same `tau_y`.

**Theorem 3.1 (aligned-core budget).** With these connectors,

    |intersection_(y in T) A_y| >= 1 + sum_(z in S\T) Delta_z - cost(E).   (3.1)

Consequently, if `cost(E) <= sum_(z in S\T) Delta_z` and the subgroup
`<rho(K_y): y in T>` acts transitively on `Omega`, then `mu=1`.

*Proof.* Fix `y in T`. In the frame `b`, decompose by Lemma 2.1(c):

    Omega\A_y = ( disjoint union_(j aligned at y) (Omega\R_(y,j)) )
              disjoint_union ( disjoint union_(j unaligned at y) (Omega\R_(y,j)) )
              disjoint_union V_y.                                        (3.2)

For an aligned branch `j` of component `i` at `y`, the forest-basing lemma
gives `R_(y,j)=R_i` (the same set for every aligned occurrence of `C_i`), so
`Omega\R_(y,j)=E_i`. For an unaligned branch `j` of component `i`, the set
`Omega\R_(y,j)` has cardinality `e_i` but is not identified with `E_i`.
Taking the union over `y in T` and counting each `E_i` once,

    |union_(y in T)(Omega\A_y)|
      <= sum_(i: a_i>=1) e_i + sum_i u_i e_i + sum_(y in T) Delta_y
       = sum_i e_i - sum_(i: a_i=0) e_i + sum_i u_i e_i + sum_(y in T) Delta_y
       = (mu-1) - sum_(z in S\T) Delta_z + cost(E),

using (B) in the last step. The complement of this union is
`intersection_(y in T) A_y`, which gives (3.1). Every `rho(K_y)` fixes `A_y`
pointwise (C31), so the generated subgroup fixes the intersection pointwise;
a transitive group on `mu>1` points has no fixed point. QED

**Corollary 3.2 (special cases; all recover reviewed statements).**

1. `h=1`, every selected point unibranch (`b_y=1`), each aligned by its unique
   branch, `T` = all unibranch bad points, nodes unselected with `Delta=0`
   (C126 exact node count): `cost(E)=0` and (3.1) reads
   `|intersection A_y| >= 1`; since `A_y subset R cap Fix(rho(K_y))=T_y`, this
   is C/284 (4.1). (C/284 obtains equality `|T_y|=n_y`; the inequality
   `|T_y|>=n_y` suffices for the union bound.)
2. All selected points component-simple and every branch aligned
   (`u_i=0`, `Q_E` the C/300 incidence forest): (3.1) is C/300 (F) with the
   extra nonnegative term `sum_(a_i=0) e_i`.
3. `E` empty (no alignment; arbitrary connectors): `a_i=0`, `u_i=c_i`,
   `cost=sum_i (c_i-1)e_i`, and (3.1) is the C/287 s.4 argument, whose
   contradiction condition is (3) there.
4. `h=1`, `T` arbitrary, one aligned branch per selected point:
   `cost(E)=e*sum_(y in T)(b_y-1)`. This is **Theorem A** of
   `01-coverage-tree.md` and `03-conditional-assembly.md`: a selected
   multibranch point of an irreducible curve costs `e` per extra branch, and
   the price is payable only by unselected defect slack `sum_(S\T) Delta_z`.
   Compared with C/287 (3) at `h=1` (cost `(sum_T b_y - 1) e`) the saving is
   `(|T|-1)e`, the tube-alignment gain of C/284 extended to multibranch points.
5. General `h`, `T=T_1 cup T_2` with `T_1` component-simple forest-aligned and
   `T_2` intrinsic multibranch points each aligned by one branch of each
   incident component (if the enlarged graph is still a forest):
   `cost(E)=sum_(y in T_2) sum_i (b_(i,y)-1) e_i` minus `sum_(a_i=0) e_i`.
   This is **Theorem B** of the assembly.

## 4. What C/287 already gives and what is new

* C/287 s.4 (reviewed) already admits selected multibranch points, with every
  branch counted: cost `sum_i (c_i-1) e_i`, `c_i=sum_(y in T) b_(i,y)`. Its
  one-per-component discount comes from the ledger (B), not from alignment.
* C/300 (reviewed) removes the repeated-occurrence cost for component-simple
  points on a forest and states explicitly that an intrinsic multibranch point
  "cannot be replaced by one component vertex".
* New here (author): the alignment may include exactly one branch of each
  component at an intrinsic multibranch point, with the C/300 construction
  unchanged; the remaining branches are priced individually, giving
  `cost(E)` above. The gain over C/287 for such points is `(a_i-1)e_i` per
  component with `a_i>=1`. Nothing is gained for a point whose extra branches
  are all unaligned unless slack `Delta_z>0` exists at unselected points.
  In the node-plus-unibranch scope of C/284 every unselected node has
  `Delta=0`, so there a selected node or tacnode always costs `e>=1`, and the
  bound (3.1) is `<=0`: the method cannot exclude such a selection by counting.

## 5. First exact bad bridge for a cost-free multibranch selection

Let `y in T` have two branches `beta` (aligned) and `beta'` (unaligned) of the
same component `C_i`. In the frame `b` the set `Omega\R_(y,beta')` equals
`g E_i` where `g=rho(gamma)` and `gamma` is the loop `tau_y * lambda_(beta')`
(local path to the `beta'` circle) followed by the tube path in `P_i` from
that circle back to `v_i` and `eta_i^(-1)`. The loop `gamma` leaves the tube
exactly on `lambda_beta^(-1) * lambda_(beta')` inside `B_y\D`, so `gamma` is a
global element of `G`, not a peripheral one; it is the 2-cycle holonomy of the
multi-edge `i--y` in the incidence multigraph, i.e. the "incidence cycle"
whose holonomy C/300 calls uncontrolled. The branch `beta'` is free (counted
inside `E_i`) iff `g E_i = E_i`, i.e. `g in Stab_(rho(G))(R_i)`. No reviewed
statement bounds `g`; the peripheral image `Gamma_i` preserves `R_i` (C3P),
but `gamma` is not peripheral. This is the exact bridge, not a renamed
conjecture: a proof that the branch-comparison holonomy of every intrinsic
multibranch point lies in the stabilizer of the aligned retained set would
make `cost(E)` vanish for that point.

**Finite-set control (sharpness of the counting, not a geometric
realization).** Take `mu=4`, `h=1`, `d=3`, `e=1`, `Omega={1,2,3,4}`,
`R={1,2,3}`, `E={4}`. Two selected unibranch points with `A_1={1,2}`,
`A_2={2,3}` (`n_1=n_2=2`, ledger (B): `e+Delta_1+Delta_2 = 1+1+1 = 3 = mu-1`
with `Delta_y = mu-e-n_y = 1`) satisfy `|A_1 cap A_2|=1` as (3.1) predicts
with `cost=0`. Adding a selected node `y_3` whose aligned branch has missing
set `E` and whose unaligned branch has missing set `gE={1}` gives
`A_3 subset R cap gR = {2,3}`; with `n_3=2d-mu=2`, `A_3={2,3}` and the triple
intersection is `{2}`, but the holonomy `g'` with `g'E={2}` gives
`A_3={1,3}` and empty triple intersection: the bound `1-e=0` is attained. So
(3.1) is sharp as a statement about finite sets, and the sign of the
multibranch cost cannot be improved without information on `g`.
`check_aligned_core_budget.py` replays (3.1) on random instances of the set
model (aligned `E_i` shared, unaligned sets arbitrary of size `e_i`, all
disjoint at each point, `|V_y|=Delta_y`, ledger (B) enforced) and confirms
attainment of the bound; it tests the counting only.

## 6. Non-claims and consumer

No joint generation is produced. No polynomial curve realizing the sharp
control is exhibited. Gap G0 (A1 normalization interface) and every C31/C126/
C201--202 hypothesis are inherited. Theorem 3.1 is consumed by
`03-conditional-assembly.md` as the fixed-sheet consumer for leaves I.1.d and
II.2.b-multibranch of the coverage tree; its producers remain RED (A, C).
