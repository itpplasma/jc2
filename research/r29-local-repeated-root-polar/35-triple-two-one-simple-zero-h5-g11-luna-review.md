# R29 — Luna review of note 34 H5=0 `g11` filter

19 September 2026. Independent literal-source review of candidate commit
`3c620c798ff48ac4b70d2dff01e4d3830d65cf54`; candidate parent/base is
`08c4dd2519e7d921aec7f6b2ed5a12ad08abb148`.

## Frozen inputs

| input | SHA-256 |
|---|---|
| `34-triple-two-one-simple-zero-h5-g11-filter.md` | `0c5c358b460a7358d6539e3763a1ea9c58aef67199fbb1a824555b04f04b943a` |
| `check_triple_root_3_2_1_simple_zero_h5_g11_filter.py` | `725e116057a14e42aa226b94433fed96fc55e80286784bff392127e6244ebe81` |
| imported position-honest checker | `87a6b4cd22bb95e354df289a914ba527fb47fce5b79e17f2138e7a7600808f73` |

## Replay and audit

The checker exits with:

```text
PASS R29 [3,2,1] simple-zero H5=0 g11 filter
P6/P10/P11 C2 degrees 2 4 4
S611 factor exponents (0, 0, 10, 6, 4) degree/terms 133 6424
shared S611 factor exponents (2, 0, 28, 0) degree/terms 103 1339
gcd(S611,J5)=gcd(shared S611,shared J5)=1
scope: fixed packet-13 q=3, ell=0, r=2 [3,2,1], H5=0, contacts through g11
```

I independently rebuilt the H5=0 branch through `g11` from the literal
note-19 recurrence. The cleared `P6`, `P10`, and `P11` denominators and
degrees match the candidate. Their leading coefficients include
`-16*h^10*m^2*q^4`, `-3072*h^20*m^2*q^10`, and
`-43008*h^20*m^2*q^10*(b*h*q+2*h*m-6*m*q)`; the displayed P11 factor is
retained and never divided out.

Dividing `P11` by the legal quadratic `P6` over `Q(b,c,h,q,m)` gives a
linear remainder. The exact quadratic norm has denominator `m^8`; its
primitive content is `784`, and removing only the legal factor
`h^10*q^6*m^4` gives `S611` with degree `133`, `6424` terms, variable
degrees `(10,16,94,38,28)`, and content one. Its total-degree gcd with
`J5` is a unit.

On the legal shared specialization `m=b*h`, the independently computed
norm has factor `b^2*h^28`; division by this factor gives degree `103`,
`1339` terms, variable degrees `(26,16,68,38)`, content one, and total-degree
gcd one against `J5/(b*h^5)`. The factor is legal because the shared
simple-zero chart has `b,h != 0`.

The source retains `h*q*(h+q)*m != 0`; solving H5=0 uses only
`4*h^4*q^2`, and the norm clearing uses only `m^8` followed by legal
`h,q,m` factors. Neither `h+q` nor `lambda` is divided out, and the shared
and complementary allocation charts remain distinct.

## First remaining obstruction

The norm is a necessary filter for common `P6,P11` roots only. Its
coprimality with `J5` does not make the contact ideal unit. The retained
system and contacts from `g12` onward remain open, as do the other H5 and
allocation branches. No local cap, `[3,2,1]` closure, or unrestricted JC2
conclusion follows.

## Verdict

**PASS, exact finite scope only:** note 34 correctly establishes the
position-honest H5=0 `g11` quadratic-remainder filter and its legal shared
specialization for the fixed packet-13 `q=3, ell=0, r=2` chart. No closure is
claimed.
