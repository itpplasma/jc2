# Next exact source row after the W split

Disposition: **precise unresolved row; no branch exclusion**. Keep the same
unchanged source pair, actual q>1 chart, source/cover fields, and notation
`P=a y^p+A y^(p-1)+A2 y^(p-2)+...`,
`Q=b y^s+B y^(s-1)+B2 y^(s-2)+...` as in
`full-system-branch-audit-20260926.md`.

The coefficient of `y^(p+s-3)` in the source identity `J(P,Q)=kappa` is
forced to vanish. Directly expanding `P_x Q_y-P_y Q_x`, the exact row is

```text
(s-2)a' B2 + (s-1)A' B + s A2' b
       - p a B2' - (p-1)A B' - (p-2)A2 b' = 0.       (L2)
```

This follows by grouping the three index pairs `(i,j)=(0,2),(1,1),(2,0)`
in source coefficients `a_i y^(p-i), b_j y^(s-j)`. Since `p=dh,s=dk`
with `d>=3` and `h,k>=2`, `p+s-3>0`, so the constant Jacobian contributes
zero. No chart coordinate enters (L2).

On the nonpower branch, the prior row imposes
`k A/(alpha rho^h)=h B/(gamma rho^k)`; on the power branch it gives
`W=c0/theta`, with both `c0=0` and `c0!=0` open. Substituting either
condition into (L2) leaves the new independent source coefficients `A2,B2`
and their derivatives. I derive no forced identity eliminating either
branch. Moreover (L2) alone does not test the actual chart: it must still
hold on the same arrays as every H membership bound and the determinant
tower, including `U0' V1-U1 V0'=q*kappa*w^(-(e+1))`.

**First unforced implication:** no implication from the first-row W split
plus (L2), together with the presently stated terminal data, forces a
contradiction with the complete H/J system. In particular, these source
rows do not establish q=1 chart admission. The full-system unresolved
question is whether the actual H mixtures and all determinant rows force
additional constraints on `A2,B2,...` that exclude either W branch.

**Hostile control:** the preceding audit's `rho=x^3`, `d=3,h=2,k=3`,
`A=B=0` top-two-coefficient control has `W=0` while satisfying the first
lower row; its `A=x^5/3,B=0` control has `W=1/x` and satisfies the power
branch differential equation. Neither was claimed to extend to a Keller
pair or the actual H/J system. Thus neither branch may be removed by citing
only the first row; (L2) is the exact next required source test. These
controls are deliberately not represented as full-system witnesses.

No q=1-to-q>1 transfer or source/cover field change is used. No status
promotion follows.
