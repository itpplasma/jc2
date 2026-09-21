# Independent audit: node-free complete-divisor exclusion

Date: 21 September 2026.  This is a review-only artifact.  I did not edit
the candidate, `PLAN.md`, the proof graph, the route ledger, or any other
authoritative file.

## Freeze and exact scope

The audit was frozen at `main@694ae756d04457bb92500c478fb4c35dc8f65fe1`
(`origin/main` agreed at refresh).  The candidate is
`source-equality-04b870fa-astra/node-free-exclusion.md`, Git blob
`477c1dc34ecbdbf5dc4078cb9a020c13ca451f91`, SHA-256
`44121edffac84f0a5ce18981e91e928cff39db8ca89bc83ebcd1585ae17e0085`.
The candidate file is unchanged after its author commit
`b3f992b0712cd96ae4975be9eb84bb0e7136cfba`.

The audited claim is only:

> A nonempty complete irreducible nonproper divisor of an actual polynomial
> Keller map cannot have normalization `A1` and be unibranch at every finite
> point.

Thus the node-free `N=0` specialization is included.  The review does not
promote the parent `I<=1` composition, the `N>=1` equality argument, any
reducible divisor, or unrestricted JC2.

The exact source dependencies read at this revision were:

| input | Git blob | SHA-256 |
|---|---|---|
| `C/31-local-retention-and-source-euler.md` | `63a86c532c783ea0722164d5e3111b27cf0403f5` | `426f1de9af3536a9cdb5ea81b90515ef72b4646d1503dcea19cd3b425bc6e5f0` |
| `C/201-actual-keller-source-interface.md` | `6b172e8fac3217a752b022708681d8a88e5a352f` | `1894446186b2eb2de07599a12f03140c36812f53e221f84ab314a8a125e409be` |
| `C/202-luna-review-actual-keller-source.md` | `e6c763738a67c59bb47d75887cf32fa24b9e2dea` | `ae6dd997fc7d5bbb31089c180ebe8ea44fa075c15ccb6de70f799d93dafb7236` |
| `C/287-intersecting-union-source-core-budget.md` | `0cdd83ccdd375743d361b5ec4d14ff4182b9513d` | `ec5748361dc1cc66558ca64043289bf564d46aa13a6c20b2f1565b91b468652f` |
| `C/288-luna-review-intersecting-union-source-core-budget.md` | `db6f86eafde5aef79f1e3ad05f3a415339578f3e` | `f4c1140baaa8bc2fdb2399a28952ac213934b7706a53c75d4dc14321559105a7` |
| `R1-TUBE/review-source-index-663c97d4/review.md` | `72afc79a8156e14bacf812cb9314b1f71faa94a1` | `0418272bd6c603598b177519b265059812ad60e49dba023f7a03cd5d669216a1` |

The source-index review is used only at its stated Sections 1--4,
PASS-WITH-SCOPE boundary: actual finite normalization/open source, full
boundary/no-isolated-omission hypotheses, one connector frame, and the
original-source Euler identity.  The candidate does not use the unreviewed
R1 equality, local-normalizer, or global-line-reduction packets.

The external classical input was checked against K. Palka,
*A new proof of the theorems of Lin-Zaidenberg and Abhyankar-Moh-Suzuki*,
arXiv:1405.5391v2, Theorem A, p. 1 (9 February 2015),
<https://arxiv.org/pdf/1405.5391v2>.  Palka states, for an irreducible
complex algebraic curve in `C^2`, that topological contractibility implies
an algebraic coordinate system in which the equation is `x^n=y^m` with
coprime `n>m>0`.  The smooth `m=1` case is explicitly included and is the
Abhyankar--Moh--Suzuki part.  No converse or unmarked classification is
imported.

## Verdict

**VERDICT: PASS-WITH-SCOPE.**  The node-free exclusion is a valid composition
of the imported Lin--Zaidenberg/Abhyankar--Moh--Suzuki theorem with the
reviewed actual-source Euler interface and a direct weighted-cone
fundamental-group argument.  No unsupported load-bearing bridge remains in
the stated claim once the exact actual-source hypotheses above are retained.
The verdict is not a promotion of the parent `I<=1` node, whose other
dependencies remain open.

## Reconstruction in dependency order

### 1. Normalization and topology

For an irreducible affine curve over `C`, the fibre of its finite
normalization over a closed point is the set of analytic branches at that
point.  Therefore finite normalization `A1 -> C` plus one branch at every
finite point makes the normalization map bijective on complex points.  A
finite algebraic map is proper in the analytic topology; the affine target is
locally compact Hausdorff.  A proper continuous bijection to this target is a
homeomorphism.  Hence `C` is homeomorphic to `A1(C)` and is topologically
contractible.

This is the exact place where a node would invalidate the argument: two
normalization points over one target point destroy bijectivity.  No claim is
made that an arbitrary `A1` normalization is a homeomorphism.

### 2. Classical target reduction and source preservation

Palka's Theorem A applies because the curve is irreducible, affine-plane,
and topologically contractible.  It yields a polynomial target automorphism
`Phi` with

    C0 = {U^n = V^m},   n>m>0,   gcd(n,m)=1.

For `F0=Phi o F`, the Jacobian remains a nonzero constant.  Moreover

    C[Phi_1(P,Q),Phi_2(P,Q)] = C[P,Q]

