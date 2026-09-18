# R27-A — the simple trace coefficient is a raw fibre residue

18 September 2026. **OPEN — controller derivation awaiting independent review.** Terminal verdict: **JC2 OPEN**.

This packet sharpens packets 05–06. For the **simple-pole coefficient** one does not need Puiseux roots, a Weierstrass factor, or even the quotient-algebra inverse. The complete coefficient attached to one face-root cluster is a local residue of the reciprocal of the literal RNS fibre polynomial.

This also exposes a stronger negative control: after forgetting the distinct target pole locations, the sum of the simple coefficients over all face-root clusters is identically zero at **every** post-face order, not only at the threshold `j=0`.

## 1. Raw chart polynomial

Keep the R22 chart

```text
Phi(X,tau;p)=C(X)^r + sum_(nu>=1) phi_nu(X,p) tau^nu,
```

with the parameter entering literally as

```text
-p tau^delta,
delta=B*d0-n>0.
```

For the RNS rectangle,

```text
deg_X Phi = r*u >= 2
```

and the leading `X` coefficient is already nonzero at `tau=0`, so the degree does not jump in the formal deformation.

Fix a root `alpha` of `C`, of multiplicity `mu`. Let the `K=r*mu` roots of `Phi=0` converging to `alpha` be `X_i(tau,p)` in a splitting field. Define

```text
S_alpha(tau,p)
 = sum_(i in alpha-cluster) 1/Phi_X(X_i,tau;p).             (1)
```

Packet 05 computed this quantity through the Weierstrass algebra.

## 2. Local residue identity

For generic `tau,p`, the one-form

```text
dX/Phi(X,tau;p)
```

has simple poles at the roots `X_i`, with residue `1/Phi_X(X_i)`. Summing the poles that converge to `alpha` and then expanding formally at `tau=0` gives

```text
boxed:
S_alpha(tau,p)
 = Res_(X=alpha) dX/Phi(X,tau;p).                           (2)
```

Here the right-hand side means coefficientwise formal residue after expanding `Phi^{-1}` in `tau`. Equation `(2)` is equivalent to the packet-05 Lagrange formula but is directly expressed in the original chart polynomial.

Consequently, if

```text
H_j(X,p) := [tau^j] 1/Phi(X,tau;p),                         (3)
```

then

```text
boxed:
[tau^j] S_alpha
 = Res_(X=alpha) H_j(X,p) dX.                              (4)
```

Combining `(4)` with packet 05 gives the simple trace coefficient

```text
boxed:
C_(ell,alpha)
 = -kappa*B Res_(X=alpha) H_(j_ell)(X,p) dX,

j_ell=(ell+1)B-A-delta.                                    (5)
```

Thus the first simple finite-escape coefficient is a **literal native residue functional of the P-side chart polynomial**.

## 3. Exact reciprocal recurrence

Write

```text
Phi=C^r + phi_1 tau + phi_2 tau^2 + ... .
```

The coefficients `(3)` satisfy the finite recurrence

```text
H_0=C^(-r),

boxed:
H_j=-C^(-r) sum_(nu=1)^j phi_nu H_(j-nu).                  (6)
```

The first terms are

```text
H_1 = -phi_1/C^(2r),

H_2 = phi_1^2/C^(3r) - phi_2/C^(2r).                       (7)
```

At the first parameter order, because `Phi` contains `-p tau^delta`, the `p`-linear contribution is

```text
[p] H_delta = C^(-2r).                                     (8)
```

More generally `(6)` immediately gives

```text
deg_p H_j <= floor(j/delta),                               (9)
```

recovering packet 05's degree bound without Newton–Puiseux or Weierstrass division.

This is the implementation to use for a `mu=1` cluster: compute `H_j` from the actual native chart rows `phi_nu`, take one rational-function residue at `alpha`, and only then compare with the degree-`r` target orbit.

## 4. Global conservation at every order

Sum `(2)` over **all** roots of `C`. These clusters account for all `r*u` roots of `Phi` because `deg_X Phi=r*u` is fixed. The sum is therefore the sum of all finite residues of `dX/Phi`.

