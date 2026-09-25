# W16 delayed first-loss / first-forcing coupling

25 September 2026. **Scoped coefficient result; independent review pending.**
This identifies the first coefficient where the delayed Jacobian forcing
changes the formal common-power loss. It does not solve the full strict
system or construct a Keller pair.

## Frozen setting and complete same-pair system

Work in the reviewed selected `q_chart=1, n=3, beta=s` chart. Fix one pair
`P,Q in I=C[s,t] intersect C[u,c]`, with
`J_(s,t)(P,Q)=kappa in C*`, and the strict leading data

```text
p=d*h, q=d*k, gcd(h,k)=1, h,k>=2,
A_0=alpha*rho^h, B_0=beta*rho^k,
lambda=beta^h/alpha^k, L=h*k-h-k,
w=d*L+1+delta, D=d*h*k-w,
delta>=2, D>=1, N=D+delta=d*(h+k)-1.
```

Use the same finite polynomials throughout:

```text
P=t^p*A(s,z), Q=t^q*B(s,z), W=Q^h-lambda*P^k=t^w*G(s,z), z=t^(-1),
A=sum_(i=0)^p A_i(s)z^i,
B=sum_(i=0)^q B_i(s)z^i,
G=sum_(i=0)^w G_i(s)z^i.
```

The exact power and Jacobian identities are the polynomial identities

```text
(R) B^h-lambda*A^k = z^D*G,
(J_W) A_s*(w*G-z*G_z)-(p*A-z*A_z)*G_s
      = h*kappa*z^delta*B^(h-1),
(J_PQ) A_s*(q*B-z*B_z)-(p*A-z*A_z)*B_s = kappa*z^N.
```

Every coefficient of each identity is imposed; none is replaced by a finite
prefix. Literal membership is also part of the hypothesis for this same
pair. If `P=sum_(ell=0)^p a_ell(s)t^ell` and
`Q=sum_(ell=0)^q b_ell(s)t^ell`, then for every `0<=j<=p` and `0<=j<=q`
respectively,

```text
H^P_j(u)=sum_(ell=j)^p (-1)^(ell-j)*binom(ell,j)
                      *u^(2*ell+j)*a_ell(1/u) in C[u],
H^Q_j(u)=sum_(ell=j)^q (-1)^(ell-j)*binom(ell,j)
                      *u^(2*ell+j)*b_ell(1/u) in C[u].
```

These are all literal `I` rows, with the coefficients in `(R)`, `(J_W)`,
and `(J_PQ)`. No pair is inferred from any prefix below.

The exact delayed recurrence and moving coordinate in the reviewed
`nonpower-rigidity` result are used with their full lower-coefficient terms.
Set

```text
xi=z*A^(-1/p),
ell=log(G/G_0)-(w/p)*log(A/A_0).
```

After formally inverting `xi=z*A^(-1/p)`, the reviewed normal form is

```text
ell(s,z(s,xi))=sum_(r>=1) C_r(s)*xi^r,
C_r in C for 1<=r<delta,
p*C_delta'=-h*kappa*A_0^(delta/p-1)*B_0^(h-1)/G_0.       (F)
```

The constants `C_1,...,C_(delta-1)` need not be zero. They are retained
below.

## First loss coefficient and the first varying coefficient

Let
`X=B^h/(lambda*A^k)`. Equation `(R)` is exactly

```text
X-1=z^D*G/(lambda*A^k).
```

Since `z=xi*A^(1/p)` and `D+w=d*h*k=p*k`, this becomes

```text
X-1 = xi^D * (G/(lambda*A^(w/p)))
     = xi^D * H_* * exp(ell),
H_* = G_0/(lambda*A_0^(w/p)).                         (1)
```

The order-zero row of `(J_W)` gives `(G_0^p/A_0^w)'=0`. Hence
`H_*^p=G_0^p/(lambda^p*A_0^w)` is a nonzero constant, so `H_*` itself is
a nonzero constant in the algebraic function field. Thus the first power
loss, at order `D`, has constant coefficient `H_*` in the moving coordinate.

For `0<=r<delta`, the coefficient `[xi^r]exp(ell)` depends only on
`C_1,...,C_r` and is in `C`. At `r=delta`, define the constant

```text
K_delta=[xi^delta] exp(C_1*xi+...+C_(delta-1)*xi^(delta-1)) in C.
```

Then `[xi^delta]exp(ell)=C_delta(s)+K_delta`. Consequently the first
coefficient of `X` after the power-loss order whose derivative is not already
forced to vanish by the homogeneous delayed prefix is exactly

```text
X_N(s):=[xi^N]X(s,z(s,xi)) = H_*(C_delta(s)+K_delta),
N=D+delta.                                                (2)
```

This coefficient extraction is valid for every `D>=1`; it does not assume
`D>=delta`. Because `A,B` are finite polynomials and `A_0` has the stated
common-power form, each coefficient of the formal inverse `z(s,xi)` through
order `N` lies in
`K=C(s,rho^(1/d))`. Hence `X_N in K`.

Differentiating (2), using `(F)` and cancelling the same `G_0` that supplies
the first loss, gives the exact cross-order relation

```text
X_N' = -(h*kappa/(p*lambda))
        *A_0^((delta-w)/p-1)*B_0^(h-1)
      = c_* / rho^(1/d),   c_* in C*.                    (3)
```

For the last equality, the exponent of `rho` on the middle expression is

```text
h*((delta-w)/p-1)+k*(h-1)
 = -L-1/d-h+k*(h-1) = -1/d,
```

using `p=d*h`, `w=d*L+1+delta`, and `L=h*k-h-k`. All scalar factors are
nonzero. In particular (3) says that
`dX_N=c_* ds/rho^(1/d)` is exact in `K`.

This explicitly couples the coefficient at the first loss order `D` to the
first forced order `delta` using the same `A,B`. The lower homogeneous
coefficients contribute the constant `K_delta`; they cannot be set to zero,
but their derivative does not affect (3).

## What the coupling does and does not prove

Equation (3) recovers the reviewed Kummer differential exactness condition;
it supplies no stronger universal exclusion by itself. For example,
`d=2`, `rho=s^3(s-1)` passes that exactness test: with `T^2=rho`,
`g=2/s^2` satisfies

```text
rho*g' + (rho'/2)*g = 1,
```

so `d(g*T)=ds/T`. One compatible degree ledger is `h=2,k=3,delta=3`, for
which `N=9,D=6,w=6` and `deg(rho)=4<=3d`. This is only an exactness-passing
profile: it is not a full solution of `(R)`, all coefficients of `(J_W)` and
`(J_PQ)`, and every `H` row, and is not a Keller pair.

The first unresolved step is to use the remaining finite same-pair
coefficient and membership equations to obstruct an exactness-passing
profile (or prove a uniform obstruction for every such profile). The derived
cross-order relation does not show that `X_N` is polynomial in `s`, nor that
any finite prefix extends to a pair satisfying the full identities and all
membership rows. It proves no delay bound, chart admission, literal
`C[P,Q]`-integrality, or W16/JC2 conclusion.

## Frozen source set

The exact base, task capsule, reviewed coefficient inputs, output, and patch
hashes are in `freeze.json`. The principal proof dependency is
`research/jobs/W16/strict-delayed/nonpower-rigidity/result.md` with its
independent v2 review. The complete exact same-pair equations and every
membership row are cross-checked against the reviewed strict-membership
packet. This artifact is a coefficient consequence, not a source-admission
claim.
