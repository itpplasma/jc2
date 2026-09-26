# Support regimes for the next two c2 cuts

26 September 2026. **Exact support narrowing; full-array verdict remains open.**
The cuts at `m2=w+2=dL+4` and `m3=w+3=dL+5` have a sharper support
classification than the index-conditional statement in the prior coefficient
system. For all coprime `h,k>=3`, both cut coefficients lie beyond both
polynomial degrees. Their same-pair power/Jacobian equations then force two
successive lower-prefix power and Jacobian coefficients to vanish. When one
exponent is 2, one array is still forced to vanish at both cuts for all but
`(h,k)=(2,3),(3,2)`; those exceptional pairs have one forced zero at `m3`
when `d=4`. This does not yet show the resulting prefix equations conflict
with the remaining R/J/H rows.

## Exact elimination when both arrays are out of support

Keep the notation of the cited c2 packet, `L=hk-h-k`,
`p=dh`, `q=dk`, and `r'=h b_0^(h-1)b_0'-k a_0^(k-1)a_0' != 0`. At either
`m in {m2,m3}`, the cut formulas are

```text
r'*a_m = F_m = -a_0'*ell_m + (h/m)*b_0^(h-1)*j_m,
r'*b_m = G_m = -b_0'*ell_m + (k/m)*a_0^(k-1)*j_m.
```

If `m>p,q`, support gives `a_m=b_m=0`, hence `F_m=G_m=0`. The determinant
of this two-equation system in `(ell_m,j_m)` is `r'/m`; because `r'!=0`,
this is equivalent to

```text
ell_m=0,   j_m=0.                                  (S_m)
```

For `h,k>=3`, `L>=h` and `L>=k`: for example
`L-h=(h-1)k-2h >= h-3 >= 0` when `k>=3`, and symmetrically for `L-k`.
Thus `m2,m3>p,q` for every allowed `d`. The next-two-cut problem in this
whole exponent region reduces to the four simultaneous prefix equations
`ell_(w+2)=j_(w+2)=ell_(w+3)=j_(w+3)=0`, together with every earlier R/J row
and all reversed-H equations. Since `j_(m3)` includes coefficients through `m3-1=m2`, the second cut
uses the coefficient fixed at the first cut. This is a consecutive same-array
constraint, not an independent cut array.

## Exponent-2 support regimes

Coprimality makes the other exponent odd. If `h=2,k>=5`, then `L=k-2`, so
`L>=h` and `L<k`; consequently `m2,m3>p` while both remain within the Q
support. Each cut therefore imposes `F_m=0` and fixes `b_m=G_m/r'`. The
case `k=2,h>=5` is symmetric: `m2,m3>q`, impose `G_m=0`, and fix
`a_m=F_m/r'`.

For `(h,k)=(2,3)`, `L=1`: with `d>=6`, both cuts are within both supports;
with `d=4`, `m2=p=8` and `m3=9>p` while both remain within Q support. Thus
only at `d=4` does the second cut impose the extra zero equation
`F_(m3)=0`. The symmetric `(3,2),d=4` case imposes `G_(m3)=0` because
`m2=q=8,m3=9>q` and the A support contains both cuts. These boundary cases
must use exact `>` support tests; replacing them with `>=` would incorrectly
zero the coefficient at the top degree.

Here is the exact H-coeff insertion after this support split. For an equation
indexed by `F,j,e`, `0<=j<N`, `1<=e<=N-j`, its cut-index contribution is
`(-1)^(m-j)*binom(m,j)*[s^(2*m+j+e)]a_m` for `P` and the same expression
with `b_m` for `Q` (only when `j<=m<=N`). If both supports are exceeded, both
contributions vanish at each cut. If just `p` is exceeded, the P contribution
vanishes and the Q contribution is exactly

```text
(-1)^(m-j)*binom(m,j)*[s^(2*m+j+e)](G_m/r'),
```

where `G_m` is the numerator from the full same-pair cut. The `q`-exceeded
case is symmetric with `F_m/r'` in the P row. This applies also to the one
boundary cut `m3` for `(2,3),d=4` or `(3,2),d=4`; at `m2` the coefficient at
the top degree is retained. All other terms in every H-coeff row remain.
The complete reversed power identity `B^h-A^k=z^D G` and complete Jacobian
identity (J) still impose all their rows on the same arrays, including the
coefficients later than `m3`; no row is replaced by an independent cut array.

This classification does not solve or contradict the augmented ideal. The
precise remaining task is to eliminate that full ideal, now using (S_m) for
`h,k>=3`, one linear numerator condition per cut for exponent-2
nonexceptional pairs, and the stated boundary cases. No solvability,
incompatibility, or W16/JC2 conclusion is claimed.

## Provenance

Inputs are the dispatched job's frozen base packet, its first-support-cut
continuation, and the current exact next-two-cut result. Their hashes and the
worktree base are recorded in `freeze.json`. This is an uncommitted scoped
artifact; no shared state or older evidence was changed.
