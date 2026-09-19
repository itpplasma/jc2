# R29 — Luna review of note 28 `[3,2,1]` simple-zero `g9` filter

19 September 2026. Independent literal-source review of candidate commit
`305719ed0010af6c3b7ea4692631368c20c01123`; candidate parent/base is
`7cb11eed75c16d6fe2c7b9c7c9b0b912cfa4a9c0`.

## Frozen inputs and scoped repair

| input | SHA-256 |
|---|---|
| `28-triple-two-one-simple-zero-g9-filter.md` | `b706b78f3f015d08757a86d113fc77bf1d1b2eaf32e044a97e5561026d9c3ca7` |
| checker before repair | `f21a6bc599ec6919e19c43854fe333c9c6ca9292d5fa0c369c58ab67ffa109bf` |
| checker after repair | `8956442372fbce5327caf13ca4ea653bc27d41c9bf8110db1c24940d8c65e043` |
| imported `g8` checker | `0983e66ea062af8e2ced3ad2dd17db06199918efefe80b1e7a7d37bfbdc1cc39` |

The two exceptional coprimality assertions originally used multivariate
`Poly.degree()` without a generator, testing only the first variable degree.
I changed both to `.total_degree()`. The independent replay below confirms
that the intended gcds are units, so this is a verifier-strengthening repair.

## Replay and audit

The repaired checker exits with:

```text
PASS R29 [3,2,1] simple-zero g9 filter
H5!=0: Q9 degree/terms 75 2535
shared m=b*h: Q9 residual 56 783
H5=0: P9 degree 3
Res_C2(P6,P9) residual degree/terms 102 2073
scope: fixed packet-13 q=3, ell=0, r=2 [3,2,1], contacts through g9
```

I independently rebuilt the smooth branch from note 19’s literal source with
a separate no-factor coefficient recurrence. After `g2=g3=0` and the `d0`
substitution, `g9` has denominator `32768*h^31*q^15` and is cubic in `C2`.
On `H5!=0`, clearing `C2=-R5_0/K5` gives primitive content `20480`; removing
only the legal factor `h^15*q^9*m` gives `Q9` of degree `75`, `2535` terms,
and variable degrees `(7,9,9,49,23,17)`. Substitution `m=b*h` gives the
legal factor `b^3*h^17`; the quotient has degree `56`, `783` terms, degrees
`(7,14,9,34,23)`, and content one.

On `H5=0`, solving for `C1` divides only by `4*h^4*q^2`; `J5=0` remains
retained. Direct reconstruction gives `P9` denominator
`2048*h^31*q^13`, degree three, with leading coefficient

```text
-1280*h^15*m^2*q^7*(4*b*h*q + 7*h*m - 21*m*q).
```

This factor is retained and never divided out. The exact resultant with the
nonzero-leading `P6` has legal factor `102400*h^30*q^14*m^2`; its residual
has degree `102`, `2073` terms, variable degrees `(6,12,74,28,22)`, and
content one. Its total-degree gcd with `J5` is a unit. On `m=b*h`, the legal
factor is `b^2*h^22`; the residual has degree `78`, `614` terms, degrees
`(20,12,54,28)`, and remains total-degree-coprime to
`J5/(b*h^5)`.

All divisions use only `h,q,m` and the explicit `H5` pivot; the position
conditions `h*q*(h+q)*m*lambda != 0` are retained. Neither `h+q` nor
`lambda` is divided out. The other simple root remains a unit contribution
(`I_d=0`).

## First remaining obstruction

The generic residual and exceptional resultant/gcd filters remove common
hypersurface factors but do not make the remaining ideals unit. The
`P6,P7,P8,P9` system and the `g10+` contacts remain open, so no local contact
cap or `[3,2,1]` closure follows.

## Verdict

**PASS after the scoped checker repair, exact finite scope only:** note 28 is
correct through `g9` for the fixed packet-13 `q=3, ell=0, r=2` `[3,2,1]`
simple-zero chart. No local bound, explicit survivor, partition closure, or
unrestricted JC2 conclusion is supported.
