# Luna hostile review: repaired intersecting-union §5

Date: 2026-09-21

## Frozen inputs

Reviewed repair packet:

`astra-intersecting-union-section5-repair.md`

SHA-256: `db20c4bf6adde035b59e5f054f249c3829758f1569ca4dd103055062ba39f877`.

It replaces §5 of the original packet at SHA-256
`ec5748361dc1cc66558ca64043289bf564d46aa13a6c20b2f1565b91b468652f`.
The prior review was `luna-review-intersecting-union-section5.md`, SHA-256
`d7f159e6129d4cf0c53f1a8fd59e5c54da33a882518ee835380fca04ac9d1425`.

Reviewed scope: the repaired local cyclic-extension lemma, its actual-source
application, residue degree one, all-immersed smoothness, and the pointwise
orbit partition proving `Delta_y=0`. No other packet section was reviewed.

## VERDICT

`PASS (scoped)`.

The first gap from the earlier review is repaired. The packet now proves the
filling quotient, identifies the connected cyclic cover, explicitly extends
the root across every omitted branch and the centre on the normal cover, and
restricts the retained-prime statement to the selected orbit component. The
pointwise orbit partition supplies the missing justification for `Delta_y=0`.

## AUDIT

### 1. Filling quotient

The repair takes a small polydisc with `beta={x=0}` and `D=beta union D'`.
After shrinking, `D' minus beta` is a smooth real-codimension-two divisor
inside `U_beta=B minus beta`; its only possible singular/intersection point
is the centre, which is already removed because it lies on `beta`.

The inclusion `U -> U_beta` is surjective on fundamental groups. A
nullhomotopy in `U_beta` can be made transverse to `D' minus beta`; deleting
small disks at intersections expresses its boundary word as a product of
conjugate meridians. Conversely each meridian bounds the filled transverse
disk in `U_beta`. Therefore

```text
pi_1(U) / << meridians of D' >> = pi_1(U_beta) = Z.
```

This is the needed van Kampen quotient. It does not rely on C126, and it
remains valid for arbitrary tangency at the centre and intrinsic singularity
of a `D'` branch at the centre. The repair correctly restricts the lemma to
a reduced divisor and a smooth distinguished branch.

### 2. Cyclic/Kummer model and extension

The orbit action factors through the displayed quotient. Transitivity makes
the generator one `e`-cycle, including `e=1`; its subgroup is `eZ`. The
standard cover `K={(u,v):(u^e,v) in B}` realizes exactly this cover over
`U_beta`, and hence after pullback over `U`.

The repaired argument does not merely assert purity. Pulling back `u` gives
a single-valued holomorphic `w` on `f^{-1}(U)` with

```text
w^e = f^*x,       |w| = |f^*x|^(1/e).
```

This bounds `w` near the entire omitted analytic subset, including the
centre. Normality plus the Riemann extension theorem extends `w`; the
identity persists. The map `Phi=(w,f^*y):Z->K` is then finite, birational,
and an isomorphism over the dense complement. The compact-preimage argument
establishes properness and finite fibres, and normality of `K` gives the
finite-birational isomorphism. Thus the local equation

```text
x=u^e, y=v
```

is genuinely obtained on all of `Z`. There is no hidden codimension-two
branch or modification. This directly repairs the prior purity/normalization
gap.

### 3. Orbit-local retained qualification

The actual application correctly shrinks the finite preimage and selects the
normal component over the chosen missing point `z`. C126 supplies the unique
missing local prime and triviality of the other branch meridians on its
invariant orbit. The local lemma applies to this component.

The repaired text explicitly says that “no retained prime over beta” means
no such prime in this selected orbit component. Other orbit components over
the same target point may contain retained primes over the same target
branch. This is exactly the distinction required by C126 and removes the
ambiguity identified in the previous review.

The case `e=1` is also handled correctly: the local map is an isomorphism,
but the divisor in this component is still omitted from the actual open
source. Hence the selected missing prime is smooth and maps isomorphically
to the smooth target branch.

### 4. Global residue degree one

For a missing prime `M_j` over an immersed component `C_i`, the local model
holds at every finite point. It gives smoothness of `M_j` and local degree
one along `C_i`. The factorization through `C_i^nu` is valid because the
coordinate ring of `M_j` is normal and contains the integral normalization
ring `C[t]`. Finiteness over `C_i^nu` follows from the same finite module
generators, and local isomorphism makes the map finite etale.

Since `M_j` is connected and `C_i^nu ~= A1`, its analytification is a
connected finite cover of the simply connected complex line. The degree is
one. Thus the residue degree is one, with no gcd, reality, or singularity
assumption beyond smoothness of the target analytic branches.

The normal ramification index `r_j` is constant along the prime: it is the
valuation/inertia index of the codimension-one prime `M_j`. Therefore the
local cyclic orbit at every normalization point of `C_i` has length `r_j`,
including points lying over target self-intersections.

### 5. All-immersed smoothness and the exact orbit partition

If every target analytic branch is smooth, every affine point of `Y` is either
in the smooth open source `X` or in one of the repaired local model
components. Hence `Y` is smooth on its affine normalization. This does not
claim smoothness at projective infinity, and the repair states that
limitation.

At each target point `y`, C126's local-orbit correspondence partitions the
`mu` sheets. Retained source points are singleton orbits counted by `n_y`.
Each missing point on `M_j` contributes one cyclic orbit of length `r_j`.
Because `M_j -> C_i^nu` is an isomorphism, it has exactly one point over
each normalization preimage of `y`; different branches of one component give
different points, and distinct missing primes are disjoint by C126. Hence

```text
mu = n_y + sum_(missing z over y) |O_z|
    = n_y + sum_i b_(i,y) sum_(j in J_i) r_j
    = n_y + sum_i b_(i,y)e_i.
```

This is the required pointwise `Delta_y=0`. It correctly keeps a missing
orbit of length one in the missing sum rather than silently counting it as an
actual source point. Substitution into the C31/C262 Euler ledger gives
`sum_i e_i=sum_j r_j=mu-1`.

## CONDITIONAL SUFFIX THAT SURVIVES

The repaired §5 proves, at actual-source scope, that if all finite analytic
branches of the target components are smooth then every missing prime has
residue degree one and is an affine `A1`; if all components are immersed, the
affine finite normalization is smooth and the pointwise zero-defect equality
holds. C126 is used only for local orbit/branch separation and disjointness;
the filling quotient and local extension are now proved independently.

## SCOPE / NON-CLAIMS

This does not construct a jointly generating local core, exclude the
root-of-unity `(3,5)` pair, or prove unrestricted JC2. It does not apply to
a cuspidal distinguished branch, an abstract labelled cover, or a consumer
that treats orbit-local residue degree one as a global product decomposition.

No repository files were edited. This is scratch review evidence only.
