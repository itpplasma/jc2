# Independent Luna Max review — R30 `(2,0), C0=0` P7 filter

18 September 2026. **INDEPENDENT-PASS WITH EXPLICIT SCOPE.** Frozen base
`2b204b79af77f220add758953c48c111dac1bb9d`; candidate note/checker hashes
`1d520f83746cac5d36bbf92c9580b4afaaed72c5227ff4b5cb4555ddb4083b05` and
`67d002eb8b90caf2b3a8200b518306a01c312d78b0b993fb77169fb133bf7638`.

The reviewer reran `check_four_two_c0_hensel_p7.py` and obtained

```text
PASS R30 [4,2] (2,0), C0=0 next Hensel coefficient
P7 fingerprint: total degree 21, 200 terms, degrees (7,6,7,21)
F27 fingerprint: total degree 40, 793 terms, degrees (21,12,40)
Q characteristic-zero legal system: [-1]:
```

No invalid bridge was found. The checker imports the literal frozen note-03
namespace/source. The Hensel derivative is
`H_w(0,-rho)=-2*b*rho`, so `b*rho!=0` is exactly the simple-branch locus.
Because `k0=k1=0`, `nu>=8` forces `k2,...,k7=0`; after the retained legal
denominators this is precisely `P2=...=P7=0`. The auxiliary equation is
expanded as `z*b*rho*(rho^2-a)-1`, and characteristic-zero `msolve` output
`[-1]` means no solution in the algebraic closure.

The inherited note-03 branch coverage is consistent: for `rho!=0` it includes
the ramified and both linear-chart branches; for `rho=0` it includes the
ramified, exact `v=0`, and `v=s^2 z` branches. The inherited bounds
`I_a=7+nu` and `I_a=9` are used only at that stated scope.

This is **EXACT-COMPUTATION-SCOPED** and independently reviewed only for the
fixed packet-13 `(2,0), C0=0` legal system
`b*rho*(rho^2-a)!=0`. It does not by itself close all `[4,2]`, `[4,1,1]`,
other passports, or JC2.
