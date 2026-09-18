# R27-A — cluster-summed simple trace coefficient without Puiseux

18 September 2026. **OPEN — controller derivation awaiting independent review.** Terminal verdict: **JC2 OPEN**.

Packet 03 expresses each branch's simple-pole trace coefficient through one Puiseux coefficient. Packet 04 shows that local data alone leave that coefficient free. This packet adds the first genuinely cluster-symmetric/native calculation: the sum over a complete repeated-face source cluster can be computed directly from the local Weierstrass factor, without solving any Puiseux branch.

For multiplicity `mu=1`, R22 proves that the whole `r`-sheet source cluster is one target orbit. In that case the formula below computes the leading `d`-coefficient of the orbit numerator requested in `PLAN.md` Step 2.

## 1. Exact differential in the base parameter `tau`

Keep the R22 notation

```text
d=r v,
n=A r u,
delta=B d-n=r(Bv-Au)>0,
Phi(X,tau;p)=Phi_0(X,tau)-p tau^delta.
```

On every branch of `Phi=0`, packet R22-01 gives after normalization `tau=sigma^e`

```text
dQ/dsigma
 = -kappa e B sigma^[eA-1-e(n-B(d-1))]/Phi_X.
```

Dividing by `dtau/dsigma=e sigma^(e-1)` gives an identity before choosing a normalized branch:

```text
boxed:
dQ/dtau
 = -kappa B tau^[A-n+B(d-1)-1]/Phi_X.          (1)
```

The numerator in `(1)` is independent of `X`.

## 2. Weierstrass factor of one repeated-face cluster

Let `alpha!=0` be a root of `C(X)` of multiplicity `mu`, and put

```text
K=r mu,
z=X-alpha.
```

In the complete local ring at `(z,tau)=(0,0)`, factor uniquely

```text
Phi(alpha+z,tau;p)=W(z,tau;p) U(z,tau;p),       (2)
```

where `W` is monic of degree `K` in `z` and `U` is a unit. At `tau=0`, write

```text
C(alpha+z)=z^mu D(z),   D(0)!=0.
```

Then

```text
W(z,0;p)=z^K,
U(z,0;p)=D(z)^r.                                 (3)
```

Let `R(z,tau;p)` be the unique polynomial of `z`-degree `<K` representing `U^(-1)` modulo `W`, and define

```text
S(tau,p)=[z^(K-1)] R(z,tau;p).                  (4)
```

## 3. Lagrange trace identity

Over a splitting field let `z_1,...,z_K` be the roots of `W`. On `W=0`,

```text
Phi_X=W_z U.
```

For any monic separable degree-`K` polynomial `W` and any polynomial `R` of degree `<K`, Lagrange interpolation gives

```text
sum_i R(z_i)/W_z(z_i)=[z^(K-1)]R.               (5)
```

Since `R(z_i)=1/U(z_i)`, equations `(4)`--`(5)` give the exact cluster trace

```text
boxed:
sum_i 1/Phi_X(z_i,tau;p)=S(tau,p).             (6)
```

This identity is symmetric in all source sheets and remains valid after the Puiseux roots split into ramified normalized branches.

## 4. Sum of the simple trace coefficients

Let `ell>=1` be the coordinate power in `y^ell`. Because `y=tau^(-B)`, equations `(1)` and `(6)`, together with the residue/trace identity for finite extensions of one-variable local fields, give

```text
C_ell
 := sum_(gamma in cluster) Res_gamma(y^ell dQ)
 = -kappa B Res_(tau=0)
     tau^[A-n+B(d-1)-1-ell B] S(tau,p) dtau.    (7)
```

Set

```text
j_ell
 = (ell+1)B-A-delta.                            (8)
```

Then `(7)` becomes

```text
boxed:
C_ell=-kappa B [tau^j_ell] S(tau,p),            (9)
```

with the convention that a negative-index coefficient is zero.

Consequences:

```text
j_ell<0  => C_ell=0;                            (10)

j_ell=0  =>
C_ell=-kappa B [z^(K-1)] D(z)^(-r).             (11)
```

Thus the first complete-cluster cancellation threshold is exact, and at the threshold the surviving scalar is determined by the first face alone.

