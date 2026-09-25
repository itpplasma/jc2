# Independent audit and cubic-root first-jet control

25 September 2026. **PASS WITH SCOPE; full array remains open.** I audited the
112-line cubic-root packet against the frozen selected-carrier coefficient
system, the independently reviewed rational ODE classification, and the
Moskowicz source-degree filter. No invalid bridge occurs in its stated claims:
the cubic ODE pole is canceled at the root, and the displayed elementary
degree comparisons pass for every even `d>=6`, coprime `h,k>=2`. This does not
give an all-row solution or exclusion.

## Frozen inputs

The audited packet is `result.md` (SHA-256
`505f7a2876e0d516a7c7aedcbf8693bcdc4315ea012b7414794ff51014d22ece`), with
its `freeze.json` (SHA-256
`fddb2833ce94e03da3455d42b4aa51d2cc294a160857f845c585b1b452b071a3`), based
on `b64656298e6c03aa1b47fb0bba86a9c7caa3f68d`. Input digests are recorded in
the adjacent `freeze.json`. In particular, the exact-system input and its
independent review match the candidate freeze; the ODE classification and its
independent review and the source-filter review match their frozen digests.

## Pole and degree audit

Write `x=s-a`, `m=3d/2`, `L=hk-h-k`, and absorb nonzero constants into
`alpha,beta,c0`. Then

```text
A0=alpha*x^(mh), B0=beta*x^(mk),
G0=c0*x^(mL+3), S=sigma*x^3, Z=-eta/(sigma*x^2).
```

The M1 right side is
`s^2*A0*G0*Z=-(eta/sigma)*s^2*A0*G0/x^2`. It is a polynomial: `A0*G0`
contains `x^(m(h+L)+3)`, and `m(h+L)+1>=1`. Its order at `a` is at least
`m(h+L)+1`; if `a=0`, the `s^2` factor adds two more. Its degree at infinity
is `deg(A0)+deg(G0)` because `s^2/x^2` has degree zero and leading coefficient
one. The two cited capacities both dominate it:

```text
(deg A0 + deg G0) <= (3p-1 + deg G0)  iff  3p/2 >= 1,
(deg A0 + deg G0) <= (3w-1 + deg A0)  iff  3dL/2+3 <= 3dL+5.
```

Here `p=dh>=12`, `w=dL+2`, and `L>=1`, so both hold uniformly. Thus the
packet's pole cancellation and degree statements are correct. These are
necessary first-row tests, not solvability of all membership rows.

## Exact first-jet no-go for the proposed obstruction

There is a uniform nonzero-`kappa` assignment satisfying the first common-power
row, the first Jacobian row, and the top-two endpoint membership combinations
for `P,Q,W`. Set

```text
A1=B1=0,  G1=G0*Z=-(eta*c0/sigma)*x^(mL+1),
eta=-2*sigma*kappa*beta^(h-1)/(alpha*c0*d).
```

This is polynomial. The first power row is zero on both sides. The `J_0` row
holds since `w*(A0'/A0)=p*(G0'/G0)`. Substitution in `J_1` reduces, using
that equality, to
`-A0*G0*(p*Z'+(A0'/A0)*Z)`; with
`A0'/A0=3p/(2x)` and `2SZ'+S'Z=eta`, this equals
`h*kappa*B0^(h-1)` under the displayed eta. For the membership endpoint
combinations,

```text
UP=s^2*A1-p*A0=-p*A0,
UW=s^2*G1-w*G0=G0*(s^2*Z-w),
A0*UW-(w/p)*G0*UP=s^2*A0*G0*Z.
```

`deg(UP)=3p/2<=3p-1`; `UW` is polynomial and has degree at most `deg(G0)`,
which is at most `3w-1`. The analogous `Q` endpoint combinations are
`B1=0` and `s^2*B1-q*B0=-q*B0`, within the bound. Hence even the simultaneous
first power/Jacobian rows and these literal top endpoint tests do not exclude
any parameter in this cubic-root range.

This construction is only a first-jet control. It does **not** assign `A_i`,
`B_i`, `G_i` for `i>=2`; it does not establish the other `H_j` rows, `R_m`, or
`J_m`, and is not a polynomial pair. The first unresolved implication remains
the full same-array system. In particular, the exact control above is not an
all-row nonzero-J control and supports no W16 promotion.

## Verdict

**First invalid bridge in audited claims: none.** The useful new narrowing is
the uniform exact first-jet compatibility above, which rules out deriving the
desired contradiction from the cubic ODE plus `R_1,J_0,J_1` and the top-two
membership endpoint bounds alone. All literal membership rows and all higher
common-power/Jacobian rows remain open.
