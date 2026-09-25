# `[4,1,1]` two-simple-root continuation: first-layer compatibility

25 September 2026. **Narrowed; no full-array verdict.** This packet keeps the
source-filtered even `d>=4` range and the marked chart coordinate `s`. It
substitutes the actual ODE correction into `R1`, `J1`, and the top membership
rows. It does not solve the later rows.

## Frozen profile and exact correction

Use the selected carrier and one unchanged `P,Q in I`, with
`J_(s,t)(P,Q)=kappa!=0`, and set

```text
p=d*h, q=d*k, L=h*k-h-k, w=d*L+2, D=d*(h+k)-2,
gcd(h,k)=1, h,k>=2, d even >=4.
```

Write `x=s-a`; the ODE polynomial is
`S=sigma*x^4*(x^2-delta^2)`, where `sigma*delta!=0`. Its two simple roots
are symmetric about the multiplicity-four root `a`. The ODE survivor and
leading coefficients are

```text
Z=eta/(2*sigma*delta^2*x^3), eta!=0,
A_0=alpha*x^(2p)*(x^2-delta^2)^(p/2),
B_0=beta *x^(2q)*(x^2-delta^2)^(q/2),
G_0=c0   *x^(2w)*(x^2-delta^2)^(w/2),
lambda=beta^h/alpha^k.
```

Indeed `2*S*Z' + S'*Z=eta`. The powers are polynomials throughout the
filtered range: `p,q,w` are even and `w>=6`. The `s` in membership below
remains the original marked coordinate; only `x=s-a` is used in the ODE.

## First power/Jacobian and membership rows

Choose the rational logarithmic correction `H=A_1/A_0=p/x^2`. Then

```text
A_1=p*A_0/x^2, B_1=q*B_0/x^2,
G_1=G_0*(Z+(w/p)*H).
```

All three are polynomials: the worst central-root pole in `G_1` is order
three, absorbed by `x^(2w)`; the simple roots are not poles of `Z` or `H`.
Since `p=dh` and `q=dk`, the exact first common-power row
`h*B_0^(h-1)*B_1-lambda*k*A_0^(k-1)*A_1=0` holds. The first Jacobian row
is exactly the stated ODE with `eta` normalized by the nonzero Jacobian
constant, so this is a `J1`-compatible assignment (not a choice of
`kappa=0`).

For the top two literal membership rows define

```text
U_P=s^2*A_1-p*A_0=p*A_0*(s^2/x^2-1),
U_Q=s^2*B_1-q*B_0=q*B_0*(s^2/x^2-1),
U_W=s^2*G_1-w*G_0
    =G_0*(s^2*Z+w*(s^2/x^2-1)).
```

These are polynomials. At `x=0`, `G_0` absorbs the order-three pole in
`s^2 Z`; at `x=+-delta`, there is no pole. At infinity
`s^2/x^2-1=O(s^-1)` and `s^2 Z=O(s^-1)`, while the leading degrees of
`A_0,B_0,G_0` are `3p,3q,3w`. Thus
`deg(U_P)<=3p-1`, `deg(U_Q)<=3q-1`, `deg(U_W)<=3w-1`, as required.
Their shared exact compatibility is

```text
A_0*U_W-(w/p)*G_0*U_P=s^2*A_0*G_0*Z.
```

The parameter locus `a=0` is retained: there `U_P=U_Q=0`; for `a!=0`,
their leading degree is generally the full allowed `3p-1`, `3q-1`. The
distinct-root assumption excludes `delta=0`; no inference is made by taking
that singular limit.

## Exact remaining gap

This assignment proves compatibility only for `R1`, `J1`, and the top two
membership rows. `D>=18`, so `R2` is still a zero-shift equation on the same
arrays; `J2` involves the same `A_2,B_1,G_2` and nonzero forcing. All lower
membership rows and the actual endpoints remain active. In particular,
polynomiality of the displayed first coefficients does not prove that they
extend to a pair `P,Q in I`, and no coefficient beyond this layer is
claimed compatible. The symmetry condition is already built into `S`; this
calculation neither imposes nor relaxes it.

**First gap:** solve or contradict the coupled `R2/J2` equations with the
`j=p-2,q-2` membership rows for this same array, uniformly in the retained
parameters. No finite-row test here is promoted to an all-row conclusion.

**Mode/result:** FALSIFY the immediate first-layer obstruction; it does not
hold on this entire source-filtered `[4,1,1]` branch. Next distinct action:
eliminate `A_2,B_2,G_2` against exact `R2,J2` and the next membership rows,
preserving `a=0` and `a!=0` separately.
