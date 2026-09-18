# R29 note 17 — Luna Max independent review of the triple-root chain

19 September 2026. **INDEPENDENT-PASS for the repaired local bundle, with two
historical repairs recorded below.** JC2 remains **OPEN**. No dashboard state is
changed by this review.

## Frozen review packet

The frozen base is `b410db02fc66635b2c513a5889793cef0fc52b7b`. The reviewed
working-tree inputs were the following SHA-256 files:

```text
05-triple-root-newton-reduction.md       3ca0bed924fec7e51dc4b275162a7ce9966084a698149454cb77689b2605c6c6
06-triple-root-perfect-cube-bound.md     cb3fe1215c24fa07a5a38cb9042d6e44b0577e269f9a9e8f3ac045afe89fd9b0
07-triple-root-simple-tangent-special-strata.md
                                         cc96838a985ed09b943f37ce162dea4221e7e5f7c91a317bd21a89103d30e069
08-triple-root-generic-contact-compression.md
                                         b5da74c9b5a579cc36cbe7517f091152a7162f54527a565ef1d06d556b32d000
09-triple-root-A2-curve-exclusion.md     f8c18ec3baf30459b030ba2562dbb207899e9ef23b1a8442e69a2a537d680f81
14-triple-root-A2-y2plus1-audit.md       fbdbc9e49895c83730a4d634d28d09e2f0157c490ed5c4f614007164a11d9bc5
15-triple-root-z-infinity-chart.md       b026fce9adb5056874a0c78687cab8f9a7822ddca2104755b7aed74d28394e54
16-triple-root-generic-k7-exclusion.md   54f5be216b6fde9a45060afd5c7b8cdc1c982a984eb49dbabf0047ab03935157
check_triple_root_generic_contact_compression.py
                                         37b182a0dff23ece1438b5a0e76ee4188dde6bef607a3e611d163a5f4f50cab0
check_triple_root_A2_curve_exclusion.py  7d84979a5e187f504a3192ccd9dbf4d8d6c4260a360cdfe554b9d46e10f2675e
check_triple_root_A2_y2plus1.py          f014a4eaf3efc22c5b043dc454304989f6f6fde7b2de728b1d6a015ad987e362
check_triple_root_z_infinity_chart.py    a6525508531592ba27b0202997c9dbc7ea7626bbc23a4815f33bdba080ad17cf
check_triple_root_generic_k7.py          2c25a97d706adf79b914c04afbb441c8043d8f4f01be7d98b4e599c8d163833d
```

## Historical first gap and repair

The first unsupported bridge in the unamended chain was note 05's implication
that no common **finite** root of `K0,H0` gives `I(F,G)=6`. The `s=vz` chart
does not contain `z=infinity`. On the legal stratum `C1=D0=0`, the finite
branch contributes `3`, while the companion chart `v=s^2*t` has

```text
s^-3 F = b(2t-1) + O(s),
s^-5 G = b*t*(3t-1) + O(s),
```

so its branch `t=1/2` contributes `5`. The exact local value is therefore
`I(F,G)=8`, not `6`. The repaired note 05 now states the chart split, and
note 15's literal checker verifies these leading forms and the legal witness
`(a,d,e,f,b,C2)=(1,0,0,1,1,0)` with leakage `lambda=-1` and resultant order
`8`. This is a complete local repair; `8<24`, so it does not re-open the
finite-tangent Hensel chain.

The original note 09 also had a separate unsupported factor claim. Its exact
curve gcd is

```text
Y^34*(Y-1)^56*(Y^2+1)*Q4^20*P16^2,
```

not the former `Y^34*(Y-1)^104*Q4^38*P16^2`. The corrected checker computes
the former expression. The omitted `Y^2+1` stratum is independently legal-
saturated in note 14: `A2 = 12*r^2 mod (Y^2+1)`, so `A2=0` forces the illegal
`r=0`; its exact Groebner ideal after `q*r-1` is `[1]`. The corrected note 09
also handles `Y=1`, `Q4`, and the `P16` component directly from the original
Hensel numerators. Thus the current note-09/note-14 pair is **PASS after
repair**, while the former note 09 was not approvable as written.

## Independent checker evidence

The reviewed checkers were run from the frozen worktree:

```text
check_triple_root_newton_reduction.py          PASS
check_triple_root_perfect_cube_bound.py        PASS
check_triple_root_simple_tangent_special.py    PASS
check_triple_root_generic_contact_compression.py PASS
check_triple_root_A2_curve_exclusion.py        PASS
check_triple_root_A2_y2plus1.py                 PASS
check_triple_root_z_infinity_chart.py           PASS
check_triple_root_generic_k7.py                 PASS
```

The k7 checker literally extends the note-08 Hensel recursion and retains the
original primitive numerators `N4,N5,N6`; it constructs `N7` with fingerprint
`(total degree, terms, degrees(c,r,Y))=(25,706,(5,15,15))`. Its exact
denominators are respectively

```text
64*Y^2*c*r^2,
32*Y^4*c^2*r^3,
512*Y^6*c^3*r^4,
512*Y^8*c^4*r^5,
```

so every cleared factor is nonzero on the stated finite chart. The msolve
system is the original `N4=N5=N6=N7=0` system plus the expanded legal inverse

```text
q*r*c*Y*lambda*A2 - 1 = 0.
```

`msolve` over characteristic zero returns exactly `[-1]`, i.e. no solution in
the algebraic closure. Hence the current generic `A2!=0` finite chart has
`ord_v K<=7` and `I(F,G)<=13`, within the stated local scope. No finite-
quotient or pseudo-remainder is substituted for the original equations.

## Verdict and boundary

**VERDICT: PASS for the repaired local triple-root bundle; REPAIR was required
for the historical note-05 infinity chart and note-09 projection factor.**

The current notes 05--09 plus 14--16 cover the local position strata used here:
low-contact strata, finite simple/repeated shared tangent, `a=-1`, `X=0`,
generic `A2!=0`, the directly audited `A2=0` curve, and `z=infinity`.
The exact consequence is a local triple-root bound (the worst reviewed branch
is `I<=14` from the perfect-cube chain), not a global partition exclusion.
Simple-root/cofactor contributions for `[3,3]`, `[3,2,1]`, and `[3,1,1,1]`,
other multiplicity partitions, and all full-scope JC2 claims remain outside
this review. They must not be promoted from this local certificate alone.
