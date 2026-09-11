# Universal two-sided defect escape by the scalar row

12 September 2026. AUTHOR PROOF; independent review pending. Original
unrestricted JC2 remains OPEN.

The universal scalar convolution forces every defect of degree at least two
to escape on both sides of the square-core convolution by a finite depth. This
is a conditional degree-loss mechanism: any independent one-sided stability
theorem would force the defect degree down to at most one.

## 1. Setup

At a saturated balance let `D` divide all four leading coefficients

    h0=G, n0=n, q0=q, r0=r.                              (1)

Put `k=5delta-3rho`. The scalar integral is

    F=sum_(i+j=k)(rho+i-2delta)n_iq_j
       -2sum_(i+j=k)(i-delta)h_ir_j=cw+c0, c!=0.        (2)

## 2. Left and right stability both fail

Suppose first that

    D|n_i and D|h_i for every 0<=i<=k.                  (3)

Every summand in (2) is then divisible by `D`, so `D|F`. If `deg D>=2`, this
is impossible because `F` is a nonzero affine polynomial. Therefore there is
an index `i<=k` at which at least one of `n_i,h_i` escapes `D`.

The symmetric argument starts from

    D|q_j and D|r_j for every 0<=j<=k.                  (4)

It again gives `D|F`, hence is impossible when `deg D>=2`. Thus some right
coefficient `q_j` or `r_j` also escapes by depth `k`.

**Two-sided escape theorem.** Every saturated balance with `deg D>=2` has
both a left escape among `(n_i,h_i)` and a right escape among `(q_j,r_j)` by
relative scalar depth `k=5delta-3rho`. Vanishing coefficients count as
divisible by `D`; no zero stratum is removed.

## 3. Conditional degree loss

If a separate endpoint, support, or deformation theorem proves either
one-sided stability (3) or (4) through scalar depth, then necessarily

    **deg D<=1.**                                       (5)

On the primitive factor lattice `deg D=h-3m`, this deletes every lattice point
with `h-3m>=2`. The missing implication is precisely such a one-sided
stability theorem; source character alone does not supply it because the
affine scalar carrier has the permitted coordinate character.

This theorem does not assert stability and therefore does not close a balance.
It replaces an unspecified higher-jet obstruction by two explicit finite
escape events that every survivor must exhibit.
