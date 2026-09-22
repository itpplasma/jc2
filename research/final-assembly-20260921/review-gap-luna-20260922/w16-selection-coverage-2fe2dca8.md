# W16 selection/coverage audit at `main@2fe2dca8`

22 September 2026. Scratch review by Luna. This is an additive note; the
earlier `w16-rl-entrance-gap.md` is unchanged. No authoritative file, graph
status, PLAN entry, commit, or remote ref is changed here.

## Verdict and frozen scope

**PASS-WITH-SCOPE for the automatic affine/​A1 part; FAIL WITH SCOPE for
class-wide W16 application.** The reviewed BGV/source inputs do supply a
connected affine partial open with reduced `A1` boundary for every selected
missing prime. They do **not** supply a prime whose ambient partial open is
smooth when the full finite normalization is singular. The W16 proof remains
valid once that smooth-selection predicate is supplied, and its arbitrary
residue-degree extension is genuine at that scope.

The first unsupported implication in the current assembly is therefore

```text
actual source cell  ->  some j with V_j := X union M_j smooth,
```

not `V_j -> M_j=A1`, not connectedness, and not `f_j=1`. For cells already
carrying `Y` smooth, the W16 source adapter has no remaining source-side gap;
the only W16/RL issue is the chart bidegree class.

Frozen inputs at the live checkout:

| input | Git blob |
|---|---|
| `PLAN.md` | `56ecb0915149da421d7a2766667885dafd798c1f` |
| `docs/proof-graph.yaml` | `e47d5bc95b2ba9e9d9aef7a4a480c8fb7e164118` |
| `research/final-assembly-20260921/06-coverage-refresh-20260922.md` | `86f5393c6c6949c649669cebe0a205bcbcf38f32` |
| W16 `02-proof.md` | `c2a2f44e0ef13b9f552980d4b1ff39bb35ad0958` |
| W16 independent review | `dda061806cd7b76e69682b3e6f1dd7413ddaa5c3` |
| BGV theorem dossier | `acc3674bdce721b40bf807d64652a43c1327c39b` |
| C/201 actual-source proof | `6b172e8fac3217a752b022708681d8a88e5a352f` |
| C/202 actual-source review | `e6c763738a67c59bb47d75887cf32fa24b9e2dea` |
| BGV import review in the one-prime reduction | `9137717cd8ff428bff3d9de1b8a032a1e022c0e5` |
| ADM singular-residue review | `8521db8179291c8331030dfc3a90548254b7f5f1` |

The BGV statements used below are Corollary 11.4(1),(2), Theorem 11.2(1),
(3.a),(3.c), and, only for the optional smoothness criteria, Corollary
11.8(1),(5),(7). The primary text was read in the W16 review and in the
earlier global-line review; the ADM review passes its uses of the quoted BGV
chart adapter at its recorded scope.

## 1. What the actual source supplies for every `M_j`

Let

```text
F=(P,Q): X=A2_C -> A2_C,
Y=Spec(A) -> A2_C,
X subset Y,
M=Y minus X = union_j M_j,
V_j=X union M_j.
```

The C/201--202 actual-source interface gives `Y` connected, affine, normal,
the literal open plane `X`, no isolated omitted points, and the complete
source boundary. Apply BGV Corollary 11.4 to this same embedding. Since a
connected component of the reduced complement is irreducible and isomorphic
to `A1`, two distinct missing primes cannot meet: if they met, their union
would be one connected, reducible component. Hence each `M_j` is itself a
connected complement component and

```text
M_j,red ~= A1_C,
V_j is open affine,
V_j is connected (it contains connected X),
V_j is normal (it is open in normal Y).
```

The word “reduced” here concerns the boundary component. The scheme-theoretic
polar fibre may still be `q_j M_j`, and the finite map may have arbitrary
normal ramification `a_j`; neither is being silently set to one.

This removes the old source-admission burdens

```text
E0: V_j affine,
E2: M_j is a reduced A1,
connectedness of V_j,
```

for every prime, including several-prime and reducible supports. The old
W14 derivation of `M_j=A1` from a smoothness hypothesis is not needed for
this classification. It also removes “some `M_j` is not `A1`” as a genuine
source cell, subject only to the coordinator accepting the quoted BGV
Corollary 11.4 import at this full actual-source scope.

For each such `V_j`, its boundary is irreducible, so BGV Theorem 11.2 applies
to `V_j` itself. The W16 review then supplies the same-carrier cyclic base
change, source-coordinate chart, polynomial target pullbacks, `n=q_j+a_j`,
and the literal RL ring inclusion whenever `V_j` is smooth. No residue-degree
one condition occurs in this implication.

