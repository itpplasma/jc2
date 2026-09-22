# Independent audit: trace powers versus the retained polar class

22 September 2026. **INDEPENDENT-PASS-WITH-SCOPE.** Fresh Luna Max
reconstruction was obtained for this frozen packet; I also independently
reconstructed the field and source calculations below. No authoritative
status or source file was changed.

## Freeze

The reviewed base is
`35132f6371fd3755c5d5c29d4870cde78d1e7097`, with ordered additions
`proof.md` and `check_exact.py` and patch digest
`08b04aad7b7bf0aca27e3982f2c9a569341afae21535ad90dde1ad3f9fc34236`.
The direct input hashes are:

```text
proof.md       1a9e45a5bd097a1f8185f8e897a56ed16e2e6f9d5193a78c582b2e8c47ce5a46
check_exact.py 95aa9cdc1ee2f6ade268d9c989af77578eee41dc29c5f9feec6c8cb7da4d8719
```

The closest reviewed source records used for the geometric carrier and the
fixed-`P` pole class were read at these current content hashes:

```text
frontier-max/proof.md                              4b825d72d9144b3ac3ef0bf9496d0ed1fe551e4d5fc6f9575cd29df716dea605
frontier-max/review-luna-20260922/review.md       c694a9d975f3305e76bfb94c03cc1e7a17458150b7e0d3b87d3dbbb6d0b6301f
retained-pole-first-integrals/proof.md            8c38f39bffc43202b8ca66dbdb0090786e06dcd5dd79f9d9de9c552e6d0ad394
retained-pole-first-integrals/review-luna-20260922/review.md
                                                    cf3aa29f0f419494924aeeee43100aab0b36851e630ea2fa61a64faa5f94257b
```

## Verdict

**VERDICT: PASS WITH SCOPE.** There is no unsupported mathematical bridge in
the frozen trace-power control. Its conclusion is an exact family of
non-Keller controls. It is not a Keller counterexample, a universal A1
theorem, or an A0/C0 trace-kernel obstruction.

## Reviewed scope

I audited the all-parameter field construction for every `m>=1`, including
the `m=1` Newton-sum edge; the tower
`K=C(P,Q_m) subset E=C(P,v) subset L=C(P,k)`; the first vanishing and first
nonzero scalar traces; the full characteristic polynomial; the same-member
moment/jet conjunction; the actual-source retained pole class; and the
failure of the polynomial target derivation on retained critical curves.
The actual smooth partial normalizer and all-moment chart facts are imported
only at the reviewed scope of the cited joint-control packet (Sections 2--5).
No later degree-face strengthening is needed here.

## Reconstruction and evidence

Set `k=1+s^2t`, `v=k^2(k-1)`, `p=v'=k(3k-2)`, and
`a=-4/27`. With

```text
P=s p(k),  Q_m=f_m(v(k))/P^2,  Q0=v(k)/P^2,
f_m(z)=z-z^(m+1)/a^m,
```

the cited factorization `p(k)^2 q_m(k)=f_m(v(k))` makes `Q_m` a source
polynomial. The rational identities

```text
s=P/p(k),  t=(k-1)p(k)^2/P^2
```

give `L=C(P,k)=C(s,t)`. Since `v(k)` and `f_m(v)` have degrees `3` and
`3(m+1)` as rational maps, respectively,

```text
[L:E]=3,  [E:K]=m+1,  [L:K]=3(m+1).
```

Equivalently, after substituting independent `U,V`,
`v(k)^(m+1)-a^m v(k)+a^m U^2V` is monic of degree `3(m+1)` and is the
minimal equation of `k` over `C(U,V)`. This is a function-field degree
calculation; no source divisor is deleted.

In `E/K`, `v` has minimal polynomial

```text
Z^(m+1)-a^m Z+a^m P^2 Q_m.
```

Newton identities therefore give `Tr_E/K(v^j)=0` for `1<=j<m` and
`Tr_E/K(v^m)=m a^m`. For `m=1`, the first range is empty and the second
identity is `Tr(v)=a`, so the edge case is included. Trace transitivity and
`Q0=v/P^2` give

```text
Tr_L/K(Q0^j)=0                         (1<=j<m),
Tr_L/K(Q0^m)=3m a^m/P^(2m) != 0.
```

Substitution `v=P^2Q0` gives the monic minimal polynomial