because both `Phi` and `Phi^{-1}` are polynomial.  Thus the literal target
subring, function-field degree, actual finite normalization, source open,
and complete nonproper locus are merely renamed, not replaced by a model
cover.  This direction of coordinate transport is lawful.

The displayed monomial curve is smooth for `m=1`; for `m>1` its only affine
singular point is `(0,0)`, and coprimality makes that point unibranch.  This
classification is an elementary derivative/normalization check, not an
extra imported theorem.

### 3. The source-Euler calculation

Mark `a=(0,0)`.  If `d` is the generic retained degree and
`e=mu-d`, completeness gives `e>0`.  The reviewed source identity permits
all finite singular points plus selected smooth points.  In the present
monomial model there is only `a` to mark; when `m=1`, adding the smooth point
`a` has defect zero by the reviewed C31/C288 smooth-point statement.  With
one analytic branch at `a`,

    Delta_a = mu - e - n_a,
    mu-1 = e + Delta_a.

Eliminating `Delta_a` gives `n_a=1`.  This is also directly checked by Euler
additivity: `C0\{a}` is `C*`, so has Euler characteristic zero, and the
stratification `C^2=(C^2\C0) disjoint-union (C0\{a}) disjoint-union {a}`
gives `chi(C^2\C0)=0`; the actual-source cover identity then leaves the
single fibre contribution equal to `chi(A2)=1`.  This calculation uses the
actual retained-fibre interface, not an abstract permutation action.

The unique point `x_a` above `a` is an etale point of the Keller source.
The inverse function theorem therefore supplies a genuine inverse section on
a sufficiently small Euclidean target neighborhood.  Restricted off `C0`,
this is a sheet fixed by the local complement group.

### 4. Weighted cone gives the global group in the same frame

On `C^2` use the positive real action

    s.(U,V)=(s^m U,s^n V)

and

    rho(U,V)=|U|^(2/m)+|V|^(2/n).

The action preserves `C0` and `rho(s.z)=s^2 rho(z)`.  The map

    (0,infinity) x L -> C^2\{0},
    (r,z) -> sqrt(r).z,
    L={rho=1},

is a homeomorphism with inverse `(rho(w),rho(w)^(-1/2).w)`.  Since the
origin lies on `C0`, restriction gives product decompositions

    C^2\C0 ~= (0,infinity) x (L\C0),
    {rho<epsilon}\C0 ~= (0,epsilon) x (L\C0).

Thus the inclusion of the weighted neighborhood complement into the global
complement is a homotopy equivalence (in particular, its `pi_1` maps
surjectively).  Taking `epsilon` small enough places the whole weighted
neighborhood inside the inverse-section neighborhood.  The section's sheet
is consequently fixed by the image of the local group, hence by the entire
global complement group.  The argument transports one base point and one
sheet frame; it does not independently rewhisker local generators.

The complement cover is connected because
`A2\F0^{-1}(C0)` is a nonempty Zariski open subset of the irreducible affine
plane.  By the reviewed actual-source interface, it is the connected finite
etale complement cover of degree `mu`, so its monodromy is transitive.  A
transitive finite action with a fixed sheet has degree one.

Finally the inverse section over nearby smooth points gives `d>=1`, while
completeness gives `e>0`; therefore `mu=d+e>=2`.  This contradicts the
degree-one consequence.

## Classical and source-applicability checks

* Palka's theorem has exactly the needed direction and hypotheses.  It is a
  statement about irreducible curves in the affine plane, not a theorem about
  complements, covers, or arbitrary normalizations.  The candidate uses it
  only after proving topological contractibility and preserves the source by
  a literal target automorphism.
* The source identity is not being inferred from `C0`'s abstract topology.
  It is consumed under C31/C126/C201--202 and C287--288's actual finite
  normalization, retained-label, no-isolated-omission and complete-divisor
  hypotheses.  Smooth-point marking is explicitly allowed by C288.
* The weighted scaling is topological, so differentiability of `rho` is not
  needed.  The weighted neighborhood is contained in an ordinary small
  neighborhood, while its product decomposition supplies the needed
  global-to-local `pi_1` surjection.
* The nonproper locus must be the complete irreducible support.  A component
  inside a reducible divisor, a selected proper subcurve, or a disconnected
  abstract cover is outside the result.

## First bad bridge

**None in the reviewed claim.**  The only qualifications are the explicit
actual-source interface and the imported classical theorem.  The candidate's
warning that the argument does not apply to nodal, reducible, or partial
supports is correct.

## Conditional suffix that survives

The entire exclusion survives as a reusable node-free adapter for any
consumer that supplies the exact complete irreducible actual-Keller source
interface and the finite-normalization `A1`/everywhere-unibranch hypotheses.
It discharges the `N=0` branch of the one-bad target, but it does not supply
the marked cap, the `N>=1` equality reduction, same-tube generation for
nodal curves, or universal H_A/JC2 coverage.

## Unnecessary dependencies and exact reopening condition

The candidate's references to `local-normalizer.md`,
`global-line-reduction.md`, finite action checker controls, coprime
coordinate-degree frames, and node inequalities are not used.  They should
not become hidden dependencies of the consumer.

Reopen if a consumer drops irreducibility, completeness of the nonproper
support, the actual finite complement cover, the no-isolated-omission/source
interface, or the everywhere-unibranch condition; or if it treats the
weighted local product as a statement about an arbitrary curve rather than
the transported monomial target.
