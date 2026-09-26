# Repeated-root fiber split from the same-source Jacobian

**Disposition: exact narrowing; repeated roots remain open.** For the same
polynomial pair and exact nonzero constant Jacobian, a repeated root of the
affine weighted-Wronskian coefficient has two sharply different fiber cases.
When its constant term vanishes on that fiber, one source output vanishes
there and the other is affine with nonzero slope. The induced derivation has
an invariant fiber and prescribed transverse eigenvalue. When the constant
term does not vanish, that fiber is not invariant and the leading
polynomial-eigenfunction equation forces every positive (t)-degree to be
even. Neither case is excluded by this argument.

## Setup

Keep (P,Q\in\mathbb C[s,t]), (J(P,Q)=\kappa\in\mathbb C^*\), coprime
integers (h,k\ge2), and the exact same-pair identity

```text
K = k*P_t*Q-h*P*Q_t = A(s)*t+B(s).
```

Let (a\) be a root of (A\) of multiplicity (m\ge2\), put (x=s-a\),
and write (P_0(t)=P(a,t)), (Q_0(t)=Q(a,t)). In particular
`K(a,t)=B(a)` and `A'(a)=0`. The affine identity and nonzero Jacobian are
assumptions on the unchanged polynomial source pair; no transverse germs
are selected independently.

## The vanishing-constant fiber

Suppose (B(a)=0). Then

```text
k*P_0'*Q_0-h*P_0*Q_0'=0.                              (1)
```

If both (P_0,Q_0\) are nonzero, (1) says the rational function
`P_0^k/Q_0^h` has zero derivative, hence is constant. Unique factorization
and `gcd(h,k)=1` give (P_0=cR^h, Q_0=eR^k) for constants (c,e\ne0\)
and (R\in\mathbb C[t]). If (R\) is nonconstant, it has a complex root
where both (P_0') and (Q_0'\) vanish; if (R\) is constant both
derivatives vanish identically. Either way

```text
J(P,Q)(a,t)=P_s(a,t)Q_0'(t)-P_0'(t)Q_s(a,t)=0,
```

contrary to (\kappa\ne0\). Both restrictions cannot be zero for the same
Jacobian reason. Thus exactly one restriction is zero.

For example, if (P_0=0\) and (Q_0\ne0\), the Jacobian identity reduces
to `P_s(a,t)*Q_0'(t)=kappa`. Since both factors are polynomials, each is a
nonzero constant. Write (Q_0=dt+e\), (d\ne0\); then
`P_s(a,t)=kappa/d`. The other case is symmetric: if (Q_0=0\), then
`P_0=ct+e` with (c\ne0\), and `Q_s(a,t)=-kappa/c`.

The same identity gives the exact transverse Wronskian derivative. In the
case (P_0=0\), differentiating (K=kP_tQ-hPQ_t\) in (s\) and restricting
to (s=a\) yields

```text
K_s(a,t)=-h*P_s(a,t)*Q_0'(t)=-h*kappa.
```

Thus `A'(a)=0` and `B'(a)=-h*kappa`. If (Q_0=0\), the corresponding
equation is `K_s(a,t)=-k*kappa`, so `B'(a)=-k*kappa`. These identities
also show why this case is compatible with, and specifically requires, a
multiple root of (A\).

For the weighted-Euler pullback (D=U\partial_s+V\partial_t\) with
`U=-K/kappa`, the (P_0=0\) case has

```text
U(a,t)=0,              U_s(a,t)=h,
V(a,t)=k*Q_0(t)/d=k*(t+e/d).
```

So (s=a\) is an invariant fiber, its normal linear coefficient is (h\),
and its tangent derivation is (k(t+e/d)\partial_t\). In the (Q_0=0\)
case these roles are `U_s(a,t)=k` and
`V(a,t)=h(t+e/c)`. This is an exact local restriction of the global
same-pair derivation, not a formal replacement source.

## The nonvanishing-constant fiber

Suppose instead (B(a)\ne0\). Then `U(a,t)=-B(a)/kappa` is a nonzero
constant. With (F(x)=-A(a+x)/\kappa\), (G(x)=-B(a+x)/\kappa\), the
same-pair divergence identity writes

```text
D=(F*t+G)*partial_x
  +(-F'/2*t^2+(h+k-G')*t+C)*partial_t,
```

for a polynomial (C(x)\), and `ord_0(F)=m`. If a polynomial eigenfunction
`R=sum_{j=0}^r c_j(x)t^j` has (r>0\), its (t^{r+1}\) equation is

```text
F*c_r'-(r/2)*F'*c_r=0,
```

so (c_r\) is a nonzero scalar multiple of (F^{r/2}\). It is polynomial
only when (r\) is even. For (r=0\), the (t\)-coefficient gives
`F*c_0'=0`, so the eigenfunction is constant. This all-degree condition
applies to both actual outputs (P,Q\), but is not itself a contradiction:
it does not determine their lower (t\)-rows or their same-pair Jacobian.

## Scope and next falsifier

This result preserves actual source degrees and assumes `J=kappa!=0`
throughout. It establishes neither source-array membership nor a full
compatible pair; it does not delete endpoints or infer universal source
admission. The outstanding check is to couple the invariant-fiber forms
above, or the even-leading-degree condition in the `B(a)!=0` case, to the
complete same-pair power arrays and literal membership/endpoints for the
dispatched carrier. The first useful falsifier is whether those complete
arrays admit the exact restrictions `P(a,t)=0, Q(a,t)=dt+e` (or their
swapped version) when `B(a)=0`; a surviving case then requires an
all-degree lower-row/Jacobian operator obstruction. No finite-prefix
calculation decides either branch.
