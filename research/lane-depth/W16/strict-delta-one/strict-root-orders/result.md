# W16 strict delta-one root orders

25 September 2026. **AUTHOR-DERIVATION; scoped to the reviewed selected chart.**
This reconstructs the root-order consequences of the reviewed delta-one
coefficient equation without using the sibling `inhomogeneous-z` packet. It
classifies rational solvability of that one ODE; it does not construct or
exclude a full coefficient array.

## Scope and frozen inputs

Use the reviewed carrier `S=C[s,t]`, `I=S intersect C[u,c]`,
`u=1/s`, `c=s^3*t+s`, with `P,Q in I`, `J(P,Q)=kappa != 0`,
`p=dh`, `q=dk`, `gcd(h,k)=1`, `h,k>=2`,
`in_t(P)=alpha*(r*t^d)^h`, `in_t(Q)=beta*(r*t^d)^k`, and
`deg_s(r)=M<=3d`. Put `L=hk-h-k`, `w=dL+2` (the strict case with
delta one), `A0=alpha*r^h`, `B0=beta*r^k`, and let `G0` be the nonzero
leading coefficient of `W=Q^h-(beta^h/alpha^k)P^k`.

Direct input hashes at dispatch:

- `docs/queue/w16.yaml`: `b1ef7ec7e4201d2b11ef6cb4e182e44910d236f9d2dc05b714f79a26d35812af`.
- Reviewed strict residual `result.md`: `22bc4a8f53e8527ce1f03e51f457ff024066246e6080b2a30bfb592742f4fd8f`.
- Strict residual review: `8182f996bec60b2228fac73cb79ae5e6c85b409e1dcb8cbf8025a5db5c67330d`.
- Strict residual freeze: `2db7aee872678d2a2ea3be0d63662c9cbdc9b02dd94dfdd644c28ae0ea886773`.
- Reviewed terminal key-form `result.md`: `62b0da392f4bcbbdea0b0a74bc5f8413db60b1019824e7f3a9edf3b998a6fc05`.
- Terminal key-form Luna Max review: `4df5b6a8651b3d32ec957a2ab3fff6c1570b412ea3a1f4dffc944465cdaa9479`.
- Terminal key-form freeze: `51bf22899ed32fe105dc05eda682750f24aeefb2927204dc6517f9cbd413fdb3`.

The strict-residual review file records a pass for its conditional coefficient
identities, while noting that its author could not run a Luna Low audit. No
independent review of this new derivation is claimed.

## Common root polynomial and forced term

The reviewed order-zero Jacobian equation is

```text
w*A0'*G0 - p*A0*G0' = 0,
(G0^p/A0^w)' = 0.
```
Writing `g=gcd(p,w)`, unique factorization gives
`A0=a*V^(p/g)`, `G0=b*V^(w/g)` for nonzero constants `a,b`.
Thus their root support is exactly that of `r`. At a root `xi` of `r`,
write `e=ord_xi(r)>0`. Then

```text
ord_xi(A0)=h*e,   ord_xi(G0)=w*e/d.
```
The latter is an integer. Since `w=dL+2`, this forces `d | 2e`; the common
power factorization also forces `d | g*e`.

Here `L` is odd: modulo two, either exactly one of `h,k` is even or both are
odd, and in each case `hk-h-k` is odd. Consequently `g` is odd when `d` is
odd, and is even when `d` is even. Put `epsilon=gcd(d,2)`. The two divisibility
conditions combine to `d | epsilon*e`. Therefore

```text
epsilon = 1 (d odd):  r = c*R^d,       deg(R)=M/d <= 3;
epsilon = 2 (d even): r = c*R^(d/2),   deg(R)=2M/d <= 6,
```
for a polynomial `R` (constant when `r` is constant). After absorbing scalar
factors into nonzero constants,

```text
A0 = a*R^(p/epsilon),   G0 = b*R^(w/epsilon).
```
If `R` has root `xi` of multiplicity `n`, then

```text
ord_xi(r)  = (d/epsilon)*n,
ord_xi(A0)= (p/epsilon)*n,
ord_xi(G0)= (w/epsilon)*n.
```

The reviewed delta-one equation, with
`Z=G1/G0-(w/p)*(A1/A0)`, is

```text
p*Z' + (A0'/A0)*Z
  = -h*kappa*beta^(h-1)*r^(k(h-1))/(A0*G0).
```
At every root `xi` above, its right side has a **nonzero** leading coefficient
and exact pole order `2e/d=2n/epsilon`. Globally, the equation reduces to one
rational ODE

```text
Z' + (1/epsilon)*(R'/R)*Z = eta*R^(-2/epsilon),  eta != 0.       (R)
```
This gives a local leading term `Z=z*u^(1-2rho)+...`, where
`u=s-xi` and `rho=n/epsilon`, with
`z=eta*c_i^(-2/epsilon)/(1-rho)` if
`R=c_i*u^n*(1+O(u))`. Hence `rho=1` is impossible: the operator kills the
only Laurent monomial that could supply the nonzero leading forcing. In
particular, a root of `r` of multiplicity exactly `d` cannot occur.

When `rho` is an integer greater than one, the later resonant coefficient
must also pass the single local no-log condition

```text
Res_xi(ds / R^(1/epsilon)) = 0,                               (Res)
```
using a local branch of the indicated root. This is one residue of the
common polynomial `R`; its Taylor coefficients contain the other roots and
multiplicities. It is not a freely selected condition at each root.

## Exact rational-ODE root classification

