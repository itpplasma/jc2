# Chunk 7 — transverse derivation and stable-lattice attack

Date: 2026-09-16
Current main re-fetched unchanged at `4e547206fa4cb54efb3dbe521851959da1bd8575`.
Relevant sibling heads rechecked: R12-01 `39e33fe4faa96de370ff17f57253df5a8c3da988`; R12-04 `8f55a41f3c13a302c0c5d25437ac7cfadceb493d`; R12-15 `4823b672328a45217266dad3b6ee08f77d852df3`.

**INVENT NEW PATH**

## New structural observation to prove and exploit

Choose integers `a,b` with `a*m+b*n=1` and put

    zeta=Q0^m/P0^n,
    r=P0^a Q0^b,
    W=-b P0 dP + a Q0 dQ.

Then

    W(r)=0,
    W(zeta)=zeta,
    [V,W]=0.

For the exact R12-04 binomial defect

    Delta=Q0^m-Lambda P0^n,

one has

    W(Delta)=a*m Q0^m+b*n Lambda P0^n,

so along `Delta=0` with `P0 Q0` a unit,

    W(Delta) = Lambda P0^n,

which is a unit at the generic point. Thus W is TRANSVERSE to the explicit
affine branch divisor of the algebraized terminal eigenfunction.

R12-01 proves that a finite full-rank lattice/order stable under a derivation
which is transverse to a monic branch divisor cannot retain ramification.
This gives a much sharper target than V-stability, because Delta itself is a
V-eigen divisor and hence V does not remove its ramification.

## Next executable target

1. Prove the displayed W identities and compute its induced derivation on the
   terminal constant field `C(z)` from `psi=k^m/h^n`.
2. Show that the finite constant-cover field underlying the algebraic
   eigenfunction is precisely a finite differential extension of
   `(C(psi), psi d/dpsi)` in which W lifts to a rational vector field on z.
3. Determine whether the COMPLETE H9/H10 marked source equations naturally
   provide a finite `C[zeta]` or `C(P)[Q]` lattice stable under W (or under a
   scalar multiple which remains transverse at Delta).
4. If the literal raw coefficient module is not such a lattice, identify the
   exact denominator/pole term preventing stability and compare it with the
   final H10 `I_1` source equation.

## Falsifiers

- V-stability alone is insufficient because V(Delta)=mn Delta.
- `C[z]` on the angular cover is not automatically finite over `C[psi]`:
  the point z=infinity lies over the finite value Lambda and must be included
  in the integral normalization.
- A derivation on the function field always extends uniquely; this does NOT
  mean it preserves the normalization/order.
- Any proposed finite lattice must be finite and full-rank over the stated
  base ring, not merely a vector space over its fraction field.
