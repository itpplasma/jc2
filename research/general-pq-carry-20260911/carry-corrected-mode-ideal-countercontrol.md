# Carry-corrected endpoint image: non-coprime mode countercontrol

12 September 2026. PROVED-HERE-scoped hostile control. Original unrestricted
JC2 remains OPEN.

## Working packet

TERMINAL CLAIM: unrestricted JC2 over `C`, or an exact genuine plane Keller
counterexample.

ESTABLISHED: the carry-corrected endpoint image is finite, but its endpoint
digits do not force a retained non-coprime Magnus mode to vanish.

FIRST GAP: construct a universal tail-to-digit producer that survives the
carry correction, nonlinear same-row forcing, both endpoint jets, and source
descent.

FALSIFIER: an exact endpoint image with nonzero carry digits and a retained
mode whose finite tail generators all vanish.

## Exact control

Take

```text
alpha=1, beta=3, Delta=2,
p=8, q=12, d=4, a=2, b=3,
J=w^4*(w-1)*(w-2), G=J^2.
```

The monic approximate fourth root of `G` is

```text
H=w^3-(3/2)w^2-(1/8)w-(3/16).
```

The exact `H`-adic carry digits in

```text
G=H^4+G_2 H^2+G_1 H+G_0,
deg(G_i)<3,
```

are

```text
G_0=13815/131072 +(4437/32768)w +(30079/32768)w^2,
G_1=4551/8192 +(1369/4096)w,
G_2=-9/128 -(3/32)w -(37/32)w^2.
```

All three lower digits are nonzero. The marked endpoint condition holds:
`w^8 | G`, with exact marked order `8=d*Delta`.

Activate the globally eligible non-coprime mode `a_10 != 0`. Its delay is

```text
s=(q-10)*Delta=4,
F=G^(10/4)=J^5.
```

Thus the endpoint hatted data

```text
Ahat=G^2=J^4,
Bhat=G^3+a_10*x^4*J^5=J^6+a_10*x^4*J^5
```

have the exact weighted bracket zero below scalar order. With
`u=p*Delta=16` and `v=q*Delta=24`, the perturbation is

```text
(-u*Ahat)*(J^5)' - Ahat'*(4-v)*J^5 = 0.
```

The mode also exactly saturates marked descent:
`ord_w(J^5)=20=q*Delta-s`.

## Scalar-order lone-row obstruction

Keep all other subscalar rows zero and allow only polynomial corrections
`x^40 U(w)` in `Ahat` and `x^40 V(w)` in `Bhat`. Their scalar-row bracket is

```text
E_40=24*(J^6 U)' - 16*(J^4 V)'.
```

It vanishes to order at least fifteen at `w=0` for every polynomial `U,V`,
whereas the Keller scalar row is the unit `1`. Thus the retained polynomial
mode itself cannot be repaired by a lone polynomial scalar-row correction.
Any scalar carrier must involve lower-row cross terms, a non-common normal
slice, or the canonical negative projection. This is conditional local
cohomology, not a global tail theorem.

The forced scalar tail does not repair this isolated sector either. With
`T_40=x^40(eta*w+rho)`, its exact contribution is

```text
[x^40]E(Ahat,T)=-16*J^3*(eta*J+4*J'*(eta*w+rho)).
```

Thus the scalar-row image is zero in `C[w]/(J^3)`, while the Keller unit class
is nonzero there. No completion of the restricted form
`Ahat=J^4`, `Bhat=J^6+a_10*x^4*J^5+x^40(eta*w+rho)` can satisfy a nonzero
scalar row.

The same local construction can be placed independently at zero and infinity
with the same global Magnus coefficient. The shared coefficient then multiplies
zero finite tail at both ends, while the endpoint carry digits remain nonzero.

## Scope

This is not a Keller pair: the displayed endpoint pair has zero scalar
bracket, and it is an endpoint/formal control only. It refutes the proposed
producer implication

```text
carry-corrected endpoint image + marked descent + isolated non-coprime mode
=> mode vanishes or endpoint digits vanish.
```

The valid conditional mechanism remains the isolated/no-forcing radical
criterion: if the first `p-1` negative-root rows vanish and
`(p-1)*beta+1 >= deg(rad(G))`, then `G=J^(d/gcd(d,r))`. This control lies in
the excluded non-coprime polynomial-mode stratum `d | e*r` with `e=2`.

This quotient obstruction still allows added intermediate `A_i,B_j` rows,
nonlinear same-row forcing, other Magnus columns, and other inverse sectors.
The remaining producer must exclude that stratum using those full nonzero
transport equations or identify the two endpoint jets through original-plane
descent. Replay:
`check_carry_corrected_mode_ideal_countercontrol.py`.
