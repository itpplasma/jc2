# W16 lower-degree equality residual

24 September 2026. Conditional author derivation for the lower-bound equality
case with `deg_s(r)<d`. This packet sharpens the residual and records one
genuine lower-coefficient consequence; it does not close the key-form case.

## Frontier and exact scope

- **Mode:** DISCOVER / FALSIFY.
- **Source:** `research/coord-20260924/queue/w16/terminal-keyform/result.md`
  and its independently reviewed conditional algebraic scope.
- **Claim under test:** in the selected `q_chart=1,n=3,beta(s)=s` chart, can the
  lower-floor equality in `J(P,W)=h*kappa*Q^(h-1)` coexist with exact
  `I=S intersect T` membership when `M=deg_s(r)<d`?
- **Carrier:** `S=C[s,t]`, `T=C[u,c]`, `u=s^(-1)`,
  `c=s^3*t+s`, and `I=C[t,st,s^2*t,c]`.
- **Established premises:** `P,Q in I`, `J_(s,t)(P,Q)=kappa in C*`,
  `p=dh`, `q=dk`, `gcd(h,k)=1`, `h,k>=2`, neither degree divides the other,
  `in_t(P)=alpha*(r*t^d)^h`, `in_t(Q)=beta*(r*t^d)^k`, and
  `deg_s(r)<=3d`. Set
  `lambda=beta^h/alpha^k`, `W=Q^h-lambda*P^k`,
  `L=hk-h-k=(h-1)(k-1)-1`, and `w=deg_t(W)`.
- **Equality specialization:** `w=d*L+1`, `M=deg_s(r)<d`.
- **Forbidden transfer:** this is conditional q=1 algebra only. No actual
  normalizer admission, q>1 transfer, literal integrality, or JC2 conclusion
  is asserted.

## New necessary condition for `0<M<d`

Write `a_p=[t^p]P=alpha*r^h` and `gamma=[t^w]W`. The reviewed top equation is

```text
w*r'*gamma - d*r*gamma' = C*r^(L+1),   C=kappa*beta^(h-1)/alpha != 0.
```

If `M=0`, this gives `deg_s(gamma)=1`. If `0<M<d`, it gives the stronger
rigidity below.

**Lemma.** For `0<M<d`, there are `a,b in C*` and `s0 in C` such that

```text
r(s)=a*(s-s0)^M,
gamma(s)=b*(s-s0)^(M*L+1),
b=C*a^L/(M-d).
```

**Proof.** Let `N=deg_s(gamma)`. If the leading coefficient of the left side
did not cancel, its degree would be `M+N-1`; equality with the right side
forces `N=M*L+1`. Cancellation would require
`N=w*M/d=M*L+M/d`, impossible because `0<M<d` and `N` is an integer.

Now let `s1` be a root of `r` of multiplicity `m`. Here `1<=m<=M<d`. If
`n=ord_(s1)(gamma)`, the leading coefficient of the left side at that root
is proportional to `w*m-d*n`. It cannot vanish, since its vanishing would
give `n=m*L+m/d`, not an integer. Comparing orders with the right side yields
`n=m*L+1`. If `r` has `v` distinct roots, these forced zeros use at least
`M*L+v` degrees of `gamma`. Since `deg(gamma)=M*L+1`, `v=1`, and there are no
other zeros. Thus `r=a*(s-s0)^M` and `gamma=b*(s-s0)^(ML+1)`. Substitution
gives `b=C*a^L/(M-d)`. ∎

This excludes every non-monomial-root shape of `r` in the positive lower-degree
equality case. It does **not** exclude the remaining one-root form. In this
form `ord_(s0)(a_p)=hM>=2`, `ord_(s0)(b_q)=kM>=2`, and
`ord_(s0)(gamma)=ML+1>=2`, where `b_q=[t^q]Q`.

## Exact next-coefficient consequences

Write `a_(p-1)=[t^(p-1)]P`, `b_(q-1)=[t^(q-1)]Q`, and
`g_(w-1)=[t^(w-1)]W`. The coefficient of
`t^(p+w-2) = t^((h-1)q-1)` in the full identity
`J(P,W)=h*kappa*Q^(h-1)` is

