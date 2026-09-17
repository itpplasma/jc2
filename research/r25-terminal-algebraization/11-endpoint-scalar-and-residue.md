# R25 endpoint scalar and exact residue normalization

17 September 2026. **AUTHOR-PROOF.** Terminal verdict **OPEN**.

This note combines the R24 endpoint Bezout identity with the selected-component
pullback of note 10. It removes the last free scalar from the first transverse
coefficient (once the terminal target equation is fixed) and checks the result
against the exact ramification/residue formula.

## 1. The endpoint coefficient is not free

Put

```text
n=delta-1,
A=W^2,
B=beta W^3+bW,
A_n=a_*,
B_n=(3/2) beta a_* W.
```

The R24 immersed endpoint identity is

```text
A_n B'-B_n A'=kappa/(n alpha).                         (1)
```

Here

```text
A'=2W,
B'=3 beta W^2+b,
```

so the left side of (1) is exactly

```text
a_* b.                                                 (2)
```

Therefore

```text
a_* b = kappa/(n alpha).                               (3)
```

In particular the nonvanishing assumptions on `a_*` and `b` are mutually
consistent with the Keller endpoint and their product is fixed.

## 2. Canonical selected-component and full-companion coefficients

Note 10 proved, for

```text
g(W)=beta W^2+b,
d_i(X,Y)=Y^2-X(beta X+b)^2,
```

that

```text
d_i(P,Q)=-a_* b g(W)t^n+O(t^(n+1)).
```

Using (3), this sharpens to

```text
d_i(P,Q)
 =-[kappa/(n alpha)] g(W)t^n+O(t^(n+1)).               (4)
```

For the fixed reduced nonproper equation `d=d_i*d_rest`, put

```text
R_i(W)=d_rest(A(W),B(W)).
```

Then

```text
d(P,Q)
 =-[kappa/(n alpha)] g(W)R_i(W)t^n+O(t^(n+1)).         (5)
```

Thus the raw retained-companion coefficient induced by this fixed target
polynomial is exactly

```text
h_j^raw(W)=-[kappa/(n alpha)] g(W)R_i(W).              (6)
```

This is stronger than an unspecified nonzero scalar multiple.

## 3. Exact residue cross-check

On the selected normalization, the target hypersurface residue for the fixed
product equation `d=d_i*d_rest` is

```text
eta = Res_(D_i)(dX wedge dY / d)
    = dW/[g(W)R_i(W)].                                 (7)
```

Indeed `d_(i,Y)=2Y`, `dX=2W dW`, and on `D_i`,
`Y=Wg`, while the other factor restricts to `R_i`.

The terminal source Jacobian is

```text
J_(t,W)(P,Q)
 =[kappa/alpha]t^(n-1)+O(t^n).                         (8)
```

Dividing (8) by (5) gives

```text
F^*(dX wedge dY/d)
 =-n (dt/t) wedge dW/[g(W)R_i(W)] + regular.           (9)
```

Therefore the residue along the source boundary is, up to the orientation sign,
exactly

```text
n eta.                                                  (10)
```

This is precisely the generic ramification factor for the already computed
index

```text
e_j=n=delta-1.
```

So the R24 endpoint Bezout scalar, the R25 selected-component pullback, and the
full conductor-companion residue theorem agree with no adjustable local factor.

## 4. Strategic consequence

The entire **first transverse conductor layer is now internally saturated**:

- the boundary ramification index is exact;
- the selected-component coefficient is exact;
- the full companion coefficient is exact for the fixed reduced target equation;
- the target residue pulls back with exactly the required ramification factor;
- in the unit-`K` branch, note 10's explicit conductor lift forces the observed
  `1/3` interior/boundary deformation ratio.

Hence another attempt to obtain JC2 from a first-order conductor scalar or
residue mismatch will only rederive these compatible identities. A new producer
must use either

1. the **global** geometry of an additional component through the node
   (`d_rest(omega^2,0)=0`), including projective intersection at the common
   point at infinity; or
2. a genuinely **higher-order, scaling-invariant** jet in the isolated-node
   case.

No polynomial inverse and no polynomial Keller counterexample follows here.
