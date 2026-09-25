# Delta-one ODE split by the leading-coefficient power case

25 September 2026. **Scoped exact narrowing.** This combines the reviewed
forced ODE classification with the reviewed exact coefficient and membership
system. It does not solve or exclude a full source pair.

## Hypotheses and split

Use the reviewed selected carrier
`I=C[t,st,s^2*t,c] subset C[s,t]`, where `c=s^3*t+s`, and one unchanged
`P,Q in I` with `J_(s,t)(P,Q)=kappa != 0`. Assume

```text
in_t(P)=alpha*(r*t^d)^h,  in_t(Q)=beta*(r*t^d)^k,
p=dh, q=dk, gcd(h,k)=1, h,k>=2, deg_s(r)=M<=3d,
L=hk-h-k, w=dL+2, D=d(h+k)-2.
```

Write `W=Q^h-lambda*P^k`, `lambda=beta^h/alpha^k`, and use the exact
expansions `P=t^p A(s,z)`, `Q=t^q B(s,z)`, `W=t^w G(s,z)`, `z=t^(-1)`.
The reviewed order-zero equation gives `G_0=c0*r^L*S`, where

```text
S=prod_i (s-a_i)^(2*m_i/d),   r=const*prod_i(s-a_i)^m_i,
d | 2*m_i,   deg(S)<=6.
```
Scalars are absorbed into nonzero constants below. The reviewed forced
first-correction equation, with
`Z=G_1/G_0-(w/p)A_1/A_0`, is

```text
2*S*Z' + S'*Z = eta,  eta != 0.                       (ODE)
```

Since `A_0=alpha*r^h`, it is a pth power in `C[s]` exactly when every
`m_i` is divisible by `d`, equivalently when `r` is a dth power up to a
scalar. The same condition makes `S` a square. If `d` is odd, `d|2*m_i`
already implies `d|m_i`, so the non-power case is possible only for even
`d`.

## Pth-power case

If `r=const*rho^d`, absorb its scalar into `alpha,beta`. Then

```text
A_0=alpha_0*rho^p,  S=sigma*rho^2,  G_0=gamma_0*rho^w,
deg(rho)=M/d<=3.
```
The homogeneous solutions of (ODE) are exactly `C/rho`, `C in C`; for a
forced rational solution write `T'=1/rho`, giving

```text
Z = eta/(2*sigma) * T/rho + C/rho.                    (P)
```
A rational `T` exists iff the differential `ds/rho` has zero residues.
A simple root of `rho` has a nonzero residue. As `deg(rho)<=3`, the complete
possibilities for a rational forced solution are:

| `rho` up to scalar/translation | forced `Z` (all solutions) |
|---|---|
| nonzero constant `a` | `eta*s/(2*sigma*a^2) + C/a` |
| `a*(s-s0)^2` | `-eta/(2*sigma*a^2*(s-s0)^3) + C/(a*(s-s0)^2)` |
| `a*(s-s0)^3` | `-eta/(4*sigma*a^2*(s-s0)^5) + C/(a*(s-s0)^3)` |

There is no rational solution when `deg(rho)=1`, or for any other root
partition. The constant case gives polynomial `Z`; the two nonconstant cases
give no polynomial `Z`.

## Non-power case

Here `d` is even. Put `rho=prod_i(s-a_i)^(2*m_i/d)`, absorbing a scalar,
so `S=sigma*rho`, `r=const*rho^(d/2)`, and

```text
A_0=alpha_0*rho^(p/2),  G_0=gamma_0*rho^(w/2).
```
The polynomial `rho` is nonsquare and has degree at most six. The homogeneous
solution `C/sqrt(S)` is not rational unless `C=0`. Thus every rational forced
solution is unique. Applying the reviewed complete degree-six ODE
classification, the exact nonsquare possibilities (up to nonzero scalar and
translation) are:

| `deg(rho)` | root shape required for rational solvability |
|---:|---|
| 1 | `[1]` |
| 3 | `[3]` |
| 4 | `[3,1]` |
| 5 | `[5]` |
| 6 | `[5,1]`, `[3,3]`, or `[4,1,1]` |

