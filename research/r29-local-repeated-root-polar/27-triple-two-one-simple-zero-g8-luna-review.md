# R29 — Luna review of note 26 `[3,2,1]` simple-zero `g8` filter

19 September 2026. Independent literal-source review at base
`73d0a1bcb9dbfbf9020af583d2f6e26c48e81873` (candidate worktree parent).

## Frozen inputs and scoped repair

| input | SHA-256 |
|---|---|
| `26-triple-two-one-simple-zero-g8-filter.md` | `a8b7e84318ee330aab41156efdc2bdf4e06d213ecc6bce645ebbb8a53b40aad9` |
| checker before repair | `1acd7e9249b939dcbbfc7d5a61b9c4d07971f39dd50da35454567acedc3cab04` |
| checker after repair | `0983e66ea062af8e2ced3ad2dd17db06199918efefe80b1e7a7d37bfbdc1cc39` |
| imported position-honest checker | `87a6b4cd22bb95e354df289a914ba527fb47fce5b79e17f2138e7a7600808f73` |

The two exceptional coprimality assertions originally used multivariate
`Poly.degree()` without a generator, which checks only the first variable
degree rather than total degree. I made the minimal checker-only repair to
`total_degree()` in both assertions. An independent replay below confirms the
claimed gcds are units, so this is a verifier-strengthening repair, not a
mathematical change.

## Replay and audit

The repaired checker exits with:

```text
PASS R29 [3,2,1] simple-zero g8 and H5=0 next filter
H5!=0: Q8 degree/terms 70 1694
shared m=b*h: Q8 residual 53 589
H5=0: P6/P7/P8 degrees 2 2 3
Res_C2(P6,P7) residual degree/terms 68 284
scope: fixed packet-13 q=3, ell=0, r=2 [3,2,1], contacts through g8
```

I recomputed `g8` through the original note-19 `smooth_branch`, not the
candidate helper. After `g2=g3=0` and the `d0` substitution, the generic
`g8` denominator is `4096*h^27*q^13`, its `C2` degree is three, and the
primitive cleared numerator has content `4096`. Removing only the legal
factor `h^15*q^9*m` gives `Q8` of total degree `70`, `1694` terms, and
variable degrees `(7,9,9,45,21,16)`. Substitution `m=b*h` gives the legal
factor `b^2*h^16`; its quotient has degree `53`, `589` terms, and degrees
`(7,14,9,33,21)`. The prior `Q6,Q7` shared residual gcd remains a unit.

On `H5=0`, solving for `C1` divides only by `4*h^4*q^2`. Direct numerator
reconstruction gives

```text
P6/(32*h^19*q^7): degree 2,
P7/(64*h^23*q^9): degree 2,
P8/(256*h^27*q^11): degree 3,
```

with leading coefficients
`-16*h^10*m^2*q^4`,
`-24*h^10*m^2*q^4*(2*b*h*q+3*h*m-9*m*q)`, and
`-256*h^15*m^2*q^7`, respectively. The first is nonzero on the legal
`h*q*m` locus; no illegal split by the `P7` pivot is made. The exact
`Res_C2(P6,P7)` has the displayed legal factor
`576*h^21*m^3*q^10`; its residual has degree `68`, `284` terms, variable
degrees `(2,9,49,18,15)`, and is coprime in total degree to `J5`. On
`m=b*h`, the legal factor is `b*h^15`; the residual has degree `52`, `164`
terms, degrees `(14,9,35,18)`, and remains coprime to
`J5/(b*h^5)`. These are independently checked unit gcds, not merely
first-variable degree tests.

All divisions retain the position-honest conditions
`h*q*(h+q)*m*lambda != 0`. The Hensel and pivot divisions use only `h,q,m`
and the explicitly split `H5`; neither `h+q` nor `lambda` is divided out.
The remaining simple root is still a unit contribution, `I_d=0`.

## First remaining obstruction

The generic residual and exceptional resultant gcd statements remove common
hypersurface factors only. They do not make the simultaneous zero ideals
unit, and they provide no bound on `g9` and later contacts. The H5=0 branch
also remains a genuine coupled `P6,P7,P8` system. Thus no local contribution
bound, explicit surviving legal point, or `[3,2,1]` closure follows here.

## Verdict

**PASS after the scoped checker repair, exact finite scope only:** note 26 is
correct through `g8` for the fixed packet-13 `q=3, ell=0, r=2` `[3,2,1]`
simple-zero chart, including the stated generic and exceptional filters. The
`g9+` systems and all local/budget closure claims remain open; no full
`[3,2,1]` or JC2 conclusion is supported.
