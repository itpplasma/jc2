# Independent Luna Max review — R30 note 05

18 September 2026. **INDEPENDENT-PASS WITH EXPLICIT SCOPE.** Frozen base
`f61f71814fca7105d550ef6793ce1c138dd7854d`; candidate digest
`4dc852e407690a92beb513336afe74f83a722f5322919c7c989a18bcc8e53553` (the
note and checker hashes were frozen before this review file was updated).

The reviewer reran `check_four_two_simple_at_double_r10.py` in 48.3 seconds and
found no invalid bridge in the fixed-system claim:

```text
PASS R30 [4,2] (0,1) next Hensel coefficient
R10 fingerprint: total degree 21, 1366 terms, degrees (12,9,12,9)
F_32003 saturation: reduce(1,S[1])=0, exponent 3
Q characteristic-zero legal system: [-1]:
```

The reviewer independently confirmed from `msolve --help` and two control
systems that `[-1]` means no solution in the algebraic closure. The expanded
auxiliary equation `z*h-1` is essential: the factored input returns a
different positive-dimensional result and is not used by the checker.

The packet-13 local `A,C,E` family and the root-separation normalization were
reconstructed independently. The branch audit found no omitted legal case:
`H=0` is excluded by the predecessor `q^15` certificate; `q=0` is outside
this allocation; `u=0` is outside the affine `u=1/j` chart; `u+1=0` is the
split-simple allocation; and `L=0` is the forbidden zero-leakage locus. No
division by `L` is made; all legal factors remain in
`h=q*u*(u+1)*H*L`.

The result is **EXACT-COMPUTATION-SCOPED** and independently reviewed only
for the fixed normalized (q=3,\ell=0,r=2) packet-13 system
`R6=...=R10=0` on its legal generic locus. It does not close all `[4,2]`,
`[4,1,1]`, other passports, or JC2. The first invalid bridge would be
promoting the finite-field unit ideal or this fixed necessary-system replay to
a global theorem.
