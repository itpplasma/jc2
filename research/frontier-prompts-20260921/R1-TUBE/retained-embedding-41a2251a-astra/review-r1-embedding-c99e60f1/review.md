# Independent audit — retained affine embedding

Date: 2026-09-21. Reviewer: `/root/r1_embedding_review`.

## Frozen input

The audit was performed at `HEAD=c99e60f18ea8e7e9fb90b221d40cf13efe7378b3`
(parent `34fb20c1fe45e16f37ffd8afcf703331938dc2d9`).  The author packet is
the committed tree from `26e0a40ff0e277108947108da0181d5416db1f14`; the
review did not modify it.  SHA-256 hashes at the audit head are:

* `proof.md`: `19962f5e07ac849390aefac5c8e490cc25f8f4ebc130fc9108b4418e20f19fee`;
* `controls.md`: `c554374854a182b1edc0b145bfa31b9005732bef176f83619f313d4ebcba6cea`;
* `check_controls.py`: `6d49d84bcb419575a40da1cbb3e7afff36f6dfdca01b22f0c4fad1495cb3f1cd`;
* `handoff.md`: `8b5aa0297582dcfc646094adcca9f907bcfdf482b23c0dc59a2de0988a4c06fd`.

The declared parent hashes were rechecked.  In particular,
`retained-cover.md` has SHA-256
`26b1530ee4702df36d6b5280886db41a1ff04e829d14018d556b22fab0a33011`, its
existing Luna review has SHA-256
`37bf5de00bb8e4ca31a00c6df373e487965e01e945417039bf9c08f69a1de004`, and
`global-control.md` has SHA-256
`d5e446916d148946b4ba63d59304f8b06c939623443e12210bc58c40bbac5acc`.
Those parent results are used only at their stated conditional scope.

The shared checkout had unrelated pre-existing modifications in
`scripts/README.md`, `scripts/gate.py`,
`research/unblock-round-20260920/torsion/workers-20260921/R1-straight-arm/fga_replay.g`,
and the untracked common-prefix JSON; none was touched.

## Verdict

**VERDICT: PASS (scoped necessary-condition result).**

No invalid load-bearing bridge was found in Lemma 1, Theorem 2, the contact
pullback, or the affine adjunction calculation, after making the affine
divisor interpretation explicit.  The result is conditional on the reviewed
retained-cover local germs and on the source hypotheses in the packet.  It is
not a universal exclusion and does not produce an actual Keller source.

## 1. Lemma 1: closure of an affine line

Let `Z` be the reduced closure of `L` in the component of the affine `Y`
containing `X`.  Since `Y` is affine, `Z` is an affine integral curve, and
its normalization `Z^nu -> Z` is finite.  Because `X` is open and `L` is
closed in `X`, `Z intersect X=L`; at every point of this open set `Z` is the
smooth normal line.  Thus the finite normalization is an isomorphism over
`L=A1`.

The function field is `C(t)`, so the smooth projective completion of `Z^nu`
is `P1`.  The embedded open `A1` already omits exactly one point of `P1`.
Since `Z^nu` is affine and contains this `A1`, it is either `A1` or `P1`,
and the latter is impossible.  Hence `Z^nu=L`; finite surjectivity of the
normalization then gives `Z=L`.  This proves that `L` is closed in `Y`.

The source application has the stronger hypotheses actually needed here:
`Y` is smooth integral affine and the line is a source-coordinate level
line.  The non-affine control in `controls.md` is valid: in
`A1_x x P1_y`, the open `A1_x x A1_y` has missing fibre at infinity and the
function `x` is nonconstant on it.

## 2. Theorem 2: extension and constant boundary value

Let `ell` be a source coordinate.  Its restriction to `X` is a polynomial
coordinate, so every level set `L_c` is an embedded closed `A1`.  Lemma 1
places its closure in `Y` back inside `X`.

Regard `ell` as a rational element of the function field of normal `Y`.
It has no possible pole away from the single boundary prime `M`.

* If `v_M(ell)=-d<0`, the only codimension-one zero in `X` is the reduced
  line `L_0`, and Lemma 1 makes its closure disjoint from `M`.  Therefore
  `div_Y(ell)=L_0-dM`.  On the open neighbourhood of `M` disjoint from
  `L_0`, `1/ell` is regular and has divisor `dM`, so `[ell:1]` extends over
  `M` with value infinity.

* If `v_M(ell)>=0`, normality/Krull intersection makes `ell` regular on all
  affine `Y`.  If its restriction to irreducible `M` were nonconstant, choose
  an attained value `c` for which `ell-c` is not identically zero on `M`.
  The zero divisor of `ell-c` then has no `M` component and its only possible
  codimension-one component is the level line `L_c`, which is disjoint from
  `M`.  A zero at a point of `M` would contain a height-one prime over
  `(ell-c)` inside that maximal ideal (principal ideal theorem), contradicting
  this support statement.  Thus `ell|_M=c` is constant.  At the generic point
  of `M`, `ell-c` lies in the prime ideal, so `d=v_M(ell-c)>0`, and
  `div_Y(ell-c)=L_c+dM`.

These two cases give the morphism to `P1` and, at every smooth point of `M`,
the local expression `z_ell=u^d times a unit`.  The no-isolated-zero step is
therefore sound; its needed commutative-algebra justification is the
height-one prime argument above, not an unproved set-theoretic assertion.

If both original coordinates were regular on `Y`, then
`O(Y) subset O(X)=C[x,y]` would contain `x` and `y`, hence would equal
`C[x,y]`.  Since `Y` is affine and the open immersion has this restriction
map, it would be all of `Y`, contrary to nonempty `M`.  Thus at least one
coordinate has a pole.  A generic linear combination has the maximal pole
order, except on the single cancellation hyperplane.

