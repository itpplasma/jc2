# R27-A — cluster resolvent kernel and the exact-threshold residue collapse

18 September 2026. **OPEN — controller derivation awaiting independent review.** Terminal verdict: **JC2 OPEN**.

This packet continues `05-cluster-trace-without-puiseux.md`. It does two things.

1. It replaces branch-by-branch Puiseux summation by one exact computation in the finite cluster algebra. The full finite-target trace contribution can be obtained from a single inverse modulo the Weierstrass polynomial, before target orbits are separated.
2. It identifies a genuine negative control at the first exact visibility threshold. When the packet-05 index `j_ell` is zero, the cluster coefficient is literally a residue of `dX/C(X)^r`; summing over all face roots gives zero by the global residue theorem. That aggregate scalar is therefore not a new universal constraint.

The point is tactical: retain the full target variable through the quotient-algebra computation and compare the resulting denominator/numerator with Chau only afterwards. Do not spend another wave expanding individual branches merely to reassemble the same symmetric rational function.

## 1. Local cluster algebra

Use the R22/R27 notation at a nonzero root `alpha` of the first-face factor `C` of multiplicity `mu`. Put `z=X-alpha` and write the local factorization

```text
Phi(alpha+z,tau;p) = W(z,tau;p) U(z,tau;p),
```

where

```text
K = deg_z W = r*mu,
W(z,0;p)=z^K,
U(0,0;p) != 0.
```

Let `Q_c(z,tau;p)` denote the chart expression of `Q` restricted to the same local algebra. It can be Laurent in `tau`; this is harmless because the R22 theorem separately proves that `Q_c` has a finite limit on every normalized split branch.

Work over the coefficient field `C(p,D)((tau))`, where `D` is an independent target coordinate. In the finite algebra

```text
A = C(p,D)((tau))[z]/(W)
```

define the unique representative of degree `<K`

```text
R_D(z,tau;p)
  = rem_W( 1 / ( U(z,tau;p) * (Q_c(z,tau;p)-D) ) ).       (1)
```

Equivalently,

```text
U (Q_c-D) R_D = 1 mod W.                                  (2)
```

For generic data the inverse exists; as a rational function in `D` the identity then extends algebraically to the required coefficient field.

## 2. Exact cluster resolvent identity

Let `z_1,...,z_K` be the roots of `W` in a splitting field, counted with multiplicity after generic separation. Since on `W=0`

```text
Phi_z(z_i)=U(z_i) W_z(z_i),
```

Lagrange interpolation gives, for every polynomial representative `R` of degree `<K`,

```text
[z^(K-1)] R = sum_i R(z_i)/W_z(z_i).
```

Apply this to `(1)`. Then

```text
boxed:
sum_i 1/( Phi_z(z_i) * (Q_i-D) )
  = [z^(K-1)] R_D.                                        (3)
```

This is the target-variable version of packet 05. The earlier scalar

```text
S=[z^(K-1)](U^(-1) mod W)
```

is recovered from the expansion of `(3)` at `D=infinity`.

No Puiseux factorization and no target-orbit partition enter `(3)`.

## 3. Full finite-cluster trace contribution

Retain the exact R22 chart identity. With

```text
m0 = A - n + B*(d0-1) - 1,
```

where `d0=rv` is the source chart degree used in R22 (not the target variable `D`), one has on a branch

```text
dQ/dtau = -kappa*B*tau^m0 / Phi_z.
```

For `f=y^ell=tau^(-ell*B)`, the contribution of this complete cluster to the finite part of the trace identity is therefore

```text
F_ell(p,D)
 := - sum_i Res_(tau=0) y_i^ell dQ_i/(Q_i-D)

 = kappa*B * Res_(tau=0)
     tau^(m0-ell*B)
     [z^(K-1)] R_D(z,tau;p) dtau.                         (4)
```

Thus the **entire rational principal part** contributed by the cluster is obtained by:

1. one inverse modulo `W`;
2. one top `z`-coefficient;
3. one `tau` residue.

For `mu>1`, this is strictly better than separating the `K=r*mu` source roots first. The target-orbit factors can be read from the denominator of the final rational function only after the coupled cluster calculation has been performed.

## 4. Denominator is the cluster target norm

Define

```text
N_tau(p,D)
 = Norm_(A/C(p,D)((tau))) (D-Q_c)
 = Res_z(W, D-Q_c)                                         (5)
```

up to the conventional leading-unit factor. Every coefficient of the inverse in `(1)` has denominator dividing a power of `(5)`. At `tau=0`, its irreducible factors in `C(p)[D]` are exactly the candidate target-value orbit polynomials of the cluster, with multiplicities before square-free reduction.

Taking a `tau` coefficient can raise powers of these factors. The R27 packet-02 branchwise estimate still bounds the final pole order by

```text
floor(ell*B/(q+A-B)) <= floor(ell*u/(v-u)).                (6)
```

