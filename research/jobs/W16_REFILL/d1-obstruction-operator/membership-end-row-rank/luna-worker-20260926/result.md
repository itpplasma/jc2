# Same-array polynomial form of the repeated-root Euler row

26 September 2026. **Exact insertion; no profile verdict.** Consumer
`W16_INTEGRALITY`; scope is the unchanged q=1 source system and the
fixed-P finite solve in the dispatched packet. This records one exact way
to couple the ODE/Euler filter to the same coefficient arrays while retaining
all repeated-root zeros. It does not eliminate the augmented minors.

## Polynomial Euler equation in the shared arrays

Use the packet's reciprocal arrays and ordinary leading coefficients
`A0=alpha*r^h`, `G0=gamma*r^L*S`, with `alpha*gamma*r*S` nonzero as
polynomials, `L=hk-h-k`, and the same first corrections `A1,G1`. The reviewed
first-Jacobian equation is

```text
Z = G1/G0 - (w/p)*A1/A0,
2*S*Z' + S'*Z = eta,                 eta != 0.
```

Set the polynomials

```text
D0 = A0*G0,
N0 = A0*G1 - (w/p)*G0*A1.
```

Then `Z=N0/D0`. Clearing the rational derivative gives the exact polynomial
identity

```text
2*S*(N0'*D0 - N0*D0') + S'*N0*D0 - eta*D0^2 = 0.       (Epoly)
```

This is equivalent to the Euler row in the fraction field because `D0` is
a nonzero polynomial. It is also a coefficientwise identity in `C[s]`;
no root or factor of `r` or `S` is canceled. Therefore (Epoly) can be
adjoined directly to the coefficient ideal for `P` and the same `Q` solve,
before the all-maximal-minor patch test. In particular it remains valid when
`r` has repeated roots and when `S` has repeated roots. The profile's scalar
and root-distinctness opens, if any, remain separate conditions.

## Repeated-root check and limitation

For the marked aligned quartic sample `d=3,h=2,k=3`,
`p=6,w=5,r=s^6`, `S=s^4`, `A0=s^12`, `G0=s^10`, the known same-array
first-layer assignment is

```text
A1=6*s^10,
G1=(kappa/3)*s^7 + (C+5)*s^8.
```
It gives `Z=(kappa/3)*s^(-3)+C*s^(-2)` and hence
`2*S*Z'+S'*Z=-2*kappa/3`; thus (Epoly) holds with
`eta=-2*kappa/3` for every resonance constant `C`. This confirms that the
repeated-root Euler row is a genuine constraint on the same coefficients,
but that its top Laurent slope alone does not force `kappa=0` on this
surviving quartic sample. It remains only a first-layer assignment: it has
not passed all power rows, all later Jacobian rows, both endpoint rows, and
every literal membership row as one full pair.

The exact remaining task is to append (Epoly), the complete fixed-P affine
system, and each profile's defining equations to one parameter ideal, then
eliminate on every maximal-minor patch while retaining
`tau*kappa*Hprofile!=0`. No such all-patch elimination or full-array point
is supplied here. Constant rank still proves uniqueness only for each fixed
`P`; this Euler insertion proves neither emptiness nor nonemptiness of the
varying-P open consistency locus. No source/cover transfer or W16/JC2
conclusion follows.