## 3. Contact pullback and the reviewed ends

At a smooth point of `M`, let `u` be a local equation.  If `P` is a point of
the normalization of `E` over `E intersect M`, then

```text
nu^* z_ell = (nu^*u)^d times a unit,
ord_P(nu^*u) = I_P(E,M),
```

so `ord_P(nu^*z_ell)=d I_P(E,M)`.  The same boundary value and the same
generic order `d` occur at every such point because `M` is one irreducible
prime and the residual divisor has no component meeting `M`.

At the retained-cover scope already reviewed, the node germ has transverse
axes, giving two missing ends per node with intersection length one.  At the
missing cusp with `v=1`, the local equations are
`M: z^2=u` and `E_j: z^2=lambda_j u`; distinct `lambda_j` give length two
for every pair `E_j,M`.  Thus there are `2N` node ends with order `d` and
`e-1` missing cusp ends with order `2d`.  This application is conditional on
the parent actual Kummer germs and the parent `v=1` reduction; it does not
replace those source adapters.

For a generic linear source coordinate with pole order `m` on `M`, the pole
divisor on the projective normalization of the plane curve `R` has the
finite boundary contribution `m(2N+2e-2)`.  The remaining boundary points
are the `b` points above `t=infinity`; they are points at infinity of the
affine plane curve, and a generic linear form has positive pole order there.
Consequently

```text
d_R = m(2N+2e-2) + sum_(Q over t=infinity) pole_Q(ell)
    >= m(2N+2e-2)+b.
```

This is a necessary lower bound, not an upper bound and not a source-degree
contradiction.

## 4. Adjunction audit

Using the parent equality relations `K_Y=(e-1)M` and `E=-eM` in `Pic(Y)`,
the affine normalization formula has the following terms:

```text
nu^*M       = T + 2Z,
conductor   = 2(e-2)Z + 2(e-1)P_0,
Ram(phi)    = (e-1)T.
```

The conductor coefficient `2(e-2)` is the sum of pairwise contact lengths
of the `e-1` missing branches, and `2(e-1)` is the conductor exponent of the
`(2,2e-1)` cusp.  Hence their sum is

```text
eT + 2(e-1)(Z+P_0).
```

On the affine normalization `E^nu`, this is the principal divisor of

```text
phi^*( product_j (t-a_j)(t-b_j) (t-c)^(2e-2) ).
```

The omitted negative part is at the points over `t=infinity`, which are not
points of the affine `E^nu`.  Thus the affine line-bundle/adjunction test is
exactly saturated by the retained-cover census.  It supplies no proper-curve
degree inequality.  This conclusion is correct only with “principal on the
affine normalization” understood; treating the displayed effective divisor
as a complete projective principal divisor would be an error, but the packet
does not make that error.

## 5. Plane controls and source scope

The clean-room oracle `independent_oracle.py` was written without importing
the author checker.  It checks the binomial identities, degree and derivative
of `t`, squarefreeness/disjointness, the plane parametrization and target
curve equation, the normalized target map, contact multiplicities, and the
`x` common-value and `y` order mutations for `e=3,5,7` and `rho=1,2`.
It passed 123 checks under Python 3.14.6/SymPy 1.14.0; the receipt is
`oracle.json`.  Deliberately changing the target identity or target morphism
causes the corresponding mutation check to fail.

The controls satisfy only the following retained-cover premises:

* a connected degree-`e` cover of the nodal/cuspidal normalization with the
  stated finite ramification and `g=0,b=e`;
* the displayed plane curve has one retained cusp, the prescribed punctures,
  and the scalar Euler value; and
* the displayed affine-curve morphism has normalized parameter `t(s)`.

They do **not** supply a smooth affine `Y`, a gluing of the missing cusp
branches, a finite map of affine planes, the original sheet action, a Keller
Jacobian, or a source finite normalization.  The map `R_rho -> C` is not a
surjective finite map after the node preimages are deleted.  Therefore the
rejection of these embeddings by the common-value condition is a valid
conditional control, not a counterexample and not a universal exclusion.

The graph-complement `Y_k` is a positive control for the coordinate theorem,
but its displayed finite map has interior critical points and normal boundary
index `k`, not the equality-sector index `2k-1`.  It cannot be used as an
actual Keller source.

## 6. Remaining implication

The packet establishes a useful actual-source rejection test.  It does not
show that every possible retained embedding violates the test.  The first
remaining H_A implication is one of:

1. prove that no actual equality-sector `E subset Y`, with the parent local
   germs and all infinity data, can satisfy the common coordinate value and
   order pattern; or
2. derive a further obstruction from the original two global functions and
   their literal source action for embeddings that do satisfy that pattern.

The exact-source/action/carrier condition must be retained in either route.

## Audit form

```text
VERDICT: PASS (scoped necessary-condition result)
REVIEWED SCOPE: Lemma 1; Theorem 2; contact pullback; affine adjunction;
                plane controls and their source applicability
FIRST BAD BRIDGE: none within that scope
EVIDENCE: independent reconstruction plus 123-check clean-room oracle
REPLACEMENT ARGUMENT: none needed; height-one prime step made explicit
CONDITIONAL SUFFIX THAT SURVIVES: all stated rejection tests and ledgers
UNNECESSARY DEPENDENCIES: global-control is not needed for the core theorem
NON-CLAIMS: no ambient source realization, Keller exclusion, generation,
            source degree bound, JC2 conclusion, or inverse identities
REOPENING CONDITION: a candidate satisfying the coordinate test, or a
                     proposed use of the controls as an actual source
```
