# R29 — Luna review of note 23 `[3,2,1]` simple-zero first contact

19 September 2026. Independent bounded review at frozen base
`b53e7967346e7938f1ec453c9d056c93ba96bd11`.

## Frozen inputs

| input | SHA-256 |
|---|---|
| `23-triple-two-one-simple-zero-first-contact.md` | `f4606bdf05135599fe8c26912b78b7cfc78b6d60176f3098b052aedc6b26ad70` |
| `check_triple_root_3_2_1_simple_zero_first_contact.py` | `e4e2f169bc2847ffcd012a9703c0bd2e5e5e19ec18262618f5750eef21352b46` |
| imported note-19 checker | `87a6b4cd22bb95e354df289a914ba527fb47fce5b79e17f2138e7a7600808f73` |

## Replay and audit

The fresh checker exits successfully with the following exact summary:

```text
PASS R29 [3,2,1] simple-zero first-contact reduction
g2=(4*C0*h^3*q+m^2)/(2*h^3*q); g3=-N3/(8*h^7*q^3); g4=0
g2=g3=0 forces C0 and d0 over the legal h*q localization
g5 numerator is K5*C2+R5_0, K5=16*h^5*m*q^3*H5
H5!=0: C2 is uniquely fixed; H5=0: retain R5_0=0 as an exceptional branch
shared allocation m=b*h: H5=-4*C1*h^2*q^2-3*b^2*h+5*b^2*q+4*h^5*q^3
scope: fixed packet-13 q=3, ell=0, r=2 [3,2,1] chart through g5 only
```

The position-honest reconstruction retains the absolute root position `c` and
uses `h=c-a`, `q=d-c`, `t=u-c`, with the partition conditions
`h*q*(h+q) != 0`. The latter includes the genuine `[3,2,1]` separation from
the simple root; it is not used as a Hensel denominator. The quadratic band is
`B=m*t+b*t^2`, with `m != 0`, and the leakage condition
`lambda=m+d0-2*b*c != 0` is retained. The only first-contact Hensel divisions
are by powers of `h*q`; no division by `h+q` or `lambda` is hidden.

The literal packet-13 family gives `F_t(0,0)=-2*h^3*q`, exact `g2`, `g3`, and
`g4=0`. On `g2=g3=0`, the displayed `C0,d0` substitutions are legal and the
next numerator is exactly affine in `C2`. Its coefficient is
`16*h^5*m*q^3*H5`: the `H5 != 0` chart solves for `C2`, while the `H5=0`
chart makes no such division and retains the separate equation `R5_0=0`.
The shared-band allocation is checked by `B(a)=0` iff `m=b*h`, with the
correct simple-zero derivative `B'(a)=-b*h`; the complementary allocation is
`m != b*h`.

At the remaining simple root the checker verifies
`F(0,d)=A0'(d)=(h+q)^3*q^2`, hence `I_d=0`. Combining this with the reviewed
triple-root rule gives first-contact totals at most `5`, `6`, and `7/8` in
the successive cases (`g2 != 0`, `g2=0,g3 != 0`, and `g2=g3=0,g5 != 0`),
all below the imported budget `24`. The `g5=0` locus, later `H5 != 0`
contacts, and the `H5=0` exceptional branch remain open.

## Verdict

**PASS, with exact scope:** note 23 is supported through the `g5` first-contact
reduction in the fixed packet-13 `q=3, ell=0, r=2` `[3,2,1]` simple-zero
chart. No flaw was found in the stated legal divisions, position conditions,
H5 split, or low-contact accounting. This is not a closure of the simple-zero
chart and does not claim full `[3,2,1]` closure.
