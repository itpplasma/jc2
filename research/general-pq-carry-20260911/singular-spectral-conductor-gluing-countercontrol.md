# Singular spectral conductor gluing survives endpoint support

12 September 2026. EXACT SINGULAR COUNTERCONTROL; evidence only. Original
unrestricted JC2 remains OPEN.

This is a hostile control for the proposed spectral Kummer/Picard route. It
shows that even when a Kummer root has divisor supported only at the zero and
infinity endpoint fibres, a singular spectral curve can retain a nontrivial
conductor gluing character. Valuation parity and endpoint divisor support do
not by themselves put the root in the singular coordinate ring.

## 1. Nodal family and normalization

For (a\ne0), take

\[
 C_a:\quad v^2=x(x-a^2)^2.
\]

Its normalization is (mathbb C[s]), with

\[
 x=s^2,\qquad v=s(s^2-a^2).
\]

The node ((x,v)=(a^2,0)) has the two preimages (s=a) and (s=-a). The
coordinate ring is

\[
 \mathbb C[s^2,s(s^2-a^2)]
 =\{E(s^2)+s(s^2-a^2)O(s^2):E,O\in\mathbb C[z]\}.
\]

The conductor in the normalization is ((s^2-a^2)\mathbb C[s]). The root

\[
 W=s,\qquad W^2=x,
\]

has divisor ([0]-[\infty]) on the normalized projective line, so its divisor
is supported entirely at the two endpoint fibres. Nevertheless (W\) is not
in the singular coordinate ring: its values at the two points over the node
are (a) and (-a), violating the conductor gluing condition. Equivalently,
its odd coefficient (1) is not divisible by (s^2-a^2).

## 2. Cuspidal limit

At (a=0), the curve is the cusp (v^2=x^3), with normalization

\[
 x=s^2,\qquad v=s^3,
\]

and coordinate ring (mathbb C[s^2,s^3]). The conductor is (s^2\mathbb C[s]).
Again (W=s\) has (W^2=x) and endpoint-supported divisor, but fails the
conductor condition and does not descend to the cusp ring.

## 3. Frontier consequence

The exact positive statement is therefore weaker than smooth Picard
rigidity: a normalized Kummer root must satisfy both the endpoint divisor
bound and the conductor gluing equations at every singular branch. A
multi-branch node retains a nontrivial gluing character even when the divisor
has no interior support. Any two-ended spectral descent theorem must include
these conductor conditions and must treat their degeneration to cusp and
zero-resultant strata explicitly.

Replay: `check_singular_spectral_conductor_gluing.py`.

Non-claims: this is an auxiliary singular spectral control, not a Magnus
realization, Keller counterexample, or unrestricted JC2 result. No smooth
Picard theorem is applied to the singular curve.
