# Independent review: [3,1] low-row continuation

**VERDICT: PASS WITH SCOPE.** The corrected ODE sign and the claimed
compatibility of the specified low-row prefix are correct. The prefix is not
a full coefficient array and does not establish a polynomial pair or a
completion of the finite common-power identity.

## Frozen scope

I audited only
`research/jobs/W16/strict-delta-one/strict-membership/residual-31-dge4/continuation.md`,
against the exact R/J/H system and prior reviewed ODE recorded in the freeze
file accompanying this review. The earlier `result.md` was read as a frozen
input and left intact. Scope is conditional on the reviewed selected
`q_chart=1` carrier, the [3,1] source-profile hypotheses, normalized
`A0=rho^h`, `B0=rho^k`, `G0=delta*rho^L*S`, and even `d>=4`; it makes no
source-admission, transfer, full-pair, or unrestricted JC2 claim.

The continuation patch and all cited source hashes match their recorded
SHA-256 values. `proof_context.py job` does not register this nested
continuation as a capsule; this review therefore uses the explicit frozen
files rather than a capsule lookup.

## ODE sign

Put `x=s-a`, `Delta=b-a`, and
`S=sigma*x^3*(x-Delta)`. For `Z=C/x^2`,

```text
2*S*Z' = -4*sigma*C*(x-Delta)
S'*Z   =  sigma*C*(4*x-3*Delta)
2*S*Z' + S'*Z = sigma*Delta*C.
```

Thus `2*S*Z'+S'*Z=eta` has the rational solution
`Z=eta/(sigma*Delta*x^2)`, with the positive sign. The homogeneous solution
is proportional to `S^(-1/2)`, which is not in `C(s)` for root multiplicities
`(3,1)`, so the rational solution is unique. This confirms that the
continuation corrects the negative sign in the intact original packet.

## Low R/J rows and polynomiality

In the normalized system `lambda=1`, `R_1` is
`h*B0^(h-1)*B1-k*A0^(k-1)*A1=0`, so it holds with `A1=B1=0`. In `J_1`,
the same assignment makes `Z=G1/G0`; setting `G1=G0*Z` with the corrected
ODE is exactly the required forced row. Also

```text
G1 = delta*rho^L*S * eta/(sigma*Delta*x^2)
   = (delta*eta/Delta)*rho^L*x*(x-Delta),
```

so `G1` is a polynomial. Since `A1=B1=A2=B2=0`, every term of `R_2`
vanishes. In `J_2`, its right side is proportional to `B1`, and the only
left terms not involving `A1` are proportional to `G2` or `A2`; these are
zero. The displayed `M1` residuals also follow directly:
`U_P=-p*A0`, `U_Q=-q*B0`, and
`A0*U_W-(w/p)*G0*U_P=s^2*A0*G0*Z`.

For the membership check, the ordinary `t` coefficients satisfy
`a_(p-i)=A_i` (and analogously for `Q` and `W`). In `H^P_p`, `H^P_(p-1)`,
and `H^P_(p-2)`, the only surviving contributions are respectively
`A0`, `-p*u^(3p-1)*A0(1/u)`, and
`binom(p,2)*u^(3p-2)*A0(1/u)`. Because `deg(A0)=2p` and `p>=8`, all
three are polynomials in `u`; the same argument applies to `Q` with
`deg(B0)=2q`, `q>=8`.

For `W`, the top three rows use `G0,G1,G2`; `G2=0`,
`deg(G0)=2*d*L+4=2w`, and `deg(G1)=2*d*L+2=2w-2`. With `L>=1`, each
surviving term in `H^W_w,H^W_(w-1),H^W_(w-2)` has a nonnegative power of
`u`. These are only the named top three rows. They do not certify all lower
membership rows, nor do they turn the `G_i` prefix into the coefficients of
a completed `W` from a single `P,Q`.

## Delayed power row and degree cutoff

The full relation is `B(z)^h-A(z)^k=z^D*G(z)`. The coefficient `G_r`
first occurs on its right at degree `D+r`; in particular `G1` first occurs
in row `D+1`. Since `D=d(h+k)-2`, with coprime `h,k>=2` implying
`h+k>=5`, and even `d>=4`,

```text
D >= 4*5-2 = 18.
```

The bound is attained at `(h,k,d)=(2,3,4)`. Consequently all rows through
`R_2` lie strictly before the row involving `G1`. The low assignment does
not specify the high `A_i,B_i` needed to check row `D+1` or later rows. If
all unspecified coefficients are set to zero, row `D+1` fails because its
left side is zero while its right side is the nonzero `G1`. With higher
coefficients left open, that row is an unresolved completion condition,
not a contradiction. This is precisely a low-row formal control, not a
full polynomial pair.

## First bad equation and scope boundary

**First bad equation: none among the claims audited.** The ODE sign, the
compatibility assertions for `M1,R1,R2,J1,J2`, the specified top three
membership checks, the delayed appearance of `G1`, and the cutoff `D>=18`
are correct. No later R/J/H row is certified by this prefix. The continuation
properly leaves the full-array extension question open.
