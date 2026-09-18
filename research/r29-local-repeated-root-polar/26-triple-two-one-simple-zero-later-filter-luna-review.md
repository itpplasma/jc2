# R29 — Luna review of note 25 `[3,2,1]` simple-zero later filter

19 September 2026. Independent review of the committed candidate at
`a3a2e893e940bd478aee6c05e431fecaaa5eaa69`; candidate parent/base is
`59ee70b4ead800f985b1428a2e90d8afc8b9ef09`.

## Frozen inputs

| input | SHA-256 |
|---|---|
| `25-triple-two-one-simple-zero-later-filter.md` | `9580e8f72c86c2fe3da191ad1c6b2d5422309f6180787c319e85fec21825f18e` |
| `check_triple_root_3_2_1_simple_zero_later_filter.py` | `24a42a00089d75995a783c59b9575afb07bd402bba3104e1d336d0a248e28e27` |
| imported position-honest checker | `87a6b4cd22bb95e354df289a914ba527fb47fce5b79e17f2138e7a7600808f73` |

## Replay and independent audit

The candidate checker and the note-23 dependency both pass. The later-filter
checker emits:

```text
PASS R29 [3,2,1] simple-zero g6/g7 later-contact filter
H5!=0: Q6/Q7 fingerprints (47, 350) (53, 586) and gcd=1
shared m=b*h: residual fingerprints (36, 168) (41, 232) and gcd=1
H5=0: R5_0=4*q^2*J5; g6 has nonzero quadratic C2 coefficient
scope: fixed packet-13 q=3, ell=0, r=2 [3,2,1], contacts through g7
```

I independently recomputed the literal smooth branch through `g7`. After the
legal `g2=g3=0` substitutions, the `g6,g7` numerator denominators are
`256*h^19*q^9` and `1024*h^23*q^11`, and both are quadratic in `C2`. On
`H5!=0`, clearing `C2=-R5_0/K5` with `K5^2` gives primitive contents `256`
and `384`; after the legal common factor `h^10*q^6*m`, the exact residual
fingerprints are `(47,350)` and `(53,586)` and their polynomial gcd over
`Q[C1,b,c,h,q,m]` is a unit. Substitution `m=b*h` produces the legal factor
`b*h^11`; division by it gives the stated `(36,168)` and `(41,232)` residuals,
again with unit gcd. This confirms the checker’s clearing/content logic rather
than merely replaying its hard-coded fingerprints.

On `H5=0`, solving for `C1` divides only by `4*h^4*q^2`; the exact order-five
condition is `R5_0=4*q^2*J5`, and the `g6` coefficient of `C2^2` is
`-16*h^10*m^2*q^4`, nonzero on the stated legal locus. Thus the exceptional
branch retains its order-five equation and has a genuine quadratic `C2`
pivot; it is not incorrectly split by dividing the quadratic coefficient.
The position conditions `h*q*(h+q)*m*lambda != 0` are retained, with no
division by `h+q` or `lambda`.

## First remaining obstruction

The unit gcd of the two generic residuals excludes only a common codimension-one
factor. It does not exclude their common zero locus, and it gives no bound on
the subsequent `g8` and later contacts. The `H5=0` quadratic branch is likewise
not eliminated. Hence `g6,g7` do not yet provide a legal local contribution
bound or an explicit exceptional survivor; the latter remains an open algebraic
possibility requiring later equations. The remaining simple root still has
`I_d=0`, but the `I_c>=6` locus needed for the `[3,2,1]` budget is unresolved.

## Verdict

**PASS, exact finite scope only:** note 25 and its checker correctly establish
the `g6/g7` residual filter and the H5=0 quadratic pivot for the fixed
packet-13 `q=3, ell=0, r=2` `[3,2,1]` simple-zero chart. No local bound,
simple-zero closure, `[3,2,1]` closure, or unrestricted JC2 conclusion is
supported.