So `(4)` and `(5)` separate the two tasks cleanly:

- the finite cluster algebra computes the exact numerator and denominator;
- the R22 valuation theorem bounds how singular the coefficient extraction may become.

This gives a direct implementation target for arbitrary `mu`.

## 5. Kummer monodromy survives the resolvent calculation

The resolvent must not manufacture a graph. The exact Kummer control checks this.

Take

```text
W=z^r-p,
Q_c=z^s,
U=1,
gcd(r,s)=1.
```

Then

```text
N(p,D)=D^r-p^s.                                            (7)
```

Let `u0` be the inverse of `s` modulo `r`, `1<=u0<r`, and write

```text
s*u0 + r*v0 = 1.
```

Direct inversion modulo `z^r-p` gives

```text
boxed:
[z^(r-1)] (z^s-D)^(-1)
 = - p^(s+v0-1) D^(u0-1)/(D^r-p^s).                       (8)
```

Hence the quotient-algebra kernel retains exactly the allowed degree-`r` Kummer target orbit. It does not collapse monodromy and is therefore compatible with the R22 hostile control.

The checker verifies `(8)` for several coprime `(r,s)` and verifies the inverse directly modulo `W`.

## 6. The exact-threshold coefficient is a face residue

Packet 05 gives, for a root `alpha` of multiplicity `mu`,

```text
C_(ell,alpha)
 = -kappa*B [tau^j_ell] S,

j_ell=(ell+1)B-A-delta.                                   (9)
```

At the exact threshold `j_ell=0`, write

```text
C(alpha+z)=z^mu D_alpha(z),
D_alpha(0)!=0.
```

Since `K=r*mu`, packet 05 becomes

```text
C_(ell,alpha)
 = -kappa*B [z^(r*mu-1)] D_alpha(z)^(-r).                 (10)
```

But

```text
1/C(alpha+z)^r
 = z^(-r*mu) D_alpha(z)^(-r),
```

so the coefficient in `(10)` is exactly the local residue:

```text
boxed:
C_(ell,alpha)
 = -kappa*B Res_(X=alpha) dX/C(X)^r.                      (11)
```

This is an exact identification, not a degree estimate.

## 7. Global cancellation of the threshold aggregate

Sum `(11)` over all finite roots of `C`. Because `deg C=u>=1` and `r>1`,

```text
dX/C(X)^r = O(X^(-r*u)) dX
```

at infinity, hence its residue at infinity is zero. The global residue theorem gives

```text
boxed:
sum_(C(alpha)=0) C_(ell,alpha) = 0.                       (12)
```

If the toric zero root is separated from the nonzero roots, then

```text
boxed:
sum_(alpha!=0) C_(ell,alpha)
 = kappa*B Res_(X=0) dX/C(X)^r.                           (13)
```

Thus the `j_ell=0` **all-cluster aggregate is already an exact residue identity**. It cannot by itself be the new R27 universal constraint. The nonzero-root aggregate is not free either: it is exactly coupled to the zero-root contribution.

This is the kill result for the naive threshold-scalar version of Step 2, not for the trace-residue lane as a whole. The full rational function `(4)` still contains orbit-resolved denominator and numerator information, and `j_ell>0` introduces genuine post-face data.

## 8. Revised highest-leverage calculation

The next calculation should no longer be “expand every Puiseux branch, then sum an orbit.” Instead:

1. construct the literal RNS `W,U,Q_c` at one live split cluster;
2. compute `R_D` from `(2)` only to the `tau` order needed by the first visible `ell`;
3. form `F_ell(p,D)` from `(4)` and the norm `N_tau(p,D)` from `(5)` simultaneously;
4. factor the limiting `D`-denominator over `C(p)` only at the end and compare every irreducible factor with Chau's allowed `(m*r,m*s)` component degrees;
5. if the first visible coefficient has `j_ell=0`, treat `(12)` as a hostile control and inspect either the component-resolved numerator or the first `j_ell>0` coefficient rather than claiming a new aggregate constraint;
6. replay the Kummer model before promoting any graph/degree conclusion.

For `mu>1`, this directly attacks the part that packet 05 left open: how the total cluster splits into target orbits. The norm/resultant carries that partition algebraically without requiring a prior Puiseux classification.

## 9. Scope

Established here at controller/OPEN scope:

```text
finite cluster trace = one quotient-algebra resolvent residue;
target denominator = cluster norm/resultant;
Kummer degree-r monodromy survives exactly;
j_ell=0 cluster coefficient = -kappa*B*Res(dX/C^r);
all-root j_ell=0 aggregate = 0.
```

Not established:

- any incompatibility between the resolvent numerator and Chau's component theorem;
- any exclusion of a target orbit of degree `m*r`;
- any all-RNS theorem;
- JC2.

The new computation changes the implementation and kills one tempting aggregate scalar, but the terminal problem remains open.
