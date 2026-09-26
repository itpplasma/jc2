# W16 positive one-root equality: first power-cancellation reduction

24 September 2026. Conditional coefficient result in the frozen selected
`q=1,n=3,beta=s` chart. This packet does not assert an actual normalizer
admission or a full Keller-source contradiction.

## Frozen scope and inputs

Use `S=C[s,t]`, `I=S intersect C[s^(-1),s^3*t+s]`, and assume the exact
conditional coefficient hypotheses in `research/coord-20260924/queue/w16/equality-repair-v2/result.md`:
`P,Q in I`, `J(P,Q)=kappa != 0`, `p=dh`, `q=dk`, `gcd(h,k)=1`, `h,k>=2`,
`in_t(P)=alpha*(r*t^d)^h`, `in_t(Q)=beta*(r*t^d)^k`, and
`w=deg_t(Q^h-lambda*P^k)=dL+1`, with `L=hk-h-k` and
`lambda=beta^h/alpha^k`. Restrict to `0<M=deg_s(r)<d`. The frozen packet gives
`r=a*x^M`, `gamma=[t^w]W=b*x^(ML+1)`, `x=s-s0`, and
`b=C*a^L/(M-d)`, where `C=kappa*beta^(h-1)/alpha`. Everything below is
conditional on those hypotheses and on that author-level one-root result.

The fragment packet `W16_EQUALITY_LOWER_MEMBERSHIP_FRAGMENT` supplies the
all-order Jacobian coefficient identities and exact chart membership rows.
The packet remains author-level pending fresh review; no review or promotion
is claimed here.

## Cheap coefficient obstruction: first order

Write

```text
P=t^p A(z), Q=t^q B(z), W=t^w G(z), z=t^(-1),
A(z)=sum a_i(s)z^i, B(z)=sum b_i(s)z^i, G(z)=sum g_i(s)z^i,
a_0=alpha*r^h, b_0=beta*r^k, g_0=gamma.
```

Since `qh=pk=p+q-1+w`, the defining relation `W=Q^h-lambda*P^k` is exactly

```text
B(z)^h-lambda*A(z)^k = z^N G(z),   N=p+q-1.       (1)
```

Every coefficient of the left side at orders `0,...,N-1` must vanish. At
order one this gives

```text
h*b_0^(h-1)*b_1 - lambda*k*a_0^(k-1)*a_1 = 0,
```
which, using `b_0^h=lambda*a_0^k`, is equivalently

```text
b_1/b_0 = (k/h)*(a_1/a_0),
 b_1 = (k*beta/(h*alpha))*r^(k-h)*a_1.             (2)
```

These are identities in `C(s)`; since `a_1,b_1` are polynomials, (2) gives
an actual divisibility condition when `h != k`. In the positive one-root
case it says `ord_x(b_1)-ord_x(a_1)=M*(k-h)` whenever both are nonzero. It
produces no contradiction by itself: the exact `I` rows give
`deg_s(a_1)<=3p-3`, `deg_s(b_1)<=3q-3`, and these bounds are compatible with
(2) for either order of `h,k`. The evaluated next Jacobian equation also
only forces `b_1(s0)=0` when `h=2`, or `a_1(s0)=0` when `k=2`; these are
compatible with (2) and the membership bounds.

More generally, in the truncated ring `C(s)[[z]]/(z^N)`, (1) implies the
existence of a unique unit series `R(z)=1+rho_1*z+...+rho_(N-1)*z^(N-1)`
such that

```text
A(z)=a_0*R(z)^h mod z^N,
B(z)=b_0*R(z)^k mod z^N.                         (3)
```

To see this, take the unique `h`th root `R=(A/a_0)^(1/h)` with constant
term 1; (1) says `(B/b_0)^h=(A/a_0)^k mod z^N`, and uniqueness of the
unit `h`th root gives `B/b_0=R^k mod z^N`. Thus all coefficients below the
first loss are common-power coefficients, not independent free tails. At
order one, (3) recovers `a_1=h*a_0*rho_1` and `b_1=k*b_0*rho_1`.

## First nonzero loss coefficient

At order `N`, relation (1) becomes the exact equation

```text
[z^N](B^h-lambda*A^k) = g_0 = b*x^(ML+1) != 0.   (4)
```

Because `A` has degree at most `p` in `z` and `B` at most `q`, this is the
finite convolution

```text
sum_(i_1+...+i_h=N) b_(i_1)...b_(i_h)
 -lambda*sum_(j_1+...+j_k=N) a_(j_1)...a_(j_k) = gamma,
```
where indices outside `0<=i<=q` or `0<=j<=p` contribute zero. In particular,
(4) first involves the deep coefficient tails; it is not determined by
`a_1,b_1` or by `g_1`. Formula (3) is the exact coupling to impose before
trying to solve (4): truncate both powers through order `N-1`, then check
whether the first deviation at order `N` can equal the prescribed nonzero
one-root `gamma` while satisfying every lower Jacobian and membership row.

For reference, the exact membership row at descending index `r` of a
polynomial `F=t^D sum_(m=0)^D f_m(s)z^m` is

```text
H_(D-r)(u) = sum_(m=0)^r (-1)^(r-m)*binom(D-m,r-m)
                       *u^(3D-r-2m)*f_m(1/u),
```
and membership in `I` requires this to be polynomial for every `0<=r<=D`.
The first three rows (`r=0,1,2`) are those recorded in the fragment packet;
(4) uses coefficients whose membership restrictions are in the remaining
rows as well. This identifies the concrete remaining system without
replacing it by leading terms.

## Result and next exact test

The cheapest obstruction stalls: the first power-cancellation coefficient
forces the divisibility relation (2), which is compatible with the known
one-root and first membership conditions. The whole prefix below `N` has the
more useful normal form (3). I do not claim the first-loss equation (4) is
solvable or impossible; the full Jacobian and all membership equations have
not been eliminated.

**Next lemma to prove:** for the specified one-root `a_0,b_0,g_0`, there is no
(or there is) polynomial coefficient system `a_i,b_i` of degrees `p-i,q-i`
whose common-power truncation (3), order-`N` defect (4), all-order Jacobian
identities, and every exact `H_(D-r)` row hold. The first targeted subcase
should use the forced divisibility in (2) together with the `r=2` membership
row, then advance to the smallest index at which (3) interacts with the
remaining `H` rows. This is a coefficient problem in the selected chart only;
it does not itself provide chart admission or unrestricted JC2.

No CAS search was needed: the formal unit-root argument and coefficient
identities above are exact over the characteristic-zero field `C(s)`. No
files outside this owned directory were changed.
