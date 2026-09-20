# Astra candidate: conductor and primitive descent at two source nodes

20 September 2026. **AUTHOR-DERIVATION; fresh Luna review required.** Astra
was given the reviewed nonmonic surface and the exact Luna failure memo at
`main@56334fda`. No JC2 conclusion, independent review, or gate receipt is
claimed here.

## 1. Finite source algebra adapter

Put `R=x^3+2x+H=y^2` and write every source polynomial uniquely as

```text
P=a(x,H)+y b(x,H),   Q=c(x,H)+y d(x,H).
```

With `[f,g]_0=f_x g_H-f_H g_x` and

```text
T(f,g)=g(f_x-R_x f_H)+2R[f,g]_0,
```

direct differentiation gives `J(P,Q)=E+y O`, where

```text
E=T(a,d)-T(c,b),
O=2[a,c]_0+d b_x-b d_x
  +R_x(b d_H-d b_H)+2R[b,d]_0.
```

Thus a Keller pair in the valuation algebra must satisfy the finite
polynomial equations `E=1`, `O=0`, in addition to exact normal-basis
membership inequalities. This is a source-algebra adapter, not an
exclusion theorem. Every fixed boundary truncation can still be matched by
the completed lift, so bounded jets are retired as a universal obstruction.

## 2. Conductor/primitive mechanism

On the central source curve `K=0`, normalization is

```text
x=z^-2,  y=z^-3+z,  R_C=C[z^2, z(1+z^4)].
```

The four roots `a^4=-1` identify the retained node pairs `a,-a`; the
conductor is `(1+z^4)C[z]`. The reviewed primitive

```text
R0=(3/5)xy-(8/5)yH,   alpha=x dy-dR0
```

restricts to `R0=3 z^-5/5-z^-1-8z^3/5` and
`alpha=(24/5)z^2 dz`.

If `P,Q in S` satisfy `J(P,Q)=1`, polynomial exactness on the original
`A2` gives `P dQ=alpha+dR` with `R in B`. Since `P dQ` and `alpha` are
regular on the reviewed surface `Y`, a negative valuation term of `R`
would produce an uncancellable pole in `dR`; hence `R in S`. Restriction to
the conductor curve then gives the necessary identities

```text
p q' = (24/5) z^2 + r',       p,q,r in R_C,
integral_{-a}^{a} p q' dz = (16/5) a^3,
p'(a)q'(-a)-q'(a)p'(-a)=16a.
```

These couple one global primitive to two literal source nodes, unlike a
target-only cycle or a one-end residue. The same necessary identities hold
for the displayed generalized charts `y=z^-3+z+z^(e+2)w`, `e>=4`, but the
full surface adapter is not asserted there.

## 3. Three mechanisms and verdicts

1. **Finite parity/membership equations.** The adapter above separates even
   and odd source parts and can test all finite normal coefficients. It is
   defeated as a universal obstruction by arbitrary-order completed lifts
   and finite-order approximants in `S`; retain only as an exact adapter.
2. **Decomposable action quotient.** The map
   `f wedge g -> [f dg]` in `Omega^1_S/dS`, evaluated at both conductor nodes,
   gives the two displayed action and tangent conditions. It is genuinely
   decomposable, not the six-term linear Jacobian span, but is falsified as
   sufficient by the explicit pair below.
3. **Global primitive/conductor descent.** The primitive descends from `B`
   to `S` and forces the two node identities. This survives as a new
   necessary lemma; its exclusion step remains open.

## 4. Explicit falsifier of the finite conditions

The pair

```text
P_c=H+V,
Q_c=(1/4)H^2+W H^2(28+27H^2)
```

lies in `S`, has `P_c|E=V`, `Q_c|E=0`, leading transverse index four,
passes both conductor actions and both tangent determinants, and satisfies
`J(P_c,Q_c)=1+O(W)`. On the central curve

```text
p=z^2,
q=z^4/4+z^5(1+z^4)(28+27z^4),
```

the actions are exactly `16a^3/5` and the tangents give `16a`. But `H^2`
divides `Q_c`, so `J(P_c,Q_c)` vanishes on the source curve `H=0`. This is
an actual polynomial non-Keller control, not a JC2 counterexample. It kills
the sufficiency of finite node actions, tangent data, and leading boundary
ramification together.

## 5. First unsupported implication and scope

The first unsupported bridge is the exact statement:

> The finite source equations, conductor actions, and nonconstant boundary
> image force a negative-valuation coefficient in `P` or `Q` (equivalently,
> no pair in `S` can satisfy the full `J=1`).

Exceptional strata: `V=0`, critical/singular boundary images, constant
boundary image, all other retained/missing components, target infinity, and
indices `e>4` remain uncovered. Localized `J=1`, cusp, cyclic-node,
boundary-unit, automorphism, and coherent-shadow controls are not silently
promoted. A formal primitive or finite truncation is not a polynomial source
pair.

## 6. Finite Luna tasks

1. Replay the parity equations, primitive descent, conductor integrals,
   tangent determinants, and `H | J(P_c,Q_c)` exactly.
2. Compute the full conormal coefficient recurrences along the conductor
   curve, retaining both node identifications and the disjoint `C_H` curve.
3. Test whether a source-polynomial correction can repair `P_c,Q_c` beyond
   the first boundary order without introducing a critical source divisor.
4. If the correction system remains compatible, record that exact survivor;
   do not label it a counterexample without `J=1` and a noninvertibility
   certificate.

**VERDICT: NEW STRUCTURAL LEMMA WITH CLEAR NEXT BRIDGE**
