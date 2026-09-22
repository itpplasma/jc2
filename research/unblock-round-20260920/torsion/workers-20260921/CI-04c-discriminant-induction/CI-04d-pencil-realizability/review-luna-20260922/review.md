# Fresh Luna audit of CI-04d

22 September 2026. This is an independent proof audit only. It edits no
author file, `PLAN.md`, graph, ledger, or prior review, and it makes no
commit, push, promotion, full-gate, or Lean claim.

## Frozen candidate

The requested author input is frozen at base
`3f060a81a4eadb91e20a4116449de1c3ff110eb4`. The two additions, in order,
are `02-result.md` and `check_class_reconstruction.py`; their concatenated
addition-patch SHA256 is

```text
c7506a8e986335cd793c469575f65371a104f967536c353b8587fd19b6f17437
```

The individual file SHA256 values are

```text
e0e19df9cbcf5f7b2a661dde9ecf5ff7bc9146d301f19a23524eab13cea650d5  02-result.md
f1db26218b3ece65c00408004d763989ced6458641f41a1d37584dfc33abb238  check_class_reconstruction.py
```

The additions were concurrently integrated at
`0d648fc0e5c2463ccdde657ef406d56967ed2191`, whose parent is the requested
base. The review uses the four-file CI-04c boundary certificate and its
independent review only as frozen input; it does not import either author
checker.

## Verdict

**VERDICT: PASS at the stated reduction scope.** The degree-99 plane-class
calculation, the two contractions, the essential-point count, the common
nef divisor, the Riemann--Roch lower bound, and the zero-multiplicity
pullback argument all check out. The author packet correctly stops before
proving that either desired pencil has a section avoiding all polar
components.

### Reviewed scope

The audit covers the pullback from the 140-vertex boundary to the 141-blowup
plane model, the degree-99 multiplicity vectors, `T0`, the count of relevant
marked points, invariance under omitted zero-multiplicity blowups, and the
section-to-polynomial-pencil equivalence. It also checks positive, negative,
and mutation controls.

### First bad bridge

There is no bad bridge in the claimed reduction. The first unresolved
implication is exactly the one identified by the author:

```text
the 47-slot marked essential cluster
    => a section of F_P (and F_Q) avoiding every polar component.
```

Neither `h^0(T0)>=11` nor `h^0(F_P)>=2` proves this. Once such sections are
actually supplied for both classes, the pencil argument is valid; the
constant-Jacobian condition remains a separate later bridge.

## Independent exact reconstruction

The fresh checker is
`review-luna-20260922/independent_oracle.py`. It reconstructs the 141
boundary blowups while retaining `v1` and `v9`, expands strict components in
the diagonal basis `H,E_j^*`, enters the two boundary coefficient tables,
and performs all pairings over integers. It imports neither the author
continuation nor the previous review oracle.

Command:

```text
python3 -m py_compile research/unblock-round-20260920/torsion/\
workers-20260921/CI-04c-discriminant-induction/CI-04d-pencil-realizability/\
review-luna-20260922/independent_oracle.py
python3 research/unblock-round-20260920/torsion/workers-20260921/CI-04c-discriminant-induction/CI-04d-pencil-realizability/review-luna-20260922/independent_oracle.py
```

Both commands exited zero and the final run printed `FAILS 0 []`. Its SHA256
is `19d856dccae737cc2ce6b78a385d51057d5e20ec67375686dbfdbc8841ff396f`.

## Pullback through the two contractions

Before contracting, the retained chain is

```text
v2 -- v1 -- v9 -- v10,
v1^2=-1, v9^2=-2.
```

For either boundary class, the coefficients on `v2,v10` are `27,45`. If
the pullback coefficients on `v1,v9` are `u,v`, orthogonality to the two
contracted curves gives

```text
-u + v + 27 = 0,
 u - 2v + 45 = 0.
```

The independent reconstruction obtains `u=99`, `v=72` for both classes.
The strict-component expansion agrees with the plane-basis multiplicity
formula

```text
F = 99 H - sum_j beta_j E_j^*.
```

For both `F_P` and `F_Q`, there are 37 positive multiplicities, with