For `[4,1,1]`, the simple roots must be symmetric about the root of
multiplicity four. Degrees zero and two give no non-power survivor; degree
two has no rational ODE solution. The degree-one solution is constant; every
listed survivor of degree at least three has a pole and is not polynomial.
The unique solutions, using `x=s-s0` and `S=sigma` times the indicated
shape, are:

| shape of `S/sigma` | unique `Z` |
|---|---|
| `x` | `eta/sigma` |
| `x^3` | `-eta/(sigma*x^2)` |
| `x^3*(x-a)` | `eta/(sigma*a*x^2)` |
| `x^5` | `-eta/(3*sigma*x^4)` |
| `x^5*(x-a)` | `eta*(2*x+a)/(3*sigma*a^2*x^4)` |
| `x^3*(x-a)^3` | `eta*(a-2*x)/(sigma*a^2*x^2*(x-a)^2)` |
| `x^4*(x-a)*(x+a)` | `eta/(2*sigma*a^2*x^3)` |

Here `a!=0`; in the last row the symmetric-root condition is part of the
shape. These are ODE survivors only, not coefficient pairs.

## Exact membership and same-pair equations

For the same coefficients, the full common-power identity and every
Jacobian coefficient remain imposed:

```text
B^h-lambda*A^k = z^D*G,
E_m := sum_(i+j=m) ((w-j)*A_i'*G_j-(p-i)*A_i*G_j')
      = h*kappa*[z^(m-1)]B^(h-1),   for every m>=0.
```
Zero padding is understood, so these are all rows of the finite polynomial
identities, not a truncation. In particular the `m=1` row is (ODE).
The `A_i,B_i,G_i` here are the coefficients of that same `P,Q` and its
defined `W`; no coefficient of a second or independently chosen pair is
introduced.

Write the ordinary coefficients as
`P=sum_(ell=0)^p a_ell(s)t^ell` and
`Q=sum_(ell=0)^q b_ell(s)t^ell`. Exact membership in the selected
intersection ring is equivalent to **all** of

```text
H^P_j(u)=sum_(ell=j)^p (-1)^(ell-j)*binom(ell,j)
                    *u^(2*ell+j)*a_ell(1/u) in C[u], 0<=j<=p,
H^Q_j(u)=sum_(ell=j)^q (-1)^(ell-j)*binom(ell,j)
                    *u^(2*ell+j)*b_ell(1/u) in C[u], 0<=j<=q.
```
They are imposed on the coefficients in the same two identities above. Since
`W=Q^h-lambda*P^k` and `I` is a ring, W-membership is a consequence, not an
independent set of free rows.

The first two membership rows imply only

```text
U_P=s^2*A_1-p*A_0,   deg(U_P)<=3*p-1,
U_W=s^2*G_1-w*G_0,   deg(U_W)<=3*w-1,
Z=(1/s^2)*(U_W/G_0-(w/p)*U_P/A_0).
```
Equivalently, these first rows impose the exact polynomial compatibility

```text
A_0*U_W-(w/p)*G_0*U_P = s^2*A_0*G_0*Z.               (M1)
```
In the two cases this specializes, with the constants above, to

```text
pth power:  alpha_0*rho^p*U_W-(w/p)*gamma_0*rho^w*U_P
            = alpha_0*gamma_0*s^2*rho^(p+w)*Z;
non-power:  alpha_0*rho^(p/2)*U_W-(w/p)*gamma_0*rho^(w/2)*U_P
            = alpha_0*gamma_0*s^2*rho^((p+w)/2)*Z.
```
These identities add the ODE solution to the first membership rows; they do
not replace any of the remaining `H^P_j,H^Q_j`, common-power, or Jacobian
rows. No contradiction follows from (M1) alone.

## Result boundary

This splits the reviewed ODE survivors by whether `A_0` is a pth power and
classifies the rational homogeneous correction exactly. A full selected-chart
pair must still satisfy the complete common-power identity, every `E_m`, and
every exact membership row for this one `P,Q`. Neither an ODE solution nor a
finite prefix supplies such a pair. The reviewed all-moments/arbitrary-fixed-
jet hostile control is non-Keller and has nonconstant full determinant; it
warns against finite-jet substitution but is not a source pair or a
counterexample to the exact system. No strict-degree exclusion, chart
admission, `q_chart>1` transfer, literal integrality, or JC2 conclusion is
claimed.
