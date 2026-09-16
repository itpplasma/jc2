# R9-08: exact two-modulus CRT for the m=0 connection polynomial

Status: AUTHOR DERIVATION / partial construction. This continues the exact `SL_2` normal form of the preceding checkpoint and retains the full residual. It is not an emptiness theorem.

Keep

`P Y-2N Z=1`,                                                        (1)
`(P Z)'=1+3yNY`,                                                     (2)

with `gcd(P,N)=1`, `P(0)!=0`, and in the m=0 target `ord_0 N>=2`.

## Lemma 1 — two exact congruences for Y

Reducing (1) modulo `N` gives

`P Y = 1  (mod N)`.                                                  (3)

Reducing (2) modulo `P` gives

`P' Z = 1+3yNY  (mod P)`.

But (1) modulo `P` gives `-2NZ=1 (mod P)`. Because `2yN` is a unit in `C[y]/(P)`, eliminate `Z` to obtain

`6yN^2 Y + P' + 2N = 0  (mod P)`.                                   (4)

Equivalently,

`Y = P^{-1}                         (mod N)`,
`Y = -(P'+2N)/(6yN^2)              (mod P)`.                         (5)

No discriminant or root splitting is used; (4) holds in the complete nonreduced quotient by P.

Since P and N are coprime, (5) determines one canonical residue class

`Y_* in C[y]/(PN)`, `deg Y_* < 2ell-1`.                              (6)

Every full m=0 solution therefore has

`Y=Y_*+PN K`                                                         (7)

for a polynomial K.

## Degree threshold

The exact degree from the SL2 normal form is

`deg Y=2d-1-ell`.                                                    (8)

Thus when

`2d < 3ell`,                                                         (9)

one has `deg Y < deg(PN)=2ell-1`. In that high-pole-mass range the full equation leaves NO free CRT correction K: necessarily

`Y=Y_*` as an ordinary polynomial of degree exactly `2d-1-ell`.      (10)

This does not by itself prove that the canonical representative has the wrong degree. It converts the high-pole sector into a concrete canonical-remainder/termination test depending only on `(P,N)`, with every multiplicity retained.

When `2d>=3ell`, the residual freedom is compressed to the single polynomial K of (7), with

`deg K=deg Y-(2ell-1)=2d-3ell`                                      (11)

provided the top term is present. The boundary `2d=3ell` permits a constant correction after accounting for the strict `<2ell-1` degree of `Y_*`.

This is a second, different compression from the one-modulus Bezout completion in the preceding checkpoint. Here BOTH the determinant and the differential residual have been consumed before the free polynomial appears.

## Marked-origin consequence

Equation (2) and `ord_0 N>=2` imply

`(PZ)'=1+O(y^3)`,

and with `PZ=A/b` vanishing at zero,

`PZ=y+O(y^4)`.                                                       (12)

More generally if `ord_0 N=2k-2`, then

`PZ=y+O(y^(2k))`.                                                    (13)

Thus all marked low A-coefficients through degree `2k-1` are built into the polynomial CRT system; they are not separate prefix assumptions.

## Prediction before the next computation

In the high-pole range (9), the canonical `Y_*` is overdetermined: its residue modulo N is an inverse of P, while its residue modulo P contains the derivative P'. The next test is whether its top `ell-d` coefficients can vanish under the residue-one pole equations and the marked origin order. A uniform nonvanishing theorem here would close an unbounded high-pole sector without root classification.

If those coefficients can vanish on hostile CRT profiles, the route will be recorded as insufficient and the square condition `PW=q^2/(4b)` will be added before any further degree claim.

## Persistence decision

**FOLLOW THROUGH.** Next executable step: evaluate the canonical CRT degree-defect on the one-contact Laguerre family and on the known arbitrary-prefix hostile profiles. This is a falsification test for the proposed high-pole obstruction, not a finite proof. Then seek a symbolic leading-remainder formula if the prediction survives.