```text
sum beta_j = 309,       sum beta_j^2 = 9801 = 99^2,
F_P^2=F_Q^2=0,         K.F_P=K.F_Q=12,
F_P.F_Q=16.
```

The common old multiplicities are
`72,24,24,24,8,8,8,27,27,27,18,9,9` at
`v2,v3,v4,v5,v6,v7,v8,v9,v10,v11,v12,v13,v14`, and one at each `a_i`.
The P class adds one at each `p_i1,p_i2`; the Q class adds one at each
`q_i1,q_i2`.

The blowup ledger is a valid smooth-boundary template once its 47 smooth
centres are chosen with the stated noncollision conditions: every listed
smooth or node operation is legal, and the two indicated `-1` contractions
are contractions to smooth points preserving the retained affine plane.
The retained model also makes the descent transparent: both classes, and
their common maximum, are orthogonal to `v1` and `v9`, so they are pullbacks
through the two contractions. Proper birational pushforward gives the same
section spaces after descent. This is numerical/smooth-SNC realizability of
the compactification template, not a simultaneous realization by two
polynomial pencils.

## The common divisor and Riemann--Roch

Let `T0` be the common pre-tail boundary divisor. In the plane basis, the
full common class is the coefficientwise maximum of the two strict boundary
tables. Its pullback through the tail blowups has zero point multiplicity at
all tail centres, so it is the pullback of `T0`. The independent checks give

```text
T0^2=16,       K.T0=-4,
T0.F_P=T0.F_Q=16,
T0.C = 1 at each a_i, 9 at v14, and 0 at every other pre-tail boundary component.
```

Thus `T0` is effective and nef. The boundary rows establish nonnegative
intersection on every boundary component. Any irreducible curve not in the
boundary has nonnegative local intersection with the effective boundary
support, so it also has nonnegative intersection with `T0`.

The surface is rational, hence `chi(O)=1`. Riemann--Roch gives

```text
chi(O(T0)) = 1 + (T0^2-K.T0)/2 = 11.
```

Moreover `(K-T0).T0=-20`. If `K-T0` were effective, nefness of `T0` would
make this intersection nonnegative. Therefore `h^2(T0)=0` by Serre duality,
and

```text
h^0(T0)=11+h^1(T0) >= 11.
```

This is a genuine section-space lower bound for every allowed choice of the
smooth centres. It is not a claim that either tail-constrained class has a
moving section.

The sixteen tail conditions are checked directly in the total-transform
basis:

```text
F_P = pi^*T0 - sum_i(E_p_i1^*+E_p_i2^*),
F_Q = pi^*T0 - sum_i(E_q_i1^*+E_q_i2^*).
```

The nominal degree-99 vector space has `5050` coefficients and each pencil
has `5055` scalar conditions. The common class has virtual dimension `11`.
These row counts do not determine the rank of the conditions.

## Essential and omitted blowup points

The union of positive point multiplicities is predecessor-closed. It has

```text
53 essential blowups = 47 smooth-centre slots + 6 prescribed node centres;
141 total blowups = 53 essential + 88 zero-multiplicity blowups;
102 smooth slots in the full ledger.
```

The seven initial smooth slots, eight `a_i` slots, sixteen first tail slots,
and sixteen second tail slots account for all 47. The six node centres are
`v4,v5,v7,v8,v13,v14`. This is a count of marked choices before coordinate
quotients, not a claim of 47 intrinsic moduli.

The 88 other blowups are genuine pullbacks for both line bundles. For a
proper birational blowup `pi:X'->X` of smooth surfaces,

```text
H^0(X,L) = H^0(X',pi^*L)
```

for every line bundle `L`; this follows from `pi_*O_{X'}=O_X` and the
projection formula. Because the essential cluster is predecessor-closed,
none of the omitted centres is an ancestor of a positive condition. Thus
omitting those 88 centres preserves both section spaces. The unspecified 47
smooth choices remain relevant and are not silently quotiented out.

## Polynomial pencil equivalence

The plane form `Z^99` vanishes to order at least every listed multiplicity.
After imposing the total-transform conditions, its strict boundary divisor
has exactly the coefficient table `F_P` (or `F_Q`); the recurrence