## 2. What remains nonautomatic: smoothness of the selected partial open

Because `X=A2` is smooth,

```text
V_j is smooth  <=>  Sing(Y) intersection M_j is empty.
```

BGV Corollary 11.4(2) gives only

```text
|Sing(Y) intersection M_j| <= 1
```

for each `j`. It does not say that some `M_j` avoids `Sing(Y)`. Distinct
missing primes are disjoint, but singular points can in principle lie one on
each of several primes. The BGV plane problem itself leaves singularity of a
characteristic-zero normalization open; no global smoothness theorem may be
inserted here.

The following are sufficient smooth-selection criteria, with their scopes
kept separate:

1. If `Y` is smooth, every `V_j` qualifies.
2. If `a_j=1`, the generic point of `M_j` is in the etale locus. BGV
   Corollary 11.8(1),(5) then makes `V_j` regular, so this is a selected
   smooth partial open even when the full `Y` is not known smooth.
3. If `a_j=2`, the reviewed ADM B2--B3 chart admission gives `g_j<=a_j-1`,
   hence `g_j=1`; the selected `V_j` is smooth. This is a reviewed local
   criterion, conditional on the quoted BGV chart adapter.
4. If the target image component `C_i=pi(M_j)` is a smooth `A1`, BGV
   Corollary 11.8(7) gives regularity along a ramified `M_j`; combine this
   with item 2 for an unramified prime. “A1-normalized” alone is not enough:
   a nodal or cuspidal image is not a smooth `A1`.
5. If all target components are immersed, the independently reviewed
   `C_20260921_IMMERSED_SOURCE_EXTENSION` gives smooth `Y`, so item 1
   applies to every prime.
6. More generally, the explicit selection predicate
   `exists j: M_j intersection Sing(Y)=emptyset` is sufficient. For example,
   a verified bound `|Sing(Y)| < number_of_missing_primes` would imply it,
   because the missing primes are disjoint. No such bound is currently
   available for arbitrary singular `Y`.

For the higher-residue row specifically, ADM Theorem A says `f_j>=2`
forces `a_j>=2`; thus the useful automatic subcase there is an index-two
prime (which ADM B2--B3 makes smooth), a globally smooth `Y`, or another
explicit selection criterion. The statement that W16 accepts arbitrary `f_j`
does not assert that every residue-degree profile has such a prime.

The converse is not being claimed for items 2--4 outside their stated BGV
hypotheses. In particular, `f_j>=2` is not a failure of W16: the W16
different calculation is separable over `C` and accepts arbitrary residue
degree. Residue degree one is used only to make the boundary map a
normalization parametrization.

## 3. R1--R7 after the W16 admission

The table distinguishes a whole live row from the smooth subcell inside it.
“Degree-only” means that W16/RL has no remaining source-admission predicate
for that subcell; it does **not** mean that the chart degrees are excluded.

| current row | automatic W16 selection? | exact remaining gap |
|---|---|---|
| **R1:** one prime, `Y` smooth, `f=1`, coprime `I>=2` | **Yes.** `Y` smooth supplies the only formerly missing E1; BGV supplies connected affine reduced `A1` boundary. | **Degree-only** for the chart route. The Stein cap entrance remains a separate R1 producer, but is not needed by W16. |
| **R2:** two primes, `Y` smooth, both `f_j=1` | **Yes**, for either prime. | **Degree-only** for the per-prime chart route; no simultaneous cap is needed for this route. |
| **R3:** `hM>=3` | **Only its `Y`-smooth (or otherwise selected-smooth) subcell.** The count of primes does not select a smooth one. | Smooth subcell: degree-only. Singular subcell: selection/smoothness producer still needed; no simultaneous chart theorem is needed once one prime is smooth. |
| **R4:** some `f_j>=2` | **Yes** if `Y` is smooth, if a selected `a_j=1`/`a_j=2` prime is available, or under another item 4/6 criterion. | Smooth-selected subcell: degree-only, at arbitrary `f_j`. The general higher-residue row still contains S1/S2 source-admission residuals. |
| **R5:** `Y` singular or “some `M_j` not `A1`” | The non-`A1` alternative is **not a live cell** under BGV 11.4(1). For singular `Y`, only a prime avoiding `Sing(Y)` qualifies. | If such a prime is selected: degree-only. If every missing prime carries a singular point, W16 is unavailable and S2/singular-normalizer work remains. |
| **R6:** special/nonprimitive infinity | Special infinity is irrelevant to E0--E4. Every smooth `Y` or selected-smooth prime enters W16. | Smooth-selected subcell: degree-only; otherwise the special-infinity source/cap and original-source relation remain. The reviewed `I=1` nonprimitive reduction that already gives smooth `Y` therefore has a chart route, but no degree coverage yet. |
| **R7:** intersecting reducible/nongraph unions | Per-prime W16 needs no simultaneous union/core construction. The all-immersed subfamily has smooth `Y` by the reviewed immersed extension; arbitrary singular unions still need selection. | All-immersed or selected-smooth subcell: degree-only. The full R7 row remains open because no theorem supplies a smooth selected prime for every singular reducible source, and the chart degree residual is itself open. |

