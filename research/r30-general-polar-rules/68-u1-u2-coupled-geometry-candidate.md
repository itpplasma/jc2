# U1/U2 coupled geometry — aggregate delta adapter and novelty audit

19 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED; no new native
restriction is established.** Companion checker:
`check_u1_u2_coupled_geometry.py`.

This lane is separate from the q=3 fixed-cell hard stop. It tests the U1/U2
guidance on the current worktree base
`8121cc2ad241ce2ecf2409ef2c43e033cf4e5cb8` and records the first missing
global/source implication. The guidance digest was
`73be5e8a81c86b2c840c4a263fea3f283d96b89cebb5238ac90381775aab1c30`.

Comparison inputs were the reviewed R30 branch-valuation note/review
(`28706c38f83038a17eecf545ad8aaa1fb5f2f330855d83db08d80726e03cfd2c`,
`afb984ea4075a857d9dab4ff77034d61414b8f966141388623abb2013f011dee`), the
R19 fibre/Euler record
(`d8eb335fa3795336826ec575db83de3f8789fae92017e5476eee477761e19244`), and
the OPEN R27 trace/residue records
(`684b015bcfeb9e069d482cb3393a9c029ebd00e35ae11887c10ec01543af1fdc`,
`0261fe62fddee2a0871c2207ee03ba5b9e8b14879575a7f4e93e44ac30076479`).

## U1: prescribed polar plus Milnor gives the aggregate identity

Let `f_c(s,v)=Psi(s,v)-c*s^M` be a reduced plane-curve germ over
characteristic zero. Assume `s` does not divide `f_c`, the intersection with
`F=f_c,v=Psi_v` is finite, and let

```text
m=i_0(f_c,s),       J_c=i_0(f_c,F),
b_c=# local irreducible branches of f_c.
```

The prescribed-polar identity with `g=s` is

```text
J_c = mu(f_c) + m - 1.
```

For a reduced plane germ, the characteristic-zero Milnor formula is
`mu(f_c)=2*delta(f_c)-b_c+1`. Eliminating `mu` gives, without a Morse or
irreducibility assumption,

```text
2*delta(f_c) = J_c - m + b_c.                 (U1)
```

The regular case `F` a unit is included: then `J_c=0`, `m=b_c=1`, and
`delta=0`. A common component or nonreduced germ is not assigned a finite
`J_c` by this statement.

## Complete branch-labelled valuation sum

Factor the actual local polar as
`F=unit*product_gamma h_gamma^(e_gamma)`, excluding a vertical factor `s`.
For the normalized branch `gamma` of `h_gamma=0`, write

```text
s=tau^n_gamma,
phi_gamma(tau)=Psi(s(tau),v(tau)),
N_gamma=ord_tau G|gamma,
G=M*Psi-s*Psi_s,
K_gamma=[tau^(M*n_gamma)]phi_gamma.
```

The branch substitution gives

```text
G|gamma = M*phi_gamma-(tau/n_gamma)*phi_gamma',
```

so the coefficient at exponent `M*n_gamma` vanishes. For finite `N_gamma`,
`N_gamma != M*n_gamma`, and the order of `f_c` on that branch is

```text
nu_gamma(c) = N_gamma       if N_gamma < M*n_gamma,
              N_gamma       if N_gamma > M*n_gamma and c=K_gamma,
              M*n_gamma     if N_gamma > M*n_gamma and c!=K_gamma.
```

Therefore the normalization intersection formula gives

```text
J_c = sum_gamma e_gamma*nu_gamma(c),
sum_gamma e_gamma*n_gamma = m-1,
2*delta(f_c)
  = sum_gamma e_gamma*nu_gamma(c) - m + b_c.    (U1a)
```

The second equality uses `F(0,v)=partial_v f_c(0,v)` and the order-
`m-1` derivative of the transverse row. If `N_gamma=infinity`, then
`phi_gamma=K_gamma*tau^(M*n_gamma)`; `c=K_gamma` is a common local component
and is outside finite-intersection scope, while `c!=K_gamma` contributes
`M*n_gamma`. This is why the adapter must retain critical-value labels and
cannot silently replace a ramified branch by a Morse order.

## Exact controls, including the ramified delta=3 obstruction

The checker covers the following reduced germs:

