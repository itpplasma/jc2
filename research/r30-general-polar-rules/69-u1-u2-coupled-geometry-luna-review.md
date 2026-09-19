# U1/U2 coupled geometry — independent Luna review

19 September 2026. **VERDICT: PASS WITH SCOPE.** This review audits note 68
and its checker at the local aggregate-polar and curve-arithmetic scope. The
identities and the listed controls pass. They do not give a native RNS
restriction, an actual-source/actual-mate bridge, or a JC2 conclusion.

## Frozen inputs and replay

The review was performed against current `HEAD`
`bab383a2bb249596db1e404cb716863ecf4df87a` (the candidate declares its
older assembly base `8121cc2ad241ce2ecf2409ef2c43e033cf4e5cb8`). At review
time note 68 and its checker were untracked. The concatenated binary
null-base patches for those two files have SHA-256

```text
2e41cfb854c51a77c743c20d3968fbe36255690436c72987251a3d77f99f79ca
```

Current input hashes are:

```text
research/r30-general-polar-rules/68-u1-u2-coupled-geometry-candidate.md
  687ebd03fa18c24292880e591ae0a1095e551850db81e0a55870d250d7545461
research/r30-general-polar-rules/check_u1_u2_coupled_geometry.py
  bcb168dc47bf4c0a0495b9144bb6a6a3ccfed5e263bd103e5c5452528af6f87e
research/r30-general-polar-rules/check_uniform_bridge_guidance.py
  1644ac6243ce6ef0e61a238a305c95c4deaa76bd8744631f6f8604c17f3d117d
research/r30-general-polar-rules/uniform-bridge-guidance-20260919.md
  73be5e8a81c86b2c840c4a263fea3f283d96b89cebb5238ac90381775aab1c30
research/r30-general-polar-rules/44-fiber-labelled-valuation-lemma.md
  28706c38f83038a17eecf545ad8aaa1fb5f2f330855d83db08d80726e03cfd2c
research/r30-general-polar-rules/45-fiber-labelled-valuation-lemma-luna-review.md
  afb984ea4075a857d9dab4ff77034d61414b8f966141388623abb2013f011dee
research/literature/02-fibre-and-euler-constraints.md
  d8eb335fa3795336826ec575db83de3f8789fae92017e5476eee477761e19244
research/r27-trace-residue/01-trace-residue-bridge.md
  0261fe62fddee2a0871c2207ee03ba5b9e8b14879575a7f4e93e44ac30076479
research/r27-trace-residue/02-rns-split-cluster-trace-bound.md
  9e043646c3cba7111bde6264be19e2c30fc01dae1a8748de82765957c29b04de
research/r27-trace-residue/check_trace_residue_bridge.py
  48e8245d5c3d5d1811a6b41e0bfae70789e14acd61dd8ec9a45743e9437d402b
research/r27-trace-residue/check_rns_split_trace_bound.py
  01f9baac6f23e81afb261b36c2d8833241d99d838fe0b0b0ea778c0beec171e9
```

The exact replay commands were:

```text
python3 research/r30-general-polar-rules/check_u1_u2_coupled_geometry.py
python3 research/r30-general-polar-rules/check_uniform_bridge_guidance.py
```

Both exited zero. The first reported 37 binomial-family calibrations and
the ramified `J=8,m=4,b=2,delta=3` control. The second reported 53
local/curve calibrations, norm=resultant agreement, the same ramified
control, and the generic native low-jet determinant. Neither checker is a
geometric or source-coverage proof.

## U1 audit: aggregate polar/Milnor identity

For a reduced plane-curve germ over characteristic zero, with `s` not a
component and finite polar intersection,

```text
F = partial_v f_c,
m = i_0(f_c,s),
J_c = i_0(f_c,F),
b_c = number of branches,
```

the prescribed-polar identity with the smooth germ `s=0` is

```text
J_c = mu(f_c)+m-1.
```

The reduced plane-germ Milnor formula
`mu=2*delta-b_c+1` therefore gives

```text
2*delta(f_c)=J_c-m+b_c.
```

This remains valid for tangent smooth germs, reducible germs, ramified
branches, and repeated factors in the polar. The special `F`-unit case is
correct: it forces `m=b_c=1`, `J_c=0`, and `delta=0`. A nonreduced germ or a
common `s` component is outside the finite-intersection hypotheses; the
checker correctly treats `v^2` and `s*v` as non-zero-dimensional polar
ideals rather than assigning them a delta value.

The candidate's branch adapter is also correct under its explicitly required
completeness hypotheses. On a normalized nonvertical polar branch choose the
parameter so `s=tau^n`, write
`phi=Psi(s(tau),v(tau))`, and use `F=Psi_v=0`:

```text
G|gamma = M*phi-(tau/n)*phi'
       = (1/n)*sum_j (M*n-j)*a_j*tau^j.
```

Thus the coefficient at `M*n` vanishes, finite `N=ord_tau(G|gamma)` cannot
equal `M*n`, and the three `nu_gamma(c)` cases in note 68 follow. A branch
of polar multiplicity `e` contributes
`e*ord_tau(f_c|gamma)` to the local intersection: there is no extra division
by `n`. The normalized parameter valuation already includes the
ramification. Also,

```text
sum_gamma e_gamma*n_gamma = i_0(F,s)=m-1,
```

because `F(0,v)=partial_v Psi(0,v)` has order `m-1`. These equalities are
normalization/intersection statements, not merely numerical guesses, once
all polar branches and their multiplicities are included. A vertical polar
factor, an infinite order, a missing chart, or a common component must be
split out; note 68 does so rather than charging it as finite contact.

