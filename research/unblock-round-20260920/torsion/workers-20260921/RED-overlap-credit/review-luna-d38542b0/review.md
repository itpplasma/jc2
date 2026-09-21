# Luna audit: RED-overlap-credit

Date: 2026-09-21.  Frozen candidate: commit `3af8a93c1eb6225dc15cb0ed2f647042b4c53965`.
The packet files and the dependency blob IDs recorded in its `README.md` were
read from the current `main` checkout.  The unrelated pre-existing worktree
changes were not touched.

## Verdict

**VERDICT: FAIL WITH SCOPE.**

The set-theoretic overlap identity, the finite leak accounting, the balanced
`e_i` reduction, and the conditional retained-component interpretation are
correct at their stated hypotheses.  They do not prove the target
overlap-credit route, because the first load-bearing source implication is
still open:

> for an actual Keller source, bound the closing-edge leak `l_(i,y)` (or prove
> the required `l=0`) from the global Keller condition.

This is not an inference silently made by the packet: `01-target-and-bridge.md`
and `02-result.md` explicitly identify it as the first unsupported bridge and
make no claim that it is solved.  Thus the packet is useful conditional
evidence, but cannot be promoted as a closing theorem.

## Reviewed scope

I audited:

* Theorem 1(a)--(g), including nonincident components, `Ovl_Phi`, the union
  `L` versus the sum of per-edge leaks, and the closing-edge transport
  convention.
* Theorem 2 and its dependence on actual normal-tube transport and on the
  component-incidence interpretation.
* Proposition 3, including where `J(F)` being a nonzero constant is used,
  affine intersection multiplicities, and the link-at-infinity statement.
* Lemma 4 and the balanced-`e_i` consequences, including the exact scope of
  `CHAU07-LINECOMP` and the residual-profile enumeration.
* Proposition 5's generic-line Euler/place count, its primitivity step, and
  the non-Keller mutation controls.
* The packet's source dependencies and all three checker scripts.  I also ran
  an independent standard-library checker, saved as
  `check_independent.py` in this review directory.

## Theorem 1: PASS, with one notation repair

Let `B_y = Omega\\A_y`.  Under the actual C/126 separation hypothesis,

```text
B_y = (disjoint union of the transported incident E_i^(y))
      disjoint union V_y,
|V_y| = Delta_y.
```

For arbitrary finite sets, if `c(w)` is the number of `B_y` containing `w`,
then

```text
|intersection_y A_y| = mu - sum_y |B_y|
                         + sum_w max(c(w)-1,0).
```

This proves (a).  Summing the displayed disjoint decomposition proves (b).
For the forest part, put

```text
U_Phi = union_(i incident to T) E_i union union_y V_y.
```

Every tree-edge missing set is in `U_Phi`, and the remaining closing-edge
sets contribute exactly

```text
L = |union_closing (g_iy E_i \ U_Phi)|.
```

Therefore

```text
|union_y B_y| = |U_Phi| + L
              = sum_(i incident) e_i + sum_y Delta_y
                - Ovl_Phi + L.
```

Using the ledger
`sum_i e_i + sum_{z in S} Delta_z = mu-1` gives Theorem 1(c), including the
nonincident credit `e_0`.  Equating this with (a),(b) gives (d).  Since `L`
is a union of the per-edge leak sets, `L <= sum l_iy`; expanding
`c_i = c_i^Phi + number_of_closing_occurrences_of_i` gives (e)--(g).

The result is valid even when distinct leak sets overlap: the exact identity
uses their union, while the sum is only a deliberately weaker lower-bound
estimate.  The target statement in `01-target-and-bridge.md` writes
`sum_i(c_i-1)e_i` without saying that the sum is over incident components.
That notation is ambiguous and is false if it includes nonincident `c_i=0`
terms.  Theorem 1(d)'s explicit `i in I`, together with `e_0` in (c), is the
correct repaired form.

### Independent finite-set check

`check_independent.py` computes all unions, intersections, multiplicities,
`U_Phi`, `Ovl_Phi`, `L`, and the per-edge leaks directly.  It tests (g) even
when closing edges are present, and includes explicit controls for an
`e_0` term, a single leak, repeated identical leaks, and overlapping defect
sets.  It reports:

```text
PASS: explicit controls and 29098 random separated ledger instances
```

The author checker also reproduced its finite output:
30,000 random trials (9,164 separated), 18,406 exhaustive four-cycle data,
and no failures of the identities it actually evaluates.  There is a
coverage bug in that checker, however: its line

```python
res['g'] = (len(closing) > 0) or len(capA) >= ...
```