```text
(w-1)*a_p'*g_(w-1) - p*a_p*g_(w-1)'
  + w*a_(p-1)'*gamma - (p-1)*a_(p-1)*gamma'
    = h*kappa*(h-1)*b_q^(h-2)*b_(q-1).
```

At `s=s0`, the left side is zero by the orders above. Consequently, in the
`h=2` branch,

```text
b_(q-1)(s0)=0.
```

Symmetrically,
`J(Q,W)=lambda*k*kappa*P^(k-1)`. Its coefficient at
`t^(q+w-2)=t^((k-1)p-1)`, evaluated at `s0`, gives

```text
a_(p-1)(s0)=0       when k=2.
```

Because `gcd(h,k)=1`, at most one of these two degree-two branches occurs.
For `h,k>=3`, these particular evaluations vanish on both sides and give no
new condition. These are necessary lower-coefficient conditions, not a
contradiction.

## What literal `I`-membership adds here

For `F=sum_(i=0)^D f_i(s)t^i in I`, the exact chart coefficient of `c^(D-1)`
is

```text
H_(D-1)(u)=u^(3D-3)*f_(D-1)(u^(-1))
             - D*u^(3D-1)*f_D(u^(-1)) in C[u].
```

If `deg_s(f_D)<3D-1`, the second summand already has no negative powers of
`u`; hence the first one cannot hide a negative power through cancellation,
and

```text
deg_s(f_(D-1)) <= 3D-3.
```

In the present equality case, `deg_s(a_p)=hM<p`,
`deg_s(b_q)=kM<q`, and `deg_s(gamma)=ML+1<w`. Thus literal membership gives

```text
deg_s(a_(p-1)) <= 3p-3,
deg_s(b_(q-1)) <= 3q-3,
deg_s(g_(w-1)) <= 3w-3.
```

These bounds use `I=S intersect T`, not chart-only polynomiality. They are
compatible with the root vanishing forced above, so this first exact
membership equation and the first lower Jacobian equation do not yet exclude
the residual. The lower `H_j` equations and the remaining Jacobian
coefficients have not been eliminated.

## Frontier packet

- **Established:** reviewed degree floor and top ODE; the one-root rigidity
  lemma for `0<M<d`; the exact next-coefficient vanishing in the `h=2` or
  `k=2` branch; the stated literal `I`-membership bounds.
- **First gap:** reconcile all lower coefficient equations for `P,Q,W` with
  all `H_j` membership equations, including the one-root form. No exact pair
  or contradiction is presently obtained.
- **Cheap falsifier:** for `0<M<d`, a proposed equality example with `r` having
  two distinct roots fails the top ODE. In a degree-two branch, one with
  `b_(q-1)(s0)!=0` (`h=2`) or `a_(p-1)(s0)!=0` (`k=2`) fails the exact next
  Jacobian coefficient.
- **Control / nonclaim:** the one-root leading data satisfy the top ODE and
  each separate top term lies in `I` (their coefficient degrees are below
  twice their `t`-degrees). Indeed, for `0<=e<=2D`, `s^e*t^D` belongs to
  `I`: use `(st)^e*t^(D-e)` if `e<=D`, and
  `(s^2*t)^(e-D)*(st)^(2D-e)` if `D<e<=2D`. This is not a full `P,Q` pair
  and does not satisfy the unlisted lower equations by assertion.
- **Next test:** in the residual degree-two branches, combine the forced
  vanishing of `a_(p-1)` or `b_(q-1)` with the next nonzero `H_j` conditions;
  separately, identify the first lower equation that remains effective for
  `h,k>=3`. Do not promote a finite truncation to an all-degree result.

## Evidence and review status

This is an author derivation from exact coefficient identities. No search,
CAS, literature lookup, or bounded computation was used. It is not
independently reviewed. The terminal-keyform checkpoint remains the reviewed
conditional premise. Actual normalizer admission is independent and untouched.