```text
beta_j = sum(parent coefficients) - coefficient at j
```

is precisely the strict-transform calculation. Hence it supplies the
canonical boundary section `s_infinity` with divisor `F_P` in the P space,
and analogously for Q.

If a section `s` of `O(F_P)` avoids every irreducible component of `F_P`,
then `div(s)` and `F_P` have no common component. Since `F_P^2=0`, their
intersection number is a sum of nonnegative local intersections with total
zero, so the two divisors are disjoint. The pair
`<s_infinity,s>` is base-point free, and `s/s_infinity` is regular on the
retained affine `A^2`, with exact polar divisor `F_P`; it is therefore a
polynomial. The converse is the same divisor calculation for a polynomial
whose exact pole divisor is `F_P`.

Thus the section-avoidance condition is equivalent to the desired polynomial
pencil for each class. Merely having two sections, or a dimension bound,
does not establish it because all sections could share a fixed polar
component.

If both pencils were realized on the same surface, `F_P.F_Q=16>0` forces
the product map to be generically finite of degree 16. This still gives no
Keller map: one must separately prove

```text
P_x Q_y-P_y Q_x = kappa in C^*.
```

The boundary ramification vector does not imply this polynomial identity or
exclude interior critical curves.

## Controls

The independent checker includes four controls:

* A one-point line-pencil class `H-E` has square zero and canonical degree
  `-2`, and a marked centre is distinguished from a wrong smooth centre by
  the leading form.
* Altering the restored `v9` coefficient breaks orthogonality to the
  contracted curve.
* Omitting one tail condition changes the square from zero.
* Treating the node `v4` as a smooth centre changes the strict class.

The author checker was also run as a consistency check, not as independent
evidence. It exited zero with `FAILS 0 []`; its input hash matched the
previously reviewed CI-04c oracle. No repository gate or Lean run was made.

## Earlier complement-oracle failure

The earlier CI-04c complement run is not a mathematical counterexample. Its
first failure was an implementation error: the complement Gram routine passed
name-keyed sparse vectors to an integer-indexed conversion and raised a
`KeyError` before evaluating the complement. Its controls also incorrectly
required the generic `mu=1` control to have the fixture-specific signs
`det=-1` and positive discriminant. Dense basis conversion and separation of
the generic identities

```text
|det(M)|=1,       disc(L0)=-det(M) mu^2
```

from the fixture-specific `det=-1`, `disc=+mu^2` assertions repair that
oracle. The corrected main fixture and controls pass, while the `mu=3`
negative control has exactly its intended failures. This bookkeeping repair
does not provide any extra geometric realization for CI-04d.

## Conditional suffix and non-claims

The reduction supplies a valid degree-99 section problem and proves
`h^0(T0)>=11`, but it does not choose the 47 smooth centres, compute the
rank or fixed components of either actual tail system, or produce a section
avoiding the polar divisor. It therefore proves neither polynomial-pencil
realizability nor a source counterexample. Even simultaneous pencils would
only give a degree-16 map until the constant-Jacobian identity is proved.

```text
REOPENING CONDITION: provide one exact marked essential cluster (with all
infinitely-near charts), or prove a parameter-space theorem guaranteeing a
section outside every polar component for both classes. Then audit the
Jacobian equation separately.
```

## Output format

```text
VERDICT: PASS
REVIEWED SCOPE: degree-99 pullbacks, T0 nef/RR, essential-point count,
                 omitted zero-multiplicity blowups, and pencil equivalence
FIRST BAD BRIDGE: none in the reduction; section avoidance remains open
EVIDENCE: independent exact checker, controls, and divisor/RR reconstruction
REPLACEMENT ARGUMENT: none
CONDITIONAL SUFFIX THAT SURVIVES: section-space decision problem and degree-16
                                   product-map consequence
UNNECESSARY DEPENDENCIES: none beyond the frozen CI-04c boundary table
NON-CLAIMS: no pencil, polynomial pair, Keller map, or Jacobian conclusion
REOPENING CONDITION: marked-cluster realization or a uniform avoidance theorem
```
