# Chunk 8 — final H10 I1 source equation and equality-order marks

Date: 2026-09-16
Current main at chunk start: `4e547206fa4cb54efb3dbe521851959da1bd8575`.
Relevant moved sibling: R12-03 all-strata separator at
`76d028e0002e61e0c7551604ab64c0503727bae6`; R12 controller remains
`d77dd5c4638d062010febbe115fa059e395c4d66`.

**FOLLOW THROUGH**

## Next executable target

Reconstruct the exact post-collapse quantities `M,T_0,C_0` from their upstream
source/equality-order definitions and solve the last sourced moment equation

    I_1'=-kappa*C_0,
    C_0=w/M-T_0/M^2.                                    (1)

After the already established one-root reduction

    M=mu*v^b,

compute the complete principal part of `C_0 dv` at the unique root and at
infinity. Rational integrability of (1) is equivalent to vanishing of every
simple-pole residue. The aim is to transport the ORIGINAL endpoint/source
marks to the coefficient of `v^(b-1)` (or its correctly shifted analogue) in
`T_0` and determine whether the required residue cancellation is impossible.

The source equation is one-dimensional only after the exact unit-triangular
moment transform; all homogeneous constants and original marks remain. No
extra equation will be manufactured from the Euler potential or bottom
cochain.

## New sibling information

R12-03 confirms that a normalized global linear adjoint need not exist over
all nonreduced strata and that its positive-weight adjoint does not extend
through arbitrary H6 negative-weight terms. Its newer Newton/excess passes do
not, by themselves, close the surviving `Delta!=0` source-minor family.
Therefore the present attack stays on the literal scalar condition (1) and
must retain those marks exactly.

## Predictions before any computation

If, after translating the unique root to `v=0`, `w=v+w_0` and
`M=mu*v^b`, then

    w/M = mu^-1*(v^(1-b)+w_0*v^(-b)),
    T_0/M^2 = mu^-2*T_0*v^(-2b).

The residue of `C_0 dv` is therefore controlled by the coefficient

    [v^(2b-1)] (mu*w*v^b - T_0).                         (2)

Equivalently, if `w=v` after the permitted translation, the sole source
residue is

    -mu^-2 * [v^(2b-1)]T_0

except in the exceptional exponent where the `w/M` term itself contributes.
This is only a coordinate prediction. The exact definitions of `w`, `T_0`
and the permitted translation must be reconstructed before (2) is consumed.

A PASS means only that the residue formula agrees with the exact collapsed
system. H10 closes only if the transported full marks force the residue to be
nonzero on every surviving stratum. If they allow the cancelling coefficient,
that is a rigorous no-go and the mission pivots immediately.