makes `g` tautologically pass whenever a closing edge exists.  Hence the
receipt's `g: 0` is not evidence for (g) in the cyclic cases.  The direct
proof above and the independent checker repair this evidence gap; they do
not add geometric source information.

## The first bad bridge: LEAK

For an immersed two-component divisor, C/299 gives `Delta=0`, hence at a
mutual node

```text
|A_y| = mu-e_1-e_2 = 1.
```

With the forest `1-y_1-2` and `1-y_k` for the other mutual nodes,
`U_Phi=E_1 disjoint union E_2`, so every leak is contained in the one-sheet
set `R_1 intersection R_2 = A_(y_1)`.  Choosing each tree path in the actual
normal tube independently gives the conditional statement

```text
l_(2,y_k) = 0  iff  p_(y_k) lies on the retained component Gamma(p_1),
```

and consequently the packet's formula for `L` **for connectors minimizing
the leaks**.  This does not say that arbitrary pre-existing Zariski--van
Kampen connectors have the same property.  Nor does it prove that the local
groups based with the minimizing connectors jointly generate the actual
sheet action.  Those connector and P3 requirements are correctly left open.

No reviewed theorem in the packet bounds the component-incidence condition
for a Keller source.  Proposition 3 only says where an etale pullback may
intersect; it does not force the relevant retained components to meet at the
second source point.  The non-Keller Controls I/II are valid mutation
controls for this exact limitation: their retained pullback components meet
over a smooth target component at points on the finite ramification locus,
and `l=1`.  They are not Keller counterexamples.  W3's #14/#15 controls
also violate the source ledger, so they are not Keller counterexamples.

**First bad bridge:**

```text
actual Keller source  ==>  a source-controlled upper bound on l_(i,y)
                         (in particular l=0 on the residual).
```

No replacement proof is available.  The exact reopening input must use the
global vanishing of the finite ramification divisor (or an equivalent
source-end/monodromy theorem) and must preserve the same tube frame used by
the overlap identity and by P3.

## Proposition 3: PASS, scoped to Keller etaleness

For a Keller map, `J(F)` is a nonzero constant, so `F` is a local analytic
isomorphism at every source point.  Thus for distinct target components,

```text
(F^(-1)(C_i) . F^(-1)(C_j))_p = (C_i . C_j)_F(p),
```

and summing over source points gives the stated affine intersection formula.
Two distinct pullback components over one `C_i` can meet only over a target
point having at least two analytic branches of `C_i`; at such a point the
local intersection multiplicity is preserved.  In the immersed residual,
`n_z=0` at every intrinsic node of the balanced heavier component, so its
retained pullback is smooth and its components are disjoint in `A^2`.

The complex-oriented link-at-infinity equality is the standard affine
algebraic-curve intersection/linking identity, provided the curves are
distinct and have no common component.  It is an equality of affine
intersection number and linking number; it is not a bound on the linking
number from Euler data alone.

The Control I/II calculation isolates the exact use of the Jacobian: when
`J(F)` is nonconstant, distinct components can meet over a smooth target
component.  The packet keeps this as a mutation, not as source evidence.

## Lemma 4 and balanced closure: PASS, scoped

At any point `z` with at least two branches of `C_i`,

```text
2 e_i <= b_(i,z)e_i <= mu-Delta_z <= mu.
```

For an immersed component with no multibranch point, immersion makes it
smooth; its normalization is `A1`, so it would itself be an affine-line
component of the complete nonproper set.  The imported
`CHAU07-LINECOMP` statement is exactly that a Keller pair with an affine-line
component of its nonproper set must have a singular point, so it excludes
this case.  This use requires completeness of `D`, immersion, and the
`C_i^nu=A1` hypothesis; it does not exclude cuspidal/non-immersed
components.

For an immersed two-component nodal divisor, C/299 supplies `Delta=0`, so
`e_1+e_2=mu-1`.  The two capacity inequalities force

```text
{e_1,e_2} = {floor((mu-1)/2), ceil((mu-1)/2)},
n_z = mu-2e_i in {0,1,2}.
```

For `mu=5`, the only profiles surviving the purity and signed-subset-sum
filters are `(1),(2,1)` and its transpose, with one component of missing
degree 3.  Capacity would require an intrinsic multibranch point on that
component, but `2*3>5`; line-component exclusion therefore removes both.
The residual-profile script reproduces the finite partition counts through
`mu=10`.  That script is a combinatorial filter, not a source-to-profile
coverage theorem; the all-degree capacity conclusion is supplied by the
argument above.

The `mu=6` residual `(2,1),(1,1)` (and transpose) is correctly conditional
on the imported W5/Theorem-S bookkeeping.  The packet does not prove its
leak closure.

## Proposition 5 generic-line count: conditional PASS, minor repair

