# Coefficient-level audit of the surviving volume-pole profiles

2 October 2026. **Scoped no-go for this coefficient route; UFC_SIGN stays open.**
This note uses the original-plane polynomial extensions of both outputs and the
complete Keller equation. It identifies the first unproved bridge from those
inputs to the desired discrepancy bound. It claims no new source theorem.

## Scope and coordinates

Let `F=(P,Q)` be an actual polynomial Keller pair on the original plane, and
let `E` have one of the surviving profiles in the assigned capsule. Use the
specified `x`-chart, write `u=1/x`, `v=y/x`, let `c` be the closed center's
value of `v`, and put `xi=v-c`, `z=y-cx`. These are polynomial coordinates
`(x,z)` on the original affine plane. On both surviving branches,
`v_E(x)=-M` and `v_E(z)=-(M-rho)<0`: for the unequal-pole branch `c=0` and
`rho=M-beta`; for the equal-pole branch `c!=0` and the assigned `rho<M`.
Thus this coordinate change retains both branches without identifying their
center types.

Since `P,Q` are polynomials on the whole original plane, their homogeneous
expansions in `(x,z)` have the exact form

```text
P(x,z) = sum_{d=0}^D x^d p_d(z/x),    deg(p_d) <= d,
Q(x,z) = sum_{e=0}^N x^e r_e(z/x),    deg(r_e) <= e.
```

After substituting `x=u^-1`, `z=xi/u`, write
`p_d(xi)=sum_{m=0}^d a[d,m] xi^m` and
`r_e(xi)=sum_{n=0}^e b[e,n] xi^n`. These are finite expansions: every
homogeneous degree, every power at the marked center, and every residual
coefficient is retained. In particular no selected branch or neighboring
coefficient is discarded.

## Complete Keller coefficient equations

The coordinate Jacobian is `dx wedge dz = -u^-3 du wedge dxi`, so the exact
Keller equation, with no leading-term truncation, is

```text
P_u Q_xi - P_xi Q_u = -kappa u^-3.
```

Differentiating the full polynomial expansions gives

```text
sum_{k=0}^{D+N} u^(-k-1) S_k(xi) = -kappa u^-3,
S_k(xi) = sum_{d+e=k} [ e p'_d(xi) r_e(xi) - d p_d(xi) r'_e(xi) ].
```

Consequently `S_2(xi)=-kappa` and `S_k(xi)=0` for every `k != 2`.
Equivalently, for every `k` and `ell >= 0`, the complete scalar coefficient
system is

```text
sum_{d+e=k} sum_{m+n=ell+1} (e*m-d*n) a[d,m] b[e,n]
    = -kappa  if (k,ell)=(2,0),
    = 0       otherwise.
```

Terms with an index outside its finite range are zero. This system includes
all cross-degree interactions between the two output polynomials, all
vertical coefficients at `xi=0`, and every residual coefficient. It is the
full polynomial Keller equation in this chart, not just its lowest face.

## First unsupported bridge and gain

The coefficient equations are exact, but the requested conclusion is about
the discrepancy of the particular divisorial valuation `E`. The first
unsupported bridge is:

> Show that the complete coefficient system above, together with the
> valuation conditions `v_E(P)=0` with nonconstant residue and
> `v_E(Q)=-q`, forces `A_E >= 2M` for every allowed infinitely-near branch
> of `E` over `(u,xi)=(0,0)`.

No argument here bounds how cancellations among the `a[d,m]` and `b[e,n]`
interact with the full sequence of centers defining `E`. The coefficient
identities constrain the polynomials globally, while `A_E` depends on that
valuation path. Passing from the identities to a path-independent
inequality would require a new lemma controlling those cancellations; simply
assigning the terms their monomial weights loses the cancellations that make
`P|_E` finite and nonconstant. The equations do not label one vertical or
neighboring branch as the marked valuation, so a branch-specific sign cannot
be inferred from an unmarked sum.

**Quantified gain: none.** This audit establishes no positive lower bound on
`A_E-2M`, nor does it rule out any of the assigned surviving profiles. In
particular it does not sharpen the already reviewed equal-pole degree bound
or the continuation's discrepancy/contact inequalities. It supplies a
complete coefficient target for a future proof and a precise missing bridge,
not a theorem or a finite-check result. It asserts neither that the displayed
coefficient system admits a polynomial solution with the marked data nor
that it excludes one.

## Scope boundary

The result is limited to the coefficient-expansion route for the two specified
branches and the stated original-plane polynomial Keller source. The
polynomial degree restrictions and all residual coefficients are explicit,
but no realization, refutation, or general source exclusion is claimed. The
existing rational full-J controls are not used as polynomial-source evidence.
