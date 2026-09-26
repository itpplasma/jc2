# Full-system split: power branch versus q=1 admission

Disposition: **precise unresolved block after imposing the complete one-chart
system**. The source pair and chart are held fixed throughout. This note does
not claim that the displayed necessary system has a solution.

Fix an unchanged terminal source pair `P,Q` with `J_(x,y)(P,Q)=kappa!=0`
and an actually admitted chart `x=w^q`, `u=w^(-1)`,
`c=w^(q+e)y+beta(w)`, where `q>1`, `e>=1`, and `n=q+e`. Write its source
terminal data as in the preceding reduction:

```text
p=d*h, s=d*k, gcd(h,k)=1, h,k>=2,
a=alpha*rho^h, b=gamma*rho^k,
P=a*y^p+A*y^(p-1)+..., Q=b*y^s+B*y^(s-1)+... .
```

The first lower source Jacobian row is

```text
(s-1)a'B+sA'b-paB'-(p-1)Ab'=0,
d W' + (rho'/rho) W=0,
W=k*A/(alpha*rho^h)-h*B/(gamma*rho^k).
```

Its exact solution split in the source field is:

* If `rho` is not a d-th power in `C[x]`, then `W=0`.
* If `rho=theta^d` in `C[x]` up to a nonzero scalar, then
  `W=c0/theta` for `c0 in C`; both `c0=0` and `c0!=0` remain possible.

This split is compatible as a necessary reduction with, and does not replace,
the full chart constraints. For each unchanged output
`F=sum_(j=0)^D f_j(x)y^j`, those constraints include every actual membership
row and bound

```text
H_(l,F)(w)=sum_(j=l)^D binom(j,l) f_j(w^q)(-beta(w))^(j-l)w^(n*(D-j)),
deg H_(l,F)<=nD, 0<=l<=D,
```

and the complete transformed Jacobian identity

```text
J_(u,c)(P_hat,Q_hat)=-q*kappa*u^(e-1).
```

Equivalently, for every `m>=0`,

```text
sum_(i+j=m+1) [j*A_i'(u)B_j(u)-i*A_i(u)B_j'(u)]
  = -q*kappa*u^(e-1) (m=0), and 0 (m>=1),
```

where `A_i,B_j` are the coefficients of the actual pullbacks in `c`. Their
lowest normalized source-array row is

```text
U_0'V_1-U_1V_0'=q*kappa*w^(-(e+1)),
U_l=w^(-n*p)H_(l,P), V_l=w^(-n*s)H_(l,Q).
```

The first source-row split leaves all intermediate source coefficients in
these `H` mixtures and in the higher determinant rows. In particular it
does not solve/eliminate the full system in either branch: in the nonpower
case one must still test `W=0` together with every `H` and determinant row;
in the power case one must do that separately for `c0=0` and `c0!=0`.
No implication from these necessary equations to an actual q=1 chart has
been proved.

That last point is a field issue on this same pair. The q>1 chart substitutes
`x=w^q`; its coefficient expressions lie in the cover field containing `w`,
whereas the source coefficient field is `C(x)=C(w^q)`. Neither the source
lower-row split nor the chart determinant rows puts `w` in `C(x)` or supplies
the distinct q=1 membership equations. Thus “rho is a d-th power” and “this
same pair admits q=1” are independent questions here; neither branch of the
source dichotomy establishes the latter.

**Exact block:** the full same-pair H/J system is now stated alongside the
source split, but there is no elimination in either source branch, no full
compatible-array example, and no source-field argument proving q=1
admission. Resolving any one of these requires a new identity involving the
intermediate rows or an independent q=1 admission theorem for this unchanged
pair. The q>1 source/cover fields, beta, and chart parameters have not been
changed. No status promotion follows.