For `N=infinity`, the coefficient formula forces
`phi=K_gamma*tau^(M*n)`; at `c=K_gamma` the branch is common to `f_c` and
the polar, so finite `J_c` is not being asserted. For `c!=K_gamma` the
branch contributes `M*n` if the remaining hypotheses hold. This handling is
consistent with the finite-intersection scope.

The controls are exact:

```text
f=v^2+s^k:                 J=k, m=2, b=gcd(2,k), delta=floor(k/2)
f=v^m/m-s^k*v:             J=m*k, b=1+gcd(m-1,k)
f=v^4/4-s^2*v:             J=8, m=4, b=2, delta=3
```

For the last control, `F=v^3-s^2` has normalized branch
`(s,v)=(tau^3,tau^2)`, and
`phi=-3*tau^8/4`, `G=-tau^8`. Hence the polar contact is `8`, while the
reduced fiber is the union of the line `v=0` and the `(3,2)` cusp; its delta
is `1+2=3`, not `floor(8/2)=4`. The checker also verifies the binomial
family by the binomial-curve delta plus the intersection `k` with `v=0`,
and checks smooth, reducible, repeated-polar, nonreduced, and forbidden-
`s`-component cases.

## U2 audit: normalization and Riemann--Hurwitz

The global identity is valid with the candidate's stated geometric
hypotheses: a reduced projective closure with no boundary component, a
smooth affine fiber, normalization of all `R` components, and a nonconstant
restriction of the actual `Q` on every affine component. Let
`delta_B=sum_p delta_p`, `n_B=sum_p b_p`, and

```text
E_fin = sum_(finite-valued boundary q) e_q,
R_aff = sum_(affine q)(e_q-1),
```

where `e_q` is the ramification index for a finite value, or the pole order
at a pole. If `d_c` is the sum of the projective map degrees of `Q`, then

```text
sum_j g_j = p_a + R - 1 - delta_B,
2*sum_j g_j-2*R
  = -2*d_c + (d_c+E_fin-n_B) + R_aff.
```

The second equality uses total pole degree `d_c`; finite boundary points
contribute `e_q-1`, poles contribute `e_q-1`, and affine points contribute
`R_aff`. Substitution gives

```text
d_c = 2-2*p_a + 2*delta_B-n_B+E_fin+R_aff.
```

At every boundary point, U1 gives
`2*delta_p=J_p-m_p+b_p`; hence `2*delta_B-n_B=sum_p(J_p-m_p)` and

```text
d_c = 2-2*p_a + sum_p(J_p-m_p) + E_fin + R_aff.  (U2)
```

The `+R_aff` sign is load-bearing. It is zero for an actual Keller pair,
since `dP` and `dQ` are independent on the smooth affine fiber. It is
nonzero for the control `P=x,Q=y^k`, where it is `k-1`; omitting it returns
the false degree `1` instead of `k`. The checker also confirms:

```text
P=x,Q=y:       d=1,
xy=1,Q=x^k:    d=k with two smooth boundary points and E_fin=k,
P=x,Q=y^k:     d=k only after retaining R_aff=k-1.
```

A constant mate restriction is outside the Riemann--Hurwitz map-degree
hypothesis, not a contradictory control. Likewise, if the affine fiber is
singular, affine delta/normalization corrections are required before using
U2. The formula does not silently identify `d_c` with a global field degree
on special fibers.

## Comparison and first unsupported bridge

R30 notes 44/45 already independently pass the local Euler substitution,
critical-value labels, normalized ramification, and the same ramified
control. U1 adds the classical aggregate conversion
`2*delta=J-m+b`; it does not turn the R30 branch accounting into a uniform
contact-capacity theorem. In particular, the Morse shortcut remains limited
to smooth simple polar branches.

R19's fibre/Euler record (`research/literature/02-fibre-and-euler-
constraints.md`) records the coprime arithmetic for generic fibers but also
warns that directions do not count normalized branches and that pole
behavior is not known. U2 is compatible arithmetic, not a determination of
R19's Euler data.

R27's trace/residue bridge and split-cluster bound use the same actual-mate
boundary information in a different form. U2's `E_fin`, `d_c`, finite
limits, and ramification indices are not supplied by native `P` coefficients;
R27 remains OPEN on the required orbit sums and principal parts. No trace
mismatch or new inequality appears in the controls.

The first unsupported implication is the source/mate adapter: for an
arbitrary native polynomial Keller pair, prove that the selected
compactification and every boundary chart represent the reduced actual
fiber, retain every normalized branch (including corners, collisions,
rank-drop and degree-drop strata), and compute the actual `Q` expansions,
finite limits, poles, ramification indices, and component degrees. A
generic/special-fiber comparison must retain changes in `p_a`, boundary
points, `d_c`, `E_fin`, and `J_p-m_p`; none may be set to zero by degree
intuition. This is precisely the missing source-to-chart/actual-mate bridge,
not a consequence of the local identities.

## Exact scope and non-claims

This review certifies only:

* the prescribed-polar/Milnor aggregate identity under reduced finite-
  intersection plane-germ hypotheses;
* the all-normalized-branch valuation adapter, including `e`, `n`, and
  `K_gamma`, conditional on a complete local polar factorization;
* the displayed ramified and curve controls;
* the U2 normalization/Riemann--Hurwitz recombination with the explicit
  `E_fin` and `R_aff` corrections under the stated compactified-fiber
  hypotheses.

It does not certify a global compactification or reducedness/coverage
theorem for the native RNS family, a source-coordinate transport, an actual
mate expansion, a uniform native inequality, a uniform ramified delta
conversion, a new exclusion, or unrestricted JC2. The checkers are exact
calibrations with independent symbolic controls; they do not prove those
geometric or source/mate implications.

No repair to note 68 or either checker was necessary. The appropriate status
is therefore **PASS WITH SCOPE**, with U1/U2 retained as reusable interfaces
and the source/mate bridge left OPEN.