At infinity,

```text
dX/Phi = O(X^(-r*u)) dX,
```

and `r*u>=2`, hence the residue at infinity is zero. Therefore

```text
boxed:
sum_(C(alpha)=0) S_alpha(tau,p)=0                         (10)
```

identically as a formal series. Coefficientwise,

```text
boxed:
sum_(C(alpha)=0) Res_alpha H_j dX = 0
for every j>=0.                                            (11)
```

Combining with `(5)`, whenever one compares the same simple-pole layer across all face-root clusters,

```text
boxed:
sum_alpha C_(ell,alpha)=0.                                (12)
```

This strictly strengthens packet 06's `j=0` observation. The threshold case is merely `H_0=C^{-r}`; the cancellation is structural at every order.

If the toric zero root is separated, then for every `j`

```text
sum_(alpha!=0) C_(ell,alpha)
 = kappa*B Res_(X=0) H_j(X,p)dX.                           (13)
```

So an aggregate over all nonzero roots is always coupled exactly to the zero-root cluster.

### Important scope

Equation `(12)` does **not** say the rational finite-target trace contribution vanishes. The terms have different pole locations `D=b_alpha(p)` and possibly different target-orbit denominators. It says only that discarding those locations and summing the simple coefficients produces a tautological conserved scalar.

Therefore any R27 argument that collapses all finite target punctures to one unlabelled scalar before using their target geometry has thrown away precisely the information the lane needs.

## 5. Cluster-root derivative interpretation

Because the parameter occurs as `-p tau^delta`, implicit differentiation of

```text
Phi(X_i,tau;p)=0
```

gives

```text
partial_p X_i = tau^delta/Phi_X(X_i).                      (14)
```

Hence

```text
boxed:
S_alpha
 = tau^(-delta) partial_p sum_(i in alpha-cluster) X_i.    (15)
```

If the local Weierstrass factor is

```text
W=z^K+w_1(tau,p)z^(K-1)+...,
```

then `sum_i z_i=-w_1`, so

```text
boxed:
S_alpha = -tau^(-delta) partial_p w_1.                     (16)
```

Equations `(2)` and `(16)` identify the same scalar in two useful bases:

- `(2)` is best for consuming literal native RNS rows;
- `(16)` is best for finite-algebra/orbit computations.

## 6. Consequence for the live strategy

There are now two distinct cases.

### `mu=1`

The reviewed R23 adapter says the cluster carries one target orbit of degree `r`. The simple coefficient for that orbit can be computed directly from `(5)` using the raw native `phi_nu`; no Puiseux expansion and no cluster factorization are needed. The exact next test is whether the resulting numerator over the degree-`r` target orbit violates Chau-compatible `p`-degree/support after the actual coupled P/Q rows are imposed.

### `mu>1`

The scalar `(5)` gives only the **total cluster** simple coefficient and may mix several Chau-compatible target orbits. Use packet 06's full resolvent/norm before factorization. Do not attempt to infer orbit separation from `(12)` or `(16)`.

In both cases, the all-cluster simple-scalar sum `(12)` is retired as a producer.

## 7. Exact checker

`check_raw_fibre_residue.py` verifies on an exact symbolic deformation that:

- recurrence `(6)` equals direct reciprocal expansion;
- local residues at all face roots sum to zero through several orders;
- the first `p` dependence occurs at `j=delta` and `deg_p H_j<=floor(j/delta)`;
- the threshold coefficient agrees with `Res(dX/C^r)`.

## 8. Scope

Established here at controller/OPEN scope:

```text
S_alpha = Res_alpha(dX/Phi),
C_(ell,alpha)=-kappa B Res_alpha H_(j_ell)dX,
H_j obeys the reciprocal recurrence,
sum_alpha [tau^j]S_alpha=0 for every j,
S_alpha=tau^(-delta) partial_p(sum cluster roots).
```

Not established:

- vanishing of an individual cluster coefficient;
- incompatibility with a degree-`m*r` target orbit;
- a coupled P/Q restriction beyond the currently known native rows;
- JC2.