For `j_ell>0`, no Puiseux solution is required: one computes only the finite coefficient `[tau^j_ell]` of the inverse-unit remainder `(4)`.

## 5. Fibre-parameter degree filtration

The literal parameter dependence of `Phi` is unusually rigid:

```text
Phi=Phi_0-p tau^delta.                          (12)
```

Introduce an independent variable `eta` and factor instead

```text
Phi_tilde=Phi_0-eta
```

in `C[[tau,eta]][z]`. The coprime factors `z^K` and `D(z)^r` at `(tau,eta)=(0,0)` give a unique Hensel factorization `W_tilde U_tilde`; the inverse-unit remainder and hence

```text
S_tilde(tau,eta)
```

also lie in `C[[tau,eta]]` (with the native coefficients of `Phi_0` adjoined). The actual cluster is obtained by the single substitution

```text
eta=p tau^delta.                                (13)
```

Therefore every occurrence of `p^a` costs at least `tau^(a delta)`, and

```text
boxed:
deg_p [tau^j] S(tau,p) <= floor(j/delta).      (14)
```

Combining `(9)` and `(14)`, for `j_ell>=0`,

```text
boxed:
deg_p C_ell <= floor(j_ell/delta).              (15)
```

In particular, if

```text
0<=j_ell<delta,
```

the complete-cluster simple coefficient is independent of the fibre parameter `p`.

This is the first exact `p`-degree bound on the R27-A orbit coefficient coming from the literal `-p tau^delta` native term rather than from Chau's target geometry.

## 6. The `mu=1` orbit: leading numerator coefficient

R22-02 proves that when `mu=1`, the `K=r` local roots split into `r` index-one source branches with `r` distinct finite target limits forming one target orbit of degree `r`.

Write those limits as `b_1,...,b_r` and the branch simple coefficients as

```text
c_i=Res_gamma_i(y^ell dQ).
```

The simple-pole orbit contribution is

```text
sum_i c_i/(d-b_i)=H_ell(p,d)/G(p,d),            (16)
```

where `G=product_i(d-b_i)` is monic of `d`-degree `r` and `deg_d H_ell<r`. By inspection of the partial fractions,

```text
[d^(r-1)] H_ell=sum_i c_i=C_ell.                (17)
```

Hence `(9)` gives the **leading `d`-coefficient of the complete Chau-orbit numerator exactly**, and `(15)` gives its `p`-degree bound:

```text
boxed:
[d^(r-1)]H_ell
 = -kappa B [tau^j_ell]S(tau,p),

deg_p [d^(r-1)]H_ell
 <= floor(j_ell/delta).                         (18)
```

This is a direct partial execution of `PLAN.md` R27-A Step 2.

For `mu>1`, the source cluster can contain several target orbits of sizes `m_i r`; `(9)` computes only their total simple coefficient. Separating the individual target orbits still needs additional global information.

## 7. What this changes strategically

Packet 04 showed that neither local Liouville data nor target `(r,s)` degree alone can control the first trace coefficient. Formula `(18)` supplies the missing intermediate object: a native, cluster-symmetric coefficient with an exact fibre-parameter filtration.

The next highest-value calculation is now finite and algebraic:

1. in the `mu=1` sector compute the smallest `ell` with `j_ell>=0`;
2. compute `[tau^j_ell]S` by Euclidean inversion of `U mod W`, without Puiseux series;
3. compare the resulting numerator coefficient and its bound `(15)` with the `(r,s)` component parameterization;
4. if compatible, compute the next `d`-coefficient of `H_ell` rather than returning to branchwise expansions.

For `mu>1`, first determine whether the target-orbit partition can be read from a factor of the local norm/resultant; do not infer individual orbit sums from the total cluster sum.

## 8. Scope

Established here, pending independent review:

```text
complete source-cluster simple coefficient
 = -kappa B [tau^((ell+1)B-A-delta)]
   [z^(r mu-1)](U^(-1) mod W),

and its p-degree is at most
floor(((ell+1)B-A-delta)/delta).
```

For `mu=1` this is the leading `d`-coefficient of the single target-orbit numerator.

Not established:

- incompatibility of `(18)` with Chau's `(r,s)` component;
- separation of several target orbits when `mu>1`;
- an RNS exclusion;
- JC2.
