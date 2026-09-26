# Retained poles invisible to any fixed number of power traces

22 September 2026. **AUTHOR-PROOF**, awaiting independent reconstruction.
Base: `35132f6371fd3755c5d5c29d4870cde78d1e7097`.
This is an A1/F-TRACE control, not independent Lane C work. The original
carrier and polynomial pair are the reviewed
[joint control](../frontier-max/proof.md), Sections 2–5. The pole class is
the reviewed [fixed-P result](../retained-pole-first-integrals/proof.md).

## Statement and missing Keller premise

For any prescribed finite positive integers `r,h`, that family contains
a polynomial pair with all its target boundary moments zero and normalized
Jacobian equal to one through order `h`, whose distinguished rational exact
mate has a nonzero retained polar class, although its first `r` field power
traces are zero. This does **not** assert vanishing of traces with arbitrary
source multipliers, or of the full characteristic polynomial.

The lifted target derivation has actual poles on retained critical curves.
Consequently these examples do not supply the polynomial derivation action
needed by the A0/C0 trace-kernel complex. They refute replacing that input
by finitely many scalar power traces, not the reviewed trace theorem or
every use of trace in a Keller argument.

## Exact family and field extensions

Use the original source `S=C[s,t]` and put

```text
k=1+s^2*t, p(k)=k(3k-2), v(k)=k^2(k-1), a=-4/27,
f_m(v)=v-v^(m+1)/a^m,                     m>=1,
P=s*p(k), Q_m=f_m(v(k))/P^2, Q0=v(k)/P^2=t/(3k-2)^2.
```

The expression for `Q_m` is polynomial by the factorization proved in
the joint-control packet. Its source bracket is

```text
J(P,Q_m)=f_m'(v(k)),            J(P,Q0)=1.                (1)
```

Keep the three fields separate:

```text
K=C(P,Q_m) subset E=C(P,v) subset L=C(P,k)=C(s,t).
```

Over `C(P)`, the rational function `v(k)` has degree three and
`f_m(v)/P^2` has degree `m+1`. Thus these separable field extensions have
degrees `3`, `m+1`, and `3(m+1)`, respectively. Equivalently, for
indeterminates `U,V`, the defining polynomial of `k` is
`-a^m*(f_m(v(k))-U^2*V)`, monic of degree `3(m+1)`; irreducibility follows
from the degree of a polynomial map of the rational function field.
No deleted source divisor is used to define the trace.

In `E/K`, the element `v` has monic minimal polynomial

```text
Z^(m+1)-a^m*Z+a^m*P^2*Q_m.                              (2)
```

Newton sums, with the trace of `E/K` denoted `T_E`, give

```text
T_E(v^j)=0       for 1<=j<m,
T_E(v^m)=m*a^m.                                         (3)
```

The second formula includes `m=1`; the first range is then empty.
Since `Q0^j` belongs to `E`, transitivity of field trace proves

```text
Tr_(L/K)(Q0^j)=0                for 1<=j<m,
Tr_(L/K)(Q0^m)=3*m*a^m/P^(2m) != 0.                     (4)
```

The entire characteristic polynomial of multiplication by `Q0` on `L/K`
is, in contrast,

```text
[Z^(m+1)-a^m*P^(-2m)*Z+a^m*P^(-2m)*Q_m]^3.             (5)
```

It contains a genuine target denominator. Thus there is no claim that
all trace powers vanish for one fixed finite extension; (4) gives the
exact first nonzero one.

## The same retained obstruction survives

For every `m`, the first coordinate and exact rational mate are unchanged.
Their order-two principal-part vector at the complete reduced fibre
`P=0`, ordered as `s=0,k=0,3k-2=0`, is

```text
(0,0,-4/27) modulo the diagonal.
```

Every rational exact mate is `Q0+h(P)` with `h in C(P)` and none is
polynomial, by the cited fixed-P proof. The selected missing boundary is
also unchanged: in its chart `s=u^-1`, `t=u^3*c-u^2`, one has `k=cu`,
`P=c(3cu-2)`, and `Q0=u^2(cu-1)/(3cu-2)^2`. In particular `Q0` is regular
near the entire missing line `u=0`.

The joint-control theorem gives all target polynomial moments and
`J_(c,u)(P,Q_m)/u=1 modulo u^(2m)`, on its actual smooth partial finite
normalizer. Taking `m>r` and `2m>=h+1` proves the simultaneous statement.
This uses one member of one family, not unrelated examples.

## Poles of the target derivation

Let `partial_V` be the unique extension to `L` of the target derivation
holding `P` fixed and sending `Q_m` to one. In the field coordinates
`P,k`, direct differentiation gives

```text
partial_V(k)=P^2/[p(k)*f_m'(v(k))].                      (6)
```

Every zero `lambda` of `f_m'` is nonzero, simple, and different from
`a`: `f_m'(0)=1` and `f_m'(a)=-m`. For each root `k0` of `v(k)=lambda`,
one has `p(k0)!=0` and `k0!=1`. The retained source curve
`k=k0` has `s!=0`, and hence `P!=0`. Formula (6) has a genuine simple
pole there, since `v'=p` and `f_m''(lambda)!=0`. None of those curves
meets the missing line, where `k=0`.

Therefore `partial_V(S)` is not contained in `S`, even though `k in S`.
The scalar field trace still exists and obeys (4), but these data cannot
be placed in the Keller polynomial trace-kernel complex by assumption.
For F-TRACE the useful next question remains an explicit map of the actual
modules, using the globally regular Keller derivations and all markings.
A bounded list of the scalar power traces in (4) adds no such map.

## Evidence and provenance

The proof of (2)–(5) uses standard field degrees, trace transitivity and
Newton sums; no novelty is claimed for those tools. Their application to
the current joint control and its retained polar class is the present
scope. The author checker reconstructs multiplication traces directly in
the `k` quotient, rather than repeating the Newton-sum recurrence. It also
differentiates in the original source coordinates and checks a retained
critical-curve specialization. Universal quantifiers follow from the proof,
not the finite replay. No unrestricted JC2 or A1 conclusion follows.