These are exact classifications for (R), including the bound on `deg(R)`.
They remain only ODE-level conditions.

### Odd `d`

Here `epsilon=1` and `(R*Z)'=eta/R`. A rational solution exists exactly when
`ds/R` has zero residue at every finite pole. A simple root of `R` has
nonzero residue, so no simple root is allowed. Since `deg(R)<=3`, the only
nonconstant possibilities are one root of multiplicity two or three:

```text
R=(s-xi)^2  or  R=(s-xi)^3.
```
Both pass the residue condition and have rational solutions. If `R` is
constant, (R) has a linear solution. Thus any nonconstant odd-`d` ODE
solution has one common root, with `ord(r)=2d` or `3d`; independent
simultaneous-root assignments are impossible under the degree bound.

### Even `d`

Here `epsilon=2`. Set `Y=R*Z`. Any rational solution has no pole away from
roots of `R`, and at a root of multiplicity `n` it has pole order at most
`n-1`; hence `Y` is a polynomial. Equation (R) is exactly

```text
R*Y' - (1/2)*R'*Y = eta*R.                                   (Y)
```
This is the shared polynomial/source system coupling all roots. In particular,
if `N=deg(R)>0` and `m=deg(Y)`, the leading coefficient in the left side is
proportional to `m-N/2`. If it does not cancel, degree comparison forces
`m=1`; then `R` is a power of one affine linear factor and `N!=2`. If it
cancels, `N=2m` is even. For `N=2`, (Y) is impossible because it would force
`eta=0`. For `N=4` or `6`, `Y` is squarefree and every root `zeta` of `Y`
has an assigned multiplicity `n_zeta=ord_zeta(R)>=0`, with

```text
sum_zeta n_zeta=N,  n_zeta != 2,
Y'(zeta)=2*eta/(2-n_zeta).                                    (Root)
```
The roots of `R` must all be among the roots of this **one** `Y`. The exact
ODE-allowed multiplicity multisets are therefore:

| `deg(R)` | root multiplicities in `R` |
|---:|:---|
| 0 | no roots |
| 1 | `[1]` |
| 2 | none |
| 3 | `[3]` |
| 4 | `[4]` or `[3,1]` |
| 5 | `[5]` |
| 6 | `[6]`, `[5,1]`, `[4,1,1]`, or `[3,3]` |

For a one-root pattern `R=s^N`, `Y=eta*s/(1-N/2)` solves (Y) for every
listed `N!=2`. For degree 4 or 6, the multiset is not sufficient: the
positions must satisfy (Root) simultaneously. With the same nonzero `eta`,
`R=s^3(s-1), Y=2*eta*s(s-1)` realizes `[3,1]`;
`R=s^5(s-1), Y=(4*eta/3)*s(s-1)(s+1/2)` realizes `[5,1]`;
`R=s^4(s-1)(s+1), Y=eta*s(s-1)(s+1)` realizes `[4,1,1]`; and
`R=s^3(s-1)^3, Y=-4*eta*s(s-1)(s-1/2)` realizes `[3,3]`. None is a
source pair.

## Coupling to the actual coefficient and membership system

The residue and polynomial conditions use one `R`, one rational `Z`, and,
for even `d`, one `Y`; rootwise free constants would overcount solutions.
Moreover the first exact membership rows already express this same `Z` via
the global polynomials

```text
U_P = s^2*A1 - p*A0,      deg(U_P)<=3p-1,
U_W = s^2*G1 - w*G0,      deg(U_W)<=3w-1,
Z = (1/s^2)*(U_W/G0 - (w/p)*U_P/A0).
```
Thus one pair `(U_P,U_W)` fixes all its local principal parts. These are only
the first two membership rows. The coefficients also must satisfy every
coefficient of `B^h-lambda*A^k=z^D*G`, every coefficient of the exact
Jacobian identity, and every exact `I`-membership row. The root classification
above neither solves nor relaxes those common equations.

## Status, falsifier, and next test

**Scoped result:** the reviewed order-zero relation and delta-one equation
force the root-power form and the exact ODE-allowed multiplicity lists above.
A root of `r` with multiplicity `d` is impossible. Odd `d` permits only a
single root of multiplicity `2d` or `3d` (or constant `r`) at the ODE level.
Even `d` permits only the listed normalized multiplicities, with the shared
position constraints (Root) in the multiple-root cases.

**First gap:** no implication has yet converted (R)/(Y), or the first
membership residual pair `(U_P,U_W)`, into a contradiction with the complete
power identity and all membership/Jacobian coefficients. The degree and root
conditions are necessary for a full selected-chart pair, not sufficient.

**Exact ODE-level falsifier for a proposed blanket root obstruction:**
`R=(s-xi)^N` has a rational solution of (R) for every listed `N!=2`;
for even `d`, the explicit controls above also solve (Y). These are not full
`P,Q` pairs and do not falsify the remaining source equations. A full-source
falsifier to any subsequent exclusion is one fixed `P,Q in I` satisfying the
exact power identity, all coefficient equations, and `J(P,Q)=kappa`.

**Next test:** substitute the ODE-classified common `R` and the single
membership residuals `(U_P,U_W)` into the full coefficient system, beginning
with the first loss coefficient in `B^h-lambda*A^k=z^D*G`. Retain the
simultaneous-root condition (Root), and continue with all `H_j` rows. Do not
choose independent local corrections. This is still conditional on the
selected `q_chart=1,n=3,beta=s` chart and proves no actual source admission,
literal integrality, `q_chart>1` transfer, or JC2 conclusion.