Thus the current final-assembly statement that the chart entrance requires
`E0` and `E2` as source hypotheses is too conservative after the reviewed
BGV/ADM inputs, while its warning about `E1`/selection is correct. The
current graph’s W16 boundary is intentionally not changed by this scratch
note; this is a proposed reconciliation for the coordinator.

## 4. Exact repair theorem for the coverage ledger

The reusable source adapter should be recorded as the following conditional
lemma, not as a universal smoothness assertion.

> **Selected-prime W16 adapter.** Let an actual plane Keller source satisfy
> C/201--202, and let `M_j` be any missing prime. Then `V_j=X union M_j` is
> connected affine normal and `M_j,red ~= A1`. If, in addition,
> `Sing(Y) intersection M_j=emptyset` (in particular if `Y` is smooth, or
> one of the reviewed BGV/ADM smoothness criteria applies), then the W16
> theorem applies to `V_j` for arbitrary residue degree `f_j`, producing the
> same-source polynomial chart and RL inclusion.

Proof: the first sentence is C/201--202 plus BGV Corollary 11.4(1),(2); the
smoothness condition and smoothness of `X` give the second; W16 then applies
exactly as independently reviewed. No simultaneous cap, rewhiskering,
replacement source, or degree-one boundary map is used.

The missing universal producer is now sharply stated:

```text
for every residual source class, either select j with
Sing(Y) intersection M_j = emptyset,
or prove a singular-chart W16/RL theorem that consumes S2.
```

The first alternative is not automatic for multiple primes or reducible
support. The second is not supplied by the current W16 theorem; ADM B0--B5
are admission/filter statements, not a singular affine Stein replacement.

## 5. Degree coverage and hostile controls

Even on a selected smooth `V_j`, W16 supplies only positive chart degrees

```text
(a_j^chart,b_j^chart)=(deg_y P,deg_y Q)
```

in the selected source frame. It does not prove that these degrees are
coprime, prime-related, dividing, affine-deformation, or constant-leading.
The reviewed algebra excludes the recorded classes, but nondividing
composite-gcd classes and the remaining leading-coefficient classes remain.
The birational or residue-one boundary map does not repair this: the reviewed
control `(c^2,c^4+c)` has a birational-looking boundary while its displayed
degrees are not coprime.

Hostile controls against overclaiming this note are:

* `M_j=A1` does not imply that the ambient `V_j` is smooth.
* `f_j=1` does not imply coprime chart degrees.
* A finite permutation action or a componentwise chart does not produce the
  simultaneous cap/core used by the Stein or nongraph consumers.
* A singular prime cannot be repaired by replacing `V_j` with its cyclic
  cover: that changes the carrier and is precisely outside the W16 theorem.
* The fact that each `M_j` has at most one singular point does not imply an
  admissible prime exists when several primes are present.

## Final audit record

```text
VERDICT: PASS-WITH-SCOPE for affine/A1 automatic supply;
         FAIL WITH SCOPE for universal W16 source application
REVIEWED SCOPE: actual C/201--202 source + BGV 11.2/11.4/11.8 imports
FIRST BAD BRIDGE: residual source cell -> existence of a smooth selected M_j
                  (only for rows not already carrying Y smooth or a stated
                  smooth-selection criterion)
CONDITIONAL SUFFIX: selected smooth V_j -> W16 chart at arbitrary residue f
                    -> literal RL ring inclusion
NON-CLAIMS: no universal selection theorem, no singular-chart Stein
            replacement, no chart-degree coverage, no JC2 closure
REOPENING CONDITION: a reviewed bound/selection theorem for Sing(Y) on the
                     missing primes, or a reviewed singular W16 adapter
```

No authoritative status is promoted by this scratch audit. The parent
W16/RL node remains open on degree coverage, and the final assembly remains
open on G0 and the R1--R7 producers outside the explicitly smooth-selected
subcells.
