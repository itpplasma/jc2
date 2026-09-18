# R29 — Luna review of the `[3,1,1,1]` accounting bridge

19 September 2026. **PASS at the stated fixed scope.** JC2 remains **OPEN**;
no dashboard files were edited.

## Frozen inputs

Current base: `42771ab6a9c833f46d58a87f875d723bd49e515d`.

```text
16-triple-root-3-1-1-1-accounting.md       58acd29fd942326e3a5926d06221d5003ba2645ba8f0893c33b8b949120852b5
check_triple_root_3_1_1_1_accounting.py    2e3daebd2d638de08b8b9c29bf1f3dde743c8424ffddfe716aaca2c00271051e
R27 budget note                              3c9aa4d097721d2267951c71c039f89d7a53c80a0ec92e55c13da8c685f7d182
R27 budget checker                           a0e42faf470b2be9e22cf012527bc5b6d86193f9139b6a69f5d0ecf90cdb36d0
```

## Audit

Both checkers pass:

```text
PASS R29 [3,1,1,1] position-honest simple-root accounting
F(0,alpha)=A0'(alpha) is a unit at p,q,r; contributions = (0,0,0)
imported triple-root bound: I_a <= 14
opposite budget: 24; maximum partition contribution: 14
scope: fixed packet-13 q=3, ell=0, r=2 [3,1,1,1] only

PASS R27 smallest-q3 polar budget
```

For `A0=(u-a)^3(u-p)(u-q)(u-r)` with pairwise distinct positions, the
position-honest local calculation is exact:

```text
F(0,p)=A0'(p)=(p-a)^3(p-q)(p-r) != 0,
```

and the analogous expressions at `q,r` are nonzero. Thus `F` is a unit in
each simple-root local ring, so `(F,G)` is the unit ideal and
`I_p=I_q=I_r=0`; no source translation or genericity assumption is used.

The cited R27 packet supplies the fixed normalized-cell requirement of 24
additional opposite-infinity units: the q=3 point contributes 27, the first
opposite blowup contributes 30, and Bezout gives `81-27-30=24` whenever the
gradient polars have no common component. A common component already violates
the submersion target. Therefore, conditional on the already-reviewed local
triple-root bound `I_a<=14`,

```text
I_a+I_p+I_q+I_r <= 14 < 24,
```

so the `[3,1,1,1]` cell cannot absorb the required budget.

## Verdict and scope

**VERDICT: PASS. FIRST BAD BRIDGE: none within this partition bridge.** The
closure is conditional only on the imported R29 local bound and the fixed R27
budget theorem/checker. It covers exactly `q=3, ell=0, r=2`, packet-13,
opposite-face `[3,1,1,1]`. It does not cover `[3,3]`, `[3,2,1]`, other
multiplicity partitions or source cells, `r>2`, `ell=1`, the immersed endpoint,
or unrestricted JC2.
