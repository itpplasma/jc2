# Independent audit: affine hyperplane slices

22 September 2026. Fresh independent Astra review, with writes confined to
this review directory.

VERDICT: PASS, with scope. FIRST BAD BRIDGE: none in the stated
all-affine-hyperplane theorem.

For the displayed three-dimensional map, the only irreducible hyperplane-fiber
component dominated by `A2` is `x=0` in `c=0`. Its restriction to the target
plane is an automorphism. This does not assert that an arbitrary further
parametrization of that component is invertible.

## Frozen packet

Base: `4bf6992e6c5577dfd34301ce336bffeda775a045`. The two uncommitted
candidate files and their individual `git diff --no-index /dev/null` patches
were checked before and after the audit.

| Input | SHA-256 |
| --- | --- |
| `../proof.md` | `8f37b0f57130cc209e7bf212d8f216c0b7550a5b470b37b78f41e2e6ffd45f65` |
| Proof addition patch | `ae34a3085b5eec984e9ade650606bc485867cc1a3980a32c41798a35571e69e8` |
| `../check.sage` | `4f083d69682978a7246fef585bf691540fbff39b11e9364feac28c80f5621ccd` |
| Checker addition patch | `7f8c3ff604be4a075630f1ee69a2a22f9e525a8fca8e31b55d9766037193797e` |

