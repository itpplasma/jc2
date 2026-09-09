# Independent review of source-projective descent

VERDICT: **REPAIR**.

REVIEWED SCOPE: the complete frozen packet `/Users/ert/proj/meta-audit-evidence/source-cross-direction-max.md`, SHA-256 `d4d9eda8c90a1c28f0570c2881695e1fbd0fdbd7a7e85ac2fd6b026d7fbe839c`, with stated base `jc2@f85342b7af0565a20f81c16b74348ee81065684b`. The digest was checked before reading. This review covers the quasi-finite graph closure, unchanged normalization, source morphism and its properness boundary, linear-family statement, complete finite surface control, all-linear valuations, and the `m=d+1` Jacobian and inverse derivatives. No repository or candidate-file edits were made.

FIRST BAD BRIDGE: Section 2 asserts that

    [aX₀+bY₀:Z₀]

defines a morphism on `X×D_good`, with `D_good⊂P¹_(a:b)`. This expression is not invariant under changing the representative `(a,b)` of a projective direction. Multiplication by `λ` rescales its first entry but not its second. The two entries also belong to different parameter twists, so they are not a pair of sections of one line bundle on that product. Individual pencils are valid; this unnormalized family to a fixed `P¹` is not.

The empty-boundary case matters: then `D_good=P¹`, so one cannot silently choose a globally nonvanishing linear denominator on the entire parameter line. This is a genuine issue under the packet's universal hypotheses, not an additional hypothesis supplied by quasi-finiteness.

## Exact replacement argument

A uniform repair for every case is to parameterize actual nonzero coefficient pairs:

    G_good={(a,b)∈A²\{0}: aA_j+bB_j≠0 for every source center [A_j:B_j:0]}.

On `X×G_good`, the coefficients `a,b` are genuine regular functions. Thus `aX₀+bY₀` and `Z₀` are sections of the same pulled-back line bundle. They have no simultaneous zero: over `U`, `Z₀` is nonzero; over the boundary, the defining inequalities make the first section nonzero. Hence they define the claimed compatible morphism to `P¹`. This base includes every good projective direction, with its scalar choices, and also handles empty boundary.

If the boundary is nonempty and the author wants exactly `D_good`, choose one fixed source center `[A_*:B_*:0]`. The corrected homogeneous formula is

    [aX₀+bY₀:(aA_*+bB_*)Z₀].

Both entries now have the same degree in `(a,b)`. Their common parameter denominator is nowhere zero on `D_good`, and the same two-chart argument proves that they have no common zero. On the original plane this is the normalized linear function `(ax+by)/(aA_*+bB_*)`. It represents the same individual pencil, with an explicit scaling of its target coordinate. For empty boundary, use `G_good`, a specified affine direction chart, or a relative projective-line bundle; do not retain the original unnormalized product-family statement.

The example's family `ell=a t+z` already uses an affine parameter `a` with the other coefficient fixed to one. Its nonextension at `a=0` is valid and unaffected by this repair.

## Graph closure and normalization: pass

For a quasi-finite polynomial map from the plane, dominance follows from the dimension-of-fibers theorem. In particular neither coordinate polynomial is constant, so the positive degrees and nonzero leading forms used in Section 1 are available. Their common zero set on the source infinity line is finite, possibly empty.

The reduced graph closure is an integral closed subscheme of `Y×P²`, projective over `Y`. Its intersection with `Y×A²` is exactly the original graph because the latter is closed in that open subscheme. For every geometric target point, the affine part of the fiber is finite by quasi-finiteness, and every infinity point belongs to the fixed finite common-zero set. Nilpotents in a fiber do not defeat the finite-support criterion. Thus the proper finite-fiber theorem applies and makes the entire graph closure finite over `Y`.

Its finite affine algebra has the same function field as the original source. Integrality over the target and transitivity show that its integral closure in that field is exactly the original `A`. Normalization restricts to an isomorphism on the normal open graph `U`. This proves all assertions in (1), including the full inverse-image equality, without deleting any point of `X`.

The proof makes no properness assertion about `p_X`. Indeed, since its image contains the affine source plane and at most finitely many source-infinity points, that image is not closed in `P²`; `p_X` cannot be proper. The proper maps used in the argument are different maps, with explicitly different targets.

The alternative resolved-graph descent also checks. Properness and the Noetherian hypothesis permit Stein factorization. The finite intermediate scheme is integral and birational over normal `X`, so it is `X`; the fibers of `rho` are geometrically connected. Their source images are single points because boundary images lie in a finite set. The reduced graph image is then proper with finite fibers over `X`, integral and birational, so normality gives the claimed isomorphism. Connectedness is not transferred to fibers of `p_X`.