```text
f=v^2+s^k:                 J=k, m=2, b=gcd(2,k), delta=floor(k/2),
f=v^m/m-s^k*v:             J=m*k, m=m, b=1+gcd(m-1,k),
                            with the complete branch sum over the
                            gcd(m-1,k) branches of F=0,
f=v^4/4-s^2*v:             F=v^3-s^2, s=tau^3, v=tau^2,
                            J=8, m=4, b=2, delta=3.
```

For the last control, `phi=-3*tau^8/4` and `G=-tau^8`; the single polar
branch has `(e,n,N)=(1,3,8)`, so its branch sum gives `J=8` and
`sum(e*n)=3=m-1`. The aggregate formula gives `delta=3`, whereas the invalid
branchwise shortcut `floor(N/2)` gives `4`. Smooth, reducible, repeated-polar,
nonreduced, and forbidden-`s`-component controls are also split in the
checker; only the first three satisfy the finite reduced hypotheses.

## U2: conditional global identity and controls

For a reduced projective closure `Cbar` of a smooth affine fiber, with no
boundary components, normalize its `R` components. Let
`p_a=1-chi(O_Cbar)`, `B=Cbar\\C`, and sum `b_p` over boundary branches. At a
boundary point use the polar of the actual reduced local fiber equation.
For the restriction of an actual nonconstant mate `Q`, let `d_c` be the sum
of projective component degrees. At finite-valued boundary points put
`e_q=ord_q(Q-Q(q))`; at poles put `e_q=-ord_q(Q)`. Write
`E_fin=sum_(finite boundary q)e_q`, and let
`R_aff=sum_(affine q)(e_q-1)`.

Normalization and Riemann–Hurwitz give

```text
sum_j g_j = p_a + R - 1 - sum_p delta_p,
2*sum_j g_j - 2*R
  = -2*d_c + (d_c + E_fin - sum_p b_p) + R_aff.
```

Substitute U1 at each boundary point. The branch counts cancel, yielding

```text
d_c = 2 - 2*p_a + sum_p(J_p-m_p) + E_fin + R_aff.   (U2)
```

For an actual Keller pair with a smooth affine fiber, `R_aff=0` because the
mate has no affine critical point along the fiber. For non-Keller controls,
the correction is load-bearing.

The exact controls are compatible:

```text
P=x,Q=y:       p_a=0, sum(J-m)=-1, E_fin=0, R_aff=0, d_c=1.
xy=1,Q=x^k:    p_a=0, sum(J-m)=-2, E_fin=k, d_c=k
                (curve control, not a Keller pair).
P=x,Q=y^k:     p_a=0, sum(J-m)=-1, E_fin=0, R_aff=k-1, d_c=k.
```

Omitting `R_aff` in the last line falsely returns degree one. A constant mate
restriction is outside the nonconstant-map hypothesis, not a contradiction.
The checker also replays the symbolic elimination of `p_a,R,b_p,delta_p`
and the three controls.

## Comparison and first open implication

This lane does not produce a new JC2 obstruction.

* The branch Euler identity and the ramified control are already recorded in
  R30 notes 44/45 (and the R27 polar-branch review). U1 adds the classical
  aggregate `J-m+b` conversion, but it is an identity for the complete
  reduced germ, not a native restriction.
* R17's reviewed all-row/edge and residue interfaces already retain native
  branch valuations, while their source-to-original-support and residue
  boundaries remain OPEN. U1/U2 do not supply that missing native adapter.
* U2 is a recombination of normalization Euler characteristic and
  Riemann–Hurwitz. It is compatible with the R19 Euler arithmetic and does
  not determine the R19 generic-fiber Euler data, branch counts, or pole
  behavior.
* U2 also reuses exactly the actual-mate boundary data that the OPEN R27
  trace/residue bridge must compute. `E_fin` and `d_c` are not supplied by
  native P-coefficients, and no trace mismatch appears in the controls.

The first open implication is therefore the actual source/mate adapter:
prove reducedness, include every boundary chart and branch, construct the
actual `Q` expansions (including finite limits and poles), and establish the
required generic/special-fiber degree comparison. Until that data yields an
independent native inequality, U1/U2 should be retained as reusable
interfaces, not promoted as a new exclusion mechanism.

## Replay

```text
python3 research/r30-general-polar-rules/check_u1_u2_coupled_geometry.py
python3 research/r30-general-polar-rules/check_uniform_bridge_guidance.py
```

Both are algebraic/curve calibrations only. No PLAN/proof-graph update or
Keller/JC2 claim is made.
