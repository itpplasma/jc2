# R9-08 finite reconnaissance: v=0 sparse polynomiality already empties four k values modulo 1009

Status: EXACT FINITE MODULAR RECONNAISSANCE ONLY. This file does NOT lift modular emptiness to characteristic zero, supply a cutoff, or prove any all-k statement.

The checker `check_12_sparse_v0_modular_probe.py` implements the v=0 next-band formulas directly in `F_1009[delta]`, using the defining Laguerre coefficient formula and pseudo-division in y. No rational Groebner basis is computed.

For

`k in {2,3,5,7}`

(the listed values for which `theta^2=k-1/3` has a root in `F_1009`), let

`A(delta)=L_(2k-2)^(theta-(2k-2)-1)(delta)`

be the normalization denominator, let `Dnum=A*D`, and let `Fnum=A^2*F_sparse`, where

`F_sparse=y^(6k-3)(gamma+theta*y)^2+b(y-1)^2`.

The checker computes the pseudo-remainder

`R=prem_y(Fnum,Dnum)`

and then the gcd in `F_1009[delta]` of every nonzero y-coefficient of R. In all four cases it finds exactly

`gcd(coeff_y R)=A(delta)^2`                                      (1)

up to a nonzero scalar. The degrees are respectively `4,8,16,24=4k-4`, exactly `deg A^2`.

On the Laguerre chart `A(delta)!=0`, so (1) means that in these four finite characteristic-1009 cases there is no delta for which the sparse polynomiality divisibility holds. This is stronger in those finite cases than checking only the local `C0,O0` pair.

## What may and may not be inferred

May infer:

- sparse polynomiality is genuinely capable of seeing an obstruction not obviously visible from one selected contact/origin coefficient;
- after clearing the Laguerre normalization, `A^2` is a systematic common factor of the pseudo-remainder coefficient ideal in the tested cases;
- an all-k proof should seek a Bezout identity among the normalized remainder coefficients, not a root-location theorem.

May NOT infer:

- characteristic-zero emptiness for any k from the modular calculation alone;
- a universal cutoff from four k values;
- that the coefficient-gcd is `A^2` for untested k or other primes;
- that the full one-contact family is empty (only the v=0 next band was probed).

## Prediction for the symbolic proof

Normalize the pseudo-remainder by the forced factor `A(delta)^2`. The observed statement is that its y-coefficients generate the unit ideal. A uniform proof would follow from an explicit two-term or short Bezout combination derived recursively from the first-order Laguerre equation (6) of checkpoint 12.

The most promising place to search is not the full remainder: because `F_sparse=D Q` would determine the quotient Q recursively at y=0, the long zero band in `F_sparse` between degree 2 and degree `6k-3` should force a finite transfer matrix. Show that its terminal two boundary conditions have determinant equal to a nonzero closed product in k and theta. This would be a genuine all-k resultant/termination theorem and would avoid any modular lift.

## Persistence decision

**FOLLOW THROUGH.** Next executable step: derive the quotient-coefficient recurrence from `F_sparse=D Q`, exploit the zero band, and isolate its 2x2 transfer determinant. If the recurrence order grows with k rather than closing, switch to the Laguerre three-term recurrence and derive a subresultant recurrence for the normalized remainder ideal.
