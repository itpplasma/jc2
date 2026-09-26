# Corrected membership row: fixed-profile exclusion does not follow

26 September 2026. Consumer `W16_INTEGRALITY`. This is a scoped audit of the
claimed empty fiber for `d=1, p=2, q=3, deg(r)=3`. It identifies a formula
error in the exclusion; it neither constructs a source pair nor decides the
corrected full-array system.

## Exact row from the strict-membership contract

The governing formula in
`research/jobs/W16/strict-delta-one/strict-membership/result.md` is

```text
H^Q_j(u)=sum_(ell=j)^q (-1)^(ell-j)*binom(ell,j)
                    *u^(2*ell+j)*b_ell(1/u) in C[u].
```

For `q=3`, the ordinary coefficients are `b_2=B1` and `b_3=B0`. Therefore
the `j=2` row is

```text
H^Q_2 = u^6*B1(1/u) - 3*u^8*B0(1/u) in C[u],
```

not `u^4*B1(1/u)-3*u^8*B0(1/u)` as transcribed in
`worker-w16-rootwise-20260926/full-array-cut.md` and the subsequent
`worker-w16-rootwise-followup-20260926/result.md`.

## Effect on the claimed contradiction

Let `rho` be the nonzero leading coefficient of the cubic `r`. The correct
`H^P_1 = u^3*A1(1/u)-2*u^5*A0(1/u)` row forces
`deg(A1)=4` and `lc(A1)=2*alpha*rho^2`. The unchanged R1 row
`2*A0*B1=3*B0*A1`, with `A0=alpha*r^2`, `B0=beta*r^3`, then forces
`deg(B1)=7` and `lc(B1)=3*beta*rho^3=3*lc(B0)`.

In the correct `H^Q_2`, both highest terms have exponent `u^-1`, and their
coefficient is `lc(B1)-3*lc(B0)=0`. All lower-degree terms have nonnegative
exponents. Thus this row is polynomial and supplies no separator. The
claimed uncancellable `u^-3` term exists only for the incorrect `u^4*B1`
row.

## Remaining bridge

The degree-`3d` local congruences and hatted-infinity condition may produce
the stated global affine image at layer two, but this corrected row does not
show that any point extends to one common polynomial `P,Q` satisfying all
later R/J rows, every literal membership row, polynomial termination, and
the retained low endpoint. Those same-array constraints still need a new
separator or an exact compatible completion. The advertised fixed
`d=1,p=2,q=3,deg(r)=3` full-array exclusion is unsupported until that
remaining system is resolved; no q>1 or source/cover transfer is made.