The exact primary scheme statements were opened during review: [Stacks 02LS](https://stacks.math.columbia.edu/tag/02LS), [Stacks 03H0](https://stacks.math.columbia.edu/tag/03H0), and [Stacks 0AB1](https://stacks.math.columbia.edu/tag/0AB1). Their stated hypotheses match these applications.

## The full finite surface control: pass

Both charts of (2) solve one target coordinate linearly, giving exactly `C[t,z]` and `C[s,w]` with transition `z=s^m w−s^d`. They cover the entire hypersurface and have dense integral overlap, so the surface is smooth and integral. The complement of the first chart is the whole affine line `E`, not a partial boundary selection.

The exponents `m`, `m−d`, and `0` in the binary form are distinct because `m>d≥2`. Its middle coefficient is the constant one, so no specialized form vanishes identically. The projective projection has finite fibers and is finite. The degree-`m` hypersurface exact sequence gives an extension of `R^(m−1)` by `R`, where `R=C[z,w]`; it splits because the quotient is free. Thus the coordinate algebra is free of rank `m`. Its normality and common function field identify it with the full normalization of this target ring. No Keller premise is used or falsely asserted here.

The explicit source morphism (4) agrees on the overlap and has no base point on the second chart. At the generic point of `E`, the transition has `v(s)=1`, `v(t)=−1`, and `v(z)=d`, since `−1+s^(m−d)w` is a unit. This proves every case of (5) for a nonzero affine-linear function. In particular the complete list is independent of `m` at fixed `d`.

Differentiating the transition and using `dt=−s^(−2)ds` gives the sign and exponent in (7). Substitution gives (8), whose order is exactly `m−d` because `w` is a unit at the generic point of `E`. Differentiating the displayed primitive gives the same two-form; both its coefficients are regular for the stated integer range. Thus the canonical-order variation and nonlinear-cancellation obstruction are real properties of the same complete finite surfaces.

## The specialization and inverse derivatives: pass with a wording correction

Direct differentiation of `w=t^m z+t^(m−d)` gives

    J=−t^(m−d−1)(m t^d z+m−d).

On the second chart, the normal target equation is `z=s^d(−1+s^(m−d)w)`, giving target ramification index `d` and residue degree one on every generic boundary calculation. For `m=d+1`, the original form has order `d−1`, exactly the boundary ramification coefficient. The rational source-chart Jacobian extends as `d−(d+1)sw`, a unit along all of `E`. This does not say that the finite map is unramified along `E`: its determinant relative to the smooth `(s,w)` chart still vanishes there to order `d−1`, as the packet correctly records.

The entire original-source critical divisor is `D=1+(d+1)t^d z=0`. It misses `z=0`, and no extra `t=0` component survives in this specialization. At every retained point over the nonproper divisor `z=0`, one has `D=1`. Solving the differentiated equation `dw=Ddt+t^(d+1)dz` yields precisely (12). Along `E`, `D` is a unit, so the first inverse derivative has order `−d−1` when `a≠0`, as claimed. The irreducible equation (11), its degree, and its unit coefficient ideal follow by substituting `t=(V−bz−c)/a` into the degree-`m` field equation.

The sentence “Taking more constant linear combinations of (12) cannot remove it” should be qualified. A combination whose total `t` coefficient is zero does remove the pole: it produces a function in `span_C{z,1}`, already known to be globally regular. The exact true statement is that every combination retaining a nonzero `t` coefficient still has the interior pole, since on `D=0` the numerator of its `z` derivative is a nonzero multiple of `t^(d+1)` and `t` is invertible there. Such combinations cannot yield two independent regular affine-linear source coordinates. This wording correction preserves the intended obstruction and avoids contradicting the displayed exceptional direction.

## Review endpoint

REPLACEMENT ARGUMENT: the parameter-space repair above, plus the stated qualification of constant linear combinations.

CONDITIONAL SUFFIX THAT SURVIVES: after those exact edits, the source-projective descent and the full finite family establish the packet's scoped conclusions. All original normalization components and all singularities remain present. The counterexample defeats recovery of nonlinear or global interior data from the supplied linear and retained-boundary information; it does not defeat an argument that uses the full global Keller identity.

UNNECESSARY DEPENDENCIES: the direct finite graph-closure proof does not need the earlier resolved ruling, Stein factorization, or a prior open-immersion theorem; it constructs the source open immersion itself by normalizing the normal open graph. The second descent proof is a valid independent confirmation, not a required dependency.

NON-CLAIMS: no terminal JC2 result, no independent verification of unrelated repository results, and no formal or computational replay. The polynomial identities were independently rederived in this review. The source-derived formulas alone are not being called a separate computational test.

REOPENING CONDITION: replace the ill-defined projective-parameter formula and qualify the linear-combination sentence. No additional mathematical hypothesis is needed for the repaired scoped result. The controller alone owns integration and promotion.
