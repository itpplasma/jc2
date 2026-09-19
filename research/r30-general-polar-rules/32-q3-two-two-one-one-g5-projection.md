# R30 note 32 — q=3 `[2,2,1,1]` generic `g5` projection and legal witness

19 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED; OPEN;
independent review pending.** The q=3 frontier and unrestricted JC2 remain
**OPEN**. Companion checker:
`check_q3_two-two-one-one_g5_projection.py`.

This note records a bounded exact reduction of the generic `S != 1` chart and
an explicit legal `g5`-only algebraic family. It is not a closure result.

## Literal packet and legal chart

Start with the literal packet-13 two-double-zero profile

```text
A0=(u-a)^2*(u-a-1)^2*(u-a-k)*(u-a-l),
B0=b*(u-a)*(u-a-1),
```

after the legal weighted scaling `h=1`. The absolute position `a` is retained;
there is no translation. Put

```text
S=k+l,  P=k*l,  R=1-S+P,  T=b^2.
```

The generic interpolation chart uses `S-1 != 0`. The packet replay solves the
four `J2/J3` equations and produces primitive residuals `Qa` and `Q_(a+1)`.
Their exact fingerprints are

```text
Qa       : total degree 15, 193 terms, (deg_a,deg_S,deg_P,deg_T)=(4,9,10,2),
Q_(a+1) : total degree 15, 235 terms, (deg_a,deg_S,deg_P,deg_T)=(4,9,10,2).
```

The packet leakage numerator `L` has fingerprint `(degree, terms,
deg_a,deg_S,deg_P,deg_T)=(6,17,2,3,4,1)`. The legal generic divisor is

```text
D=T*P*R*(S^2-4*P)*(S-1)*L.                         (1)
```

Here `T`, `P`, `R`, and `S^2-4P` retain respectively `b != 0`, separation of
the double roots from the simple roots, and separation of the two simple
roots; `S-1` is the interpolation pivot; and `L` retains `lambda != 0`.
No `a`, `a+1`, discriminant, leakage, or resultant leading coefficient is
divided out below.

## Exact `T` projection

The characteristic-zero resultant in `T` factors as

```text
Res_T(Qa,Q_(a+1))
 = const*a*(a+1)*P^8*R^8*(S-1)^8*H(a,S,P),       (2)
```

where the primitive residual `H` has total degree `22`, `814` terms, and
degrees `(6,17,13)` in `(a,S,P)`. Exact gcd checks give

```text
gcd(H,P)=gcd(H,R)=gcd(H,S-1)=gcd(H,S^2-4P)
 =gcd(H,a)=gcd(H,a+1)=1.                           (3)
```

Thus (2) is a projection fingerprint only: on the legal generic locus every
common `T` root lies in the retained alternatives `a=0`, `a=-1`, or `H=0`.
The first two alternatives are legal position slices and cannot be discarded.

The exact quadratic elimination also gives

```text
U*T+V=0,                                            (4)
```

after removing only the common legal factor
`16*R^2*P^2*(S-1)^5`. The fingerprints are

```text
U*T+V : total degree 15, 295 terms, (4,11,9,1),
U     : total degree 12, 138 terms, (2,11,7),
V     : total degree 15, 157 terms, (4,9,9).
```

Moreover `gcd(U,V)=1`, `U` has a factor `S-1`, and `V` has factors
`a*(a+1)*P*R`. On `U != 0`, (4) gives the conditional substitution
`T=-V/U`; this is not used as a division in the checker. The exact identity

```text
Qa,2*V^2 - Qa,1*V*U + Qa,0*U^2 = H*W               (5)
```

has quotient `W` of fingerprint `(17,126,2,11,11)`. The `U=0` branch is
retained explicitly. The projection-only saturation of `U=V=H=0` by
`P*R*(S^2-4P)*(S-1)` returns the non-unit msolve output
`[1, 4, -1, []]:`, hence remains **OPEN**.

## Explicit legal `g5` witness

The non-unit slice output is explained by the following exact family. Set

```text
a=0,  S=2,  P=p,  T=2*p^2*(p-1)^3,
f(p)=9*p^3-32*p^2+40*p-12.                        (6)
```

Literal substitution into the regenerated residuals gives

```text
Qa       = -32*p^4*(p-1)^6*f(p),
Q_(a+1) = 0,
L        = 4*p^2*(p-1)^4.                          (7)
```

The exact gcd is `gcd(f,p*(p-1))=1`; consequently the family is on the legal
`T`, `P`, `R=p-1`, discriminant `4*(1-p)`, and leakage factors over every
root of `f`. This is a genuine legal `g5` projection survivor, so a generic
`g5`-only unit-ideal claim would be false.

An independent literal critical-branch replay through order six gives, modulo
`f`,

```text
g6(a)   = (-88*p^2+238*p-205)/108,
g6(a+1)= (-560*p^2+601*p-156)/108.                 (8)
```

Both quadratic numerators are coprime to `f`. Hence both contacts on this
explicit family are exactly six; it cannot meet the 24-unit two-double-root
budget. Equation (8) removes this witness from the high-contact branch, but
does not classify the other points of (2).

## Exact status, next contact, and nonclaims

The two full legal position slices `a=0` and `a=-1` each remain non-unit under
the exact saturated `Qa=Q_(a+1)=0` probe, as does the projection-only `U=0`
probe. The generic `g5` locus is therefore **OPEN** after the exact reduction
and witness. A remaining high-contact survivor would have to lie on the
unresolved `H=0` or `U=0` strata and pass the legal leakage/discriminant
conditions; the next bounded calculation is the pair of literal `g6`
contacts on those strata. The reviewed shared-fiber bridge can then be applied
only after those contacts are computed.

Verification:

```text
python3 research/r30-general-polar-rules/check_q3_two-two-one-one_g5_projection.py
```

This note makes no generic-dimension or finite-field-to-`Q` inference. It does
not close `S=1`, prove a generic `g6` exclusion, address other partitions or
passports, or imply unrestricted JC2.
