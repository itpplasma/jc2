# R29 — Luna review of note 31 H5=0 `g10` remainder filter

19 September 2026. Independent literal-source review of candidate commit
`9039ac70902ab98461e5fb15fe2f98196e2bed2d`; its parent/base is
`c198a660e8d7d07bec419e9a7738f1e23fa51ba4`.

## Frozen inputs

| input | SHA-256 |
|---|---|
| `31-triple-two-one-simple-zero-h5-g10-filter.md` | `cd80d7e8857acb11567137612073039a7ea59379f14e94993c172653ab34d402` |
| `check_triple_root_3_2_1_simple_zero_h5_g10_filter.py` | `bec190f0be9773288c3f88bda4942c2468db568ca6b28deb8eeb60b6d083b673` |
| imported position-honest checker | `87a6b4cd22bb95e354df289a914ba527fb47fce5b79e17f2138e7a7600808f73` |

## Replay and audit

The checker exits with:

```text
PASS R29 [3,2,1] simple-zero H5=0 g10 remainder filter
P5/P6/P9/P10 C2 degrees 0 2 3 4
S610 factor exponents (0, 0, 10, 6, 4) degree/terms 127 3903
shared S610 factor exponents (0, 0, 26, 0) degree/terms 101 978
gcd(S610,J5)=gcd(shared S610,shared J5)=1
scope: fixed packet-13 q=3, ell=0, r=2 [3,2,1], H5=0, contacts through g10
```

I independently rebuilt the H5=0 smooth branch through `g10` from the
literal note-19 source. The cleared `P5,P6,P9,P10` denominators and `C2`
degrees match the note. The leading coefficients are respectively
`-16*h^10*m^2*q^4`,
`-1280*h^15*m^2*q^7*(4*b*h*q+7*h*m-21*m*q)`, and
`-3072*h^20*m^2*q^10`; no displayed pivot factor is divided out.

Dividing the quartic `P10` by the quadratic `P6` over
`Q(b,c,h,q,m)` gives a linear remainder. Since the `P6` leading coefficient
is nonzero on the legal `h*q*m` chart, the quadratic norm
`a6*r0^2-b6*r0*r1+c6*r1^2` is a necessary condition for a common `C2` root.
Independent exact arithmetic gives norm denominator `m^8`, primitive content
`144`, minimum legal exponents `(h^10,q^6,m^4)`, and residual `S610` degree
`127`, `3903` terms, variable degrees `(8,15,92,36,26)`, content one, with
total-degree gcd one against `J5`.

On the shared specialization `m=b*h`, the independent residual has factor
`h^26`; dividing this legal factor gives degree `101`, `978` terms, degrees
`(26,15,66,36)`, content one, and total-degree gcd one against
`J5/(b*h^5)`. Here `b*h^5` is legal because `m=b*h` and the simple-zero
conditions give `b,h != 0`.

The source keeps `h*q*(h+q)*m != 0`; `C1` is solved using only `4*h^4*q^2`,
and the norm clearing uses only the legal `m^8` factor. Neither `h+q` nor
the leakage scalar `lambda` is divided out. The complementary `m!=b*h`
chart, shared specialization, and H5=0 retention are kept distinct.

## First remaining obstruction

The norm is only a necessary finite filter for simultaneous `P6=P10=0`.
Its coprimality with `J5` removes no full zero set, and the remaining
contact equations and H5!=0 branch are open. No local contact cap,
`[3,2,1]` closure, or unrestricted JC2 conclusion follows.

## Verdict

**PASS, exact finite scope only:** the H5=0 `g10` remainder filter and its
shared `m=b*h` specialization are position-honest and algebraically
supported for the fixed packet-13 `q=3, ell=0, r=2` chart. No closure is
claimed.