For a generic affine line `l: a u+b v=t` (with generic intercept in any fixed
direction), the restriction `F_l` is smooth because `dP wedge dQ` is a
nonzero constant.  The non-composition argument is valid: if
`aP+bQ=h(g)` and `a != 0`, then

```text
a J(P,Q) = J(aP+bQ,Q) = h'(g)J(g,Q),
```

so `h'(g)` is a unit; Stein then gives irreducibility of the generic fibre.
The packet omits the `a=0` case in this displayed calculation.  The exact
repair is to exchange `P` and `Q` and use
`J(P,bQ)=bJ(P,Q)` when `b != 0`.  This is a minor proof omission, not a
counterexample.

Over `l minus D`, properness gives a degree-`mu` etale cover.  A generic
finite intersection with `C_i` contributes `d_i=mu-e_i` retained affine
points.  Each missing prime over that point contributes one place of the
normalization of `F_l`, while its meridian cycle length is its local Kummer
degree; hence the number of such places is
`m_i=sum_Z f_Z` and `e_i-m_i=sum_Z f_Z(a_Z-1)`.  The Euler computation is
therefore

```text
chi(F_l) = mu - sum_i N_i e_i,
2 - 2g - sum_i N_i m_i - n_inf = chi(F_l).
```

Since `Q|F_l` (or `P|F_l` after swapping when needed) is nonconstant, the
projective normalization has at least one place over the target point at
infinity: `n_inf>=1`.  Rearranging gives (G) and the per-direction bound.

The proof is source-level and does not require the novelty of (G) to be
settled in Chau 1999; the packet correctly marks that priority question
unresolved.  Its `H_k=(x,xy^k-y)` mutations have a finite branch curve, so
the omitted correction is the total branch deficit.  Manually, for generic
`l`, the normalization is parametrized by `y`, has `k` poles over `l_infty`,
one missing place over `D`, and `deg(B)=k` simple branch intersections.  Thus
`2g+n_inf=k`, while the pure formula gives zero and the branch correction is
`k`, exactly as claimed.  The `(x,xy)` and triangular automorphism controls
also satisfy the displayed Keller/automorphism identity by direct
parametrization.

The local receipt checker `check_generic_line_count.py` was not runnable in
this checkout because the available Python has no `sympy`; its receipt is
therefore not an independently replayed computation here.  The exact
manual calculation above checks the advertised mutation mechanism, but not
the general source theorem by computation.

The line inequality only re-excludes the stated smooth-heavy `mu=5`
profiles and supplies a degree lower bound on the residual.  It gives no
bound on `L` and no P3 generation theorem.

## Dependencies, controls, and status separation

The exact local-source inputs C/31, C/126, C/284--285, C/287--288, C/299,
and C/300 are the scoped reviewed documents named by the packet.  The W3,
W4, and W5 packets remain author-scope inputs for the component-incidence
reading, signed-subset residual, and historical controls; importing them does
not promote those open source implications.  `CHAU07-LINECOMP` is the
quoted-checked literature statement in `docs/literature-statements.yaml`.
The packet's recorded dependency blob IDs match the files currently read.

The controls separate three different failures:

* ledger mutations invalidate the ledger-dependent form but preserve the
  ledger-free finite-set identity;
* non-tube connectors invalidate the retained-set transport/separation
  premise, so they are not counterexamples to Theorem 1;
* nonconstant-Jacobian polynomial controls realize pullback intersections
  over smooth target points, showing why etaleness is load-bearing;
* the W3 action controls fail the actual source ledger, so they test only the
  finite/topological suffix.

No control simultaneously realizes all Keller, complete-divisor, actual-source
and leak-closing hypotheses.  Computation, source applicability, and review
are therefore kept separate.

## Conditional suffix that survives

The following implications are safe at the explicitly stated scopes:

```text
C/126 separation + C/284 tube transport + source ledger
    => Theorem 1 exact overlap identity and leak accounting;

Keller etaleness + immersed target
    => Proposition 3 pullback-intersection structure;

immersed + complete D + A1 normalizations + CHAU07-LINECOMP
    => balanced-e_i capacity and the stated mu=5 removal;

chosen tube connectors with component-incidence membership
    => the corresponding leak value for those connectors.
```

None of these implies a source-controlled leak bound, simultaneous P3
generation in the minimizing frame, or unrestricted JC2.

## Required reopening condition

Reopen the overlap-credit route only with a source-faithful theorem proving
`l_(i,y)` is bounded by the unselected defect reserve (or proving the needed
component incidence) while keeping the same connector frame for all local
groups and retained sets.  A finite permutation check, the affine
intersection/linking identity, the generic-line inequality, or scalar Euler
data alone is insufficient.