```text
Z^(m+1)-a^m P^(-2m) Z+a^m P^(-2m) Q_m
```

of `Q0` over `K`. Since `L/E` has degree three and `Q0` lies in `E`, the
full characteristic polynomial on `L/K` is its cube. The coefficient
`P^(-2m)` is genuinely outside the target ring `C[P,Q_m]`, so the packet
does not claim vanishing of the entire characteristic polynomial or all
trace powers.

The same `m` controls every part of the joint example. The reviewed source
chart has `J_(c,u)(P,Q_m)/u = 1 mod u^(2m)` and all target moments vanish.
Indeed the primitive at `c=0` reduces to

```text
s^(i-2j-2) integral_1^0 p(k)^i q_m(k)^j dk.
```

The residue can be nonzero only when `i-2j=1`; there it is the integral of
`v'(k)f_m(v(k))^j` from `1` to `0`, which is zero because `v(0)=v(1)=0`.
Choosing one `m` with `m>r` and `2m>=h` gives the claimed simultaneous
control for any fixed positive `r,h`.

The retained pole is independent of `m`: the fixed first coordinate has
all rational exact mates `Q0+h(P)`, `h in C(P)`, and no polynomial one.
The reduced fibre `P=0` has the three disjoint components `s=0`, `k=0`, and
`3k-2=0`. Since

```text
Q0-a/P^2=(3k+1)/(27 s^2 k^2),
```

the order-two principal-part vector is `(0,0,a)` modulo the diagonal,
with `a=-4/27`, hence nonzero. In the selected missing chart,
`P=c(3cu-2)` and
`Q0=u^2(cu-1)/(3cu-2)^2`; `Q0` is regular along the entire missing line
`u=0`, so the pole class is retained on the original source.

Finally, the field derivation holding `P` fixed and sending `Q_m` to one
satisfies

```text
partial_V(k)=P^2/[p(k) f_m'(v(k))].
```

The roots of `f_m'` are nonzero, simple, and different from `a`. Every
solution of `v(k0)=lambda` therefore has `p(k0)!=0`, `P!=0`, and gives a
simple pole on the retained source curve `k=k0`. These curves avoid the
missing line `k=0`. Thus the scalar field traces cannot be inserted into a
polynomial Keller trace-kernel complex: here `partial_V(S)` is not contained
in `S`, and `Q0` itself is rational.

## Exact checks

The supplied checker passes:

```text
PASS: 68 exact source, field-trace, characteristic, and pole checks
```

The clean-room oracle
`review-luna-20260922/independent_oracle.py` has SHA-256
`1b96173d0132a0c9d1d76c14e9c262764c60a787d7aaa08436d11cd4d9ca81c0` and
passes 79 checks. It uses a direct resultant for the full characteristic
product, an independent Newton recurrence, direct source-coordinate
Jacobians, exact moment integrations, and critical-factor gcds; it does not
reuse the supplied quotient-remainder trace routine.

## First bad bridge

None. No mathematical repair is required. The only possible adjustment is
editorial: if “through order `h`” is defined to include the coefficient of
`u^h`, choose `2m>=h+1` instead. The stated finite-jet obstruction is
unchanged.

## Conditional suffix that survives

For every fixed finite `r,h`, one member of the same polynomial family has
all target moments zero, normalized Jacobian one to the requested finite
order, first `r` scalar traces zero, a nonzero retained rational-mate pole
class, and retained critical-curve poles for the lifted target derivation.

## Unnecessary dependencies

The degree-face/common-power strengthening and the later target-postcomposition
details are not used. The supplied checker is bounded replay; the universal
quantifiers follow from the field, Newton, residue, and pole arguments. The
fixed-`P` mate classification and the actual-source normalizer are imported
only at their already reviewed scopes.

## Non-claims

This packet does not claim a Keller pair, a polynomial counterexample, a
universal W16/A1 conclusion, vanishing of all scalar traces, vanishing of
the full characteristic polynomial, or a map into
`K0/(D_U K0+D_V K0)`. Model agreement and exact replay do not promote any of
those claims.

## Reopening condition

To use this control against A0/C0, one would need a separately proved
source-global module morphism identifying these rational pole classes with
the Keller trace-kernel complex, or an argument using the exact global
Jacobian and globally regular Keller derivations. More finite scalar traces,
moments, or transverse jets do not supply that missing map.
