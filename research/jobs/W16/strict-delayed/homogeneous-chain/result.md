# W16 strict-delayed homogeneous chain: global constants and root/infinity test

## Scoped statement

Work in the selected `q_chart=1,n=3,beta=s` carrier under the frozen strict coefficient hypotheses in `research/coord-20260924/queue/w16/strict-residual/result.md`: one fixed pair `P,Q in I`, `J(P,Q)=kappa in C*`, `p=dh`, `q=dk`, `gcd(h,k)=1`, common leading polynomial `r`, and `d(hk-h-k)+1 < w=deg_t(Q^h-lambda P^k)<dhk`. Use `D=dhk-w`, `delta=w-(d(hk-h-k)+1)`, so `D+delta=d(h+k)-1`. No bound on `delta` beyond these strict hypotheses is assumed.

Write `P=t^p A(s,z)`, `Q=t^q B(s,z)`, `Q^h-lambda P^k=t^wG(s,z)`, `z=t^(-1)`, and `A_0=alpha*r^h`, `B_0=beta*r^k`. Then the same pair obeys the full polynomial identities

```text
B^h-lambda*A^k = z^D G,                                      (1)
A_s*(wG-zG_z)-(pA-zA_z)*G_s = h*kappa*z^delta*B^(h-1).       (2)
```

It also obeys every literal membership row, for `F=P,Q` and their full `t`-degree ranges:

```text
H_j^F(u)=sum_(i=j)^deg_t(F) (-1)^(i-j)*binom(i,j)*u^(2*i+j)*f_i(1/u) in C[u]. (3)
```
No finite truncation of (1), (2), or (3) is substituted for the full system.

## Exact recurrence and solution constants

The order-zero part of (2) gives `w*A_0'/A_0=p*G_0'/G_0`. Let `rho=gcd(p,w)` and write

```text
A_0=a*V^(p/rho),   G_0=b*V^(w/rho),   a,b in C*, V in C[s].
```
This factorization follows from the root valuations and coprimality of `p/rho,w/rho`; take `V` constant when the leading coefficients are constant.

In `C(s)[[z]]` define `Y=A/A_0`, `X=G/G_0`,

```text
U=log(X)-(w/p)log(Y)=sum_(ell>=1) u_ell(s)z^ell,
a_i=[z^i]log(Y), sigma=A_0'/A_0=(p/rho)V'/V.
```
The logs are formal logs of units. Dividing (2) by `AG` gives

```text
z*(A_s/A)*U_z + (p-z*A_z/A)*U_s
      = -h*kappa*z^delta*B^(h-1)/(A*G).
```
Comparing each coefficient `z^ell`, for every `ell>=1`, yields

```text
p*u_ell' + ell*sigma*u_ell = Theta_ell,                    (4)
Theta_ell = sum_(i=1)^(ell-1) [i*a_i*u_(ell-i)'-(ell-i)*a_i'*u_(ell-i)]
            - h*kappa*[z^ell](z^delta*B^(h-1)/(A*G)).       (5)
```
For `ell<delta`, the final term is zero. At and above `delta`, the coefficient extraction uses the full `A,B,G` of this same pair. Thus (4)-(5) is an all-order triangular recurrence and imposes no assumed delay bound. It is coupled to all coefficients of (1) and all rows (3).

Set `mu_ell=V^(ell/rho)` algebraically. The integrating-factor identity is

```text
d(mu_ell*u_ell) = (mu_ell*Theta_ell/p) ds.                 (6)
```
For fixed lower coefficients, a solution exists in `C(s)` exactly when the right side has a primitive in the relevant cyclic function field and the quotient in (6) descends to `C(s)`. If `u_ell^(0)` is one rational solution, every rational solution is

```text
u_ell = u_ell^(0) + C_ell*V^(-ell/rho),   C_ell in C,       (7)
```
with the following exact distinction:

- A nonzero homogeneous term in (7) is rational iff `rho | ell*m_x` for every finite root `x` of `V`, where `m_x=ord_x(V)`. The infinity condition is `rho | ell*deg(V)`; it follows from the finite conditions when `V` is nonconstant. If `V` is constant, the homogeneous term is an arbitrary constant for every `ell`.
- If this divisibility holds, every scalar `C_ell` preserves rationality. If it fails, the homogeneous term is not rational; there is at most one choice of integration constant relative to any chosen algebraic primitive that can yield a rational solution. Existence of that choice is an additional global descent/primitive condition, not a free local constant at each root.
- In particular, local constants selected independently at distinct roots or at infinity do not solve the global recurrence. A polynomial/rational solution is a single function on `P^1_s` (or the one specified Kummer function field), with one common constant.

For `ell<delta`, the right side of (4) is formed entirely from lower coefficients. In the moving formal coordinate `theta=z*A^(-1/p)`, the whole delayed prefix is `U=sum_(j=1)^(delta-1) C_j theta^j+O(theta^delta)`, with `C_j in C`; a first nonzero term is rational only when `rho | j*m_x` at every root of `V`. This does not assert that the prefix extends to a full polynomial pair.

## Polynomiality at roots and infinity; first gap

The homogeneous factor `V^(-ell/rho)`, when rational and `V` nonconstant, has a pole of order `ell*m_x/rho` at each root `x`, and has a zero of order `ell*deg(V)/rho` at infinity. Therefore it is never itself a polynomial for nonconstant `V`. If a rational particular solution has matching principal parts, a single `C_ell` can cancel them only if the required cancellation scalar is the same at every root. At infinity the homogeneous term decays, so it cannot cancel a positive-degree polynomial part there. For constant `V`, the homogeneous term is constant and has no finite poles.

These divisor statements classify the ODE integration constant, but do not impose polynomiality on `u_ell`: the `u_ell` are normalized logarithmic ratios, not the polynomial coefficients of `P,Q,W`. Actual coefficient polynomiality and source membership are exactly the coupled rows (3), which mix coefficient functions. Hence no independent requirement `u_ell in C[s]` is valid, and no ODE constant can be declared compatible with `I` from local root checks alone. The first unresolved implication is whether any globally admissible constants and coefficient array simultaneously satisfy all of (1), (2), and (3) for one pair.

**Discriminating next test:** retain one full coefficient array; generate (1) coefficientwise for every order and (4)-(5) sequentially with its full forcing, then impose every row (3) for `P,Q`. At each stage test rational descent and pole/principal-part constraints at every root of `V` and at infinity using the same global constant. Do not infer a pair from a formal prefix or a finite jet. This capsule gives no chart admission, `q>1` transfer, literal `C[P,Q]` integrality, or unrestricted JC2 result.
