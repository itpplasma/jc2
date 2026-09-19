# R29 — Luna review of note 31 `[3,2,1]` simple-zero `g10` checkpoint

19 September 2026. Independent literal-source review of candidate commit
`c198a660e8d7d07bec419e9a7738f1e23fa51ba4`; candidate parent/base is
`1be1001c334c1d68542c060ceb12a9285820108e`.

## Frozen inputs

| input | SHA-256 |
|---|---|
| `31-triple-two-one-simple-zero-g10-checkpoint.md` | `477ac31f9055b790445aeb52287f8ceb1847472d1a0ae4dd6bf0d1151e1a124b` |
| `check_triple_root_3_2_1_simple_zero_g10_checkpoint.py` | `58afb65e86f813dcb092dcbd80cc689c59915e8fd189358cf6560d501dcc6522` |
| imported `g9` checker | `8956442372fbce5327caf13ca4ea653bc27d41c9bf8110db1c24940d8c65e043` |

## Replay and audit

The checkpoint checker exits with:

```text
PASS R29 [3,2,1] generic simple-zero g10 checkpoint
H5!=0: Q10 degree/terms 92 5593
H5=0: P6..P10 degrees (2, 2, 3, 3, 4)
H5=0: P10 leading coefficient -3072*h**20*m**2*q**10
scope: fixed packet-13 q=3, ell=0, r=2, m!=b*h chart through g10
```

I independently rebuilt the smooth branch through `g10` from the literal
note-19 source with a separate no-factor coefficient recurrence. The generic
`g10` numerator has denominator `65536*h^35*q^17` and degree four in `C2`.
After clearing `C2=-R5_0/K5`, the primitive content is `98304`; removal of
only the legal factor `h^20*q^12*m` gives `Q10` of total degree `92`, `5593`
terms, variable degrees `(9,12,12,60,28,21)`, and content one.

For `H5=0`, solving for `C1` divides only by `4*h^4*q^2` and retains `J5=0`.
The independently reconstructed cleared numerators have denominators and
`C2` degrees

```text
P6/(32*h^19*q^7):    degree 2,
P7/(64*h^23*q^9):    degree 2,
P8/(256*h^27*q^11):  degree 3,
P9/(2048*h^31*q^13): degree 3,
P10/(2048*h^35*q^15): degree 4.
```

Their checked leading coefficients are
`-16*h^10*m^2*q^4`,
`-24*h^10*m^2*q^4*(2*b*h*q+3*h*m-9*m*q)`,
`-256*h^15*m^2*q^7`,
`-1280*h^15*m^2*q^7*(4*b*h*q+7*h*m-21*m*q)`, and
`-3072*h^20*m^2*q^10`. The first and last are nonzero on the legal
`h*q*m` locus; the intermediate pivot factors are retained and never divided
out. The checker’s remaining `.degree()` calls have `C2` as their explicit
polynomial generator, so they are not the multivariate-gcd weakness repaired
in the preceding candidate.

The allocation identity `B(a)=h*(b*h-m)` is checked while retaining the
complementary chart condition `m!=b*h`; the shared specialization is not
silently folded into this note. The position conditions
`h*q*(h+q)*m*lambda != 0` remain chart assumptions. No division by `h+q` or
`lambda` occurs; only `h,q,m` and the explicit `H5` pivot are used.

## First remaining obstruction

The exact `P6=P7=P8=P9=P10=0`, `J5=0` system on `H5=0` is retained, and no
resultant or saturation is asserted. The generic `Q10` fingerprint likewise
does not establish a zero-set exclusion. Thus the first unsupported bridge is
from this finite `g10` checkpoint to a local contact cap: `g11+` contacts and
the remaining exceptional ideal are open. The remaining simple root still
has `I_d=0`, while the reviewed triple-root contribution is `I_a=2` on
`m!=b*h`.

## Verdict

**PASS, exact finite scope only:** note 31 correctly records the literal
`g10` generic checkpoint and H5=0 coefficient staircase in the fixed
packet-13 `q=3, ell=0, r=2`, complementary `m!=b*h` chart. It proves no local
bound, no `[3,2,1]` closure, and no unrestricted JC2 conclusion.