`docs/control-normalization.md` at that base has SHA-256
`6f1d395498899927dd7a4ebea6fa3343e53e38d31cb2f975c287bfaffd6c14e5`.
I read the exact map and monomial construction in
[Gao, arXiv:2608.00222v1, §§3.3–3.4](https://arxiv.org/html/2608.00222v1#S3.SS3),
including Theorem 3.3 and the displayed collision. That source attributes
the map to Alpöge. Only the explicit map and its determinant are needed by
the slice proof; the finite-normalization calculation is not a premise.

## Polynomial logarithmic obstruction

Let `U,V` be algebraically independent polynomials over `C`. Their Jacobian
is nonzero: `C(s,t)` is a finite separable extension of `C(U,V)`, so the
two differentials remain independent at the generic point. If
`dU∧dV/(UV)` were regular on `A2`, its coefficient would be a polynomial
`R`, giving `J(U,V)=UVR`. Here `R≠0`, whereas total degrees give

```text
deg J(U,V) ≤ deg U + deg V − 2 < deg U + deg V + deg R.
```

This is a contradiction. Dominance preserves algebraic independence under
pullback, and a morphism pulls a regular differential form back to a regular
form. Thus the lemma applies to arbitrary dominant algebraic morphisms,
without an etaleness or bounded-degree assumption. It does not apply to a
rational map with poles or to algebraically dependent functions.

## Global form and complete component analysis

The exact determinant is `J(a,b,c)=-2`. A nonzero linear combination `L`
therefore has nowhere-vanishing differential, and every fiber is smooth of
pure dimension two. Complete `L` to target linear coordinates `(L,M,N)`
of determinant `d`. Then
`dL∧dM∧dN=-2d dx∧dy∧dz`, so the fiber form
`Ω=−(2d)⁻¹dM∧dN` is global and nowhere zero. On `E=L_z≠0` it is
`dx∧dy/E`, with the sign in the candidate correct.

For `(α,β)≠(0,0)`, the polynomial `αr³+3βr²−γ` is nonconstant and
has a complex root. Consequently `ℓ=h−rx` divides `E`, and multiplication
of `Ω` by the polynomial `E/ℓ` gives the global regular form

```text
(E/ℓ)Ω = dx∧dy/ℓ = dx∧dℓ/(xℓ).
```

On `xE≠0`, the equation `L=λ` solves uniquely for `z`. The resulting open
set is the corresponding open subset of the `(x,y)` plane, and
`y=(ℓ−1+rx)/x`. Hence `x,ℓ` are algebraically independent on its component,
and the logarithmic obstruction applies. In particular the localization
does not replace the original component by an unrelated carrier.

The discarded components can also be classified explicitly. Write
`L=Ez+G`. A component lying in `E=0` comes from a common irreducible
factor of `E` and `G−λ`. Apart from `x`, the factors of `E` are
`h−rx`; each defines the irreducible surface
`T_r={x(y−r)=−1} ≅ G_m×A1`. On such a surface the root condition gives

```text
L|T_r = (αr+2β)/x + αr²+4βr.
```

Thus, with `(α,β)≠(0,0)`, a vertical component occurs exactly when

```text
α ≠ 0,  r=−2β/α,  γ=4β³/α²,  λ=−4β²/α.
```

There is at most one such surface; when `α=0,β≠0`, the coefficient
`2β/x` prevents it. The case `β=0` includes the repeated root `r=0`
and the component `h=0` of `a=0`, so repeated factors of `E` were not
discarded. Every `T_r` has the nonconstant unit `x`, whose pullback under a
dominant map would contradict `C[s,t]^*=C^*`.

A component in `x=0` would be that whole plane. There,
`L=α(z+4y²)+βy`, which is nonconstant for `(α,β)≠(0,0)`, excluding
this possibility. These arguments account for every component lost by
localization, including their exceptional parameter values.

For `α=β=0`, write the fiber as `c=c0`. If `c0≠0`, the equation
forces `x` to be a unit and solving for `z` identifies the fiber with
`G_m×A1`. If `c0=0`, the factorization
`c=x(2−3xy−x²z)` gives two disjoint components. The second has
`x(3y+xz)=2` and is again `G_m×A1`; the first is the plane `x=0`.
On that plane `(a,b)=(z+4y²,y)` has the polynomial inverse
`(y,z)=(b,a−4b²)`. This completes the exception analysis.

## Source scope, dependencies, and novelty

After an arbitrary plane parametrization `(y,z)=(U,V)`, the exceptional
restriction is `(V+4U²,U)`. It has exactly the same collisions as `(U,V)`
and Jacobian `−J(U,V)`. A hypothetical noninjective Keller parametrization
therefore retains the original unresolved plane problem; it is not supplied
by the three-dimensional map.

For `B=C[P,v,W]/(P²W−v(v+4/27))`, the reviewed plane charts give the
required dominant maps from `A2`. This fact also follows directly from
`(P,v,W)=(s,s²t,s²t²+4t/27)`, which has `J(P,v)=s²` and is birational
over `P≠0`. Hence a dominant map from `Spec B` to any nonexceptional
component would contradict the slice theorem. No boundary-completion
hypothesis or nonexistence theorem for bracket-one pairs is used here.

The resultant statements are correct on their stated construction scope:
bihomogeneity gives the character `t^(n−m)`, and for two linear forms
the product discriminant is the square of their resultant. Normalizing a
scaling orbit by `Res=1` presupposes `Res≠0`; it does not address the zero
resultant stratum or arbitrary plane constructions.

Validity and applicability pass at this scope. Novelty of the slice theorem
is not established by the consulted sources, and no priority claim is
approved. As a terminology clarification, “cubic” here means generic field
degree three: the coordinate total degrees are `(7,6,4)`, not three. The
proof does not use the field-degree claim.

## Independent exact controls

The accompanying `independent_oracle.py` reconstructs the map from the
primary monomial twist. It checks polynomiality, determinant, the collision,
all three target-coordinate residue completions, and the exceptional
parameter equations. Coefficient gcds independently test the vertical
components of `a=0` and `a−b−4c=−4`; changing the fiber value removes
the vertical factor. Separate `α=0` controls retain no such component.

Other controls check the disjoint `c=0` components, their plane inverse,
the arbitrary-parametrization Jacobian, a rational graph with a genuine pole,
and a wrong root for the divisor of `E`. Mutations remove algebraic
independence or characteristic zero, where the nonzero-Jacobian step fails.
The explicit chart of `Spec B` verifies that a square denominator can give
a regular form while the product denominator gives `1/(st)`. Actual
Sylvester resultants check both scaling characters and the product
discriminant. These calculations supplement the universal proof above.

Commands ran from `/Users/ert/proj/jc2`; both exited zero:

```text
/Users/ert/proj/proof-dependencies/audit-venv/bin/python research/autonomous-20260922/f-bracket-counterexample-max/review-astra/independent_oracle.py

sage -python -c 'import sys; from sage.all import *; from sage.repl.preparse import preparse; exec(compile(preparse(sys.stdin.read()), "frozen-check.sage", "exec"))' < research/autonomous-20260922/f-bracket-counterexample-max/check.sage
```

The second command replays the frozen author checker in memory, preserving
its source directory. Versions: Python `3.11.14`, SymPy `1.14.0`,
SageMath `10.9` (release `2026-05-04`). Local evidence hashes:

| Artifact | SHA-256 |
| --- | --- |
| `independent_oracle.py` | `c4aca90e143d64fc0745b118f7d87d3dd236156a294c876e49d0fab1d558a5cc` |
| `oracle.log` | `a1203d9134a3e36c2cf3b791dc711659e7d80a86fd94a75452a8800f4ee2880d` |
| `author-replay.log` | `5e89d9439b44091770f2dd075d1d0de404e8a481829a11650a5e11aac76f7df4` |

REPLACEMENT ARGUMENT: none required.

CONDITIONAL SUFFIX THAT SURVIVES: the entire slice exclusion and the
composition obstruction for any source already dominated by `A2`.

UNNECESSARY DEPENDENCIES: generic degree three, the full finite
normalization, bracket-one existence, boundary completion, and the
resultant discussion are not needed for the affine-slice theorem.

NON-CLAIMS: nonlinear target surfaces, rational or holomorphic
parametrizations, exclusion of every bracket-one pair on `Spec B`,
invertibility of the exceptional plane parametrization, and unrestricted JC2.

REOPENING CONDITION: a changed map, a nonlinear target slice, a different
carrier, or removal of regularity, dominance, or characteristic zero
requires a new argument. Author files, authority files, Git history, and
the shared index were not changed by this review.
