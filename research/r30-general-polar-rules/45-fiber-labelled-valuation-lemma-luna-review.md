# R30 note 44 — Luna review of the fiber-labelled valuation lemma

19 September 2026. `INDEPENDENT-PASS` for the stated local and q=3
checkpoint scope. No repair was needed. The review does not promote the
uniform fiber/delta programme or unrestricted JC2.

## Frozen review inputs

The review base is the committed tree

```text
8b4e8fc91a1dbe536a4f1145dac7b8c1b765b94c
```

The reviewed candidate and its frozen digest are

```text
research/r30-general-polar-rules/44-fiber-labelled-valuation-lemma.md
28706c38f83038a17eecf545ad8aaa1fb5f2f330855d83db08d80726e03cfd2c
```

The candidate is tracked at the base; the exact command
`git diff 8b4e8fc91a1dbe536a4f1145dac7b8c1b765b94c -- research/r30-general-polar-rules/44-fiber-labelled-valuation-lemma.md | sha256sum`
has digest

```text
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

The directly replayed interpolation inputs were frozen as follows:

```text
24-q3-two-two-one-one-g5-interpolation.md  d83473e674e5aa4919a9a52a3025e87160dfc5d056cd5e1a7640e0f87694f491
check_q3_two-two-one-one_g5_interpolation.py  916dd2e203517365a7ff9c35cfa1dbcbf4bf4ab834a38c47fa80c3ac56464c56
check_contact_staircase_hermite.py  8689bc70cdbb42a52e2c03eedad48b0ef2bc7d45cde77659967f499df7516f0b
```

## Verdict

```text
VERDICT: PASS
REVIEWED SCOPE: note 44's branchwise local valuation identity, its explicit
ramified example, the marked q=3 smooth double-root replay, and the native
first-band Hermite object on the generic S != 1 chart.
FIRST BAD BRIDGE: none
REPLACEMENT ARGUMENT: none
```

The review was independent of the candidate derivation. The two exact
replays were run with

```text
python3 research/r30-general-polar-rules/check_q3_two-two-one-one_g5_interpolation.py
python3 research/r30-general-polar-rules/check_contact_staircase_hermite.py
```

The first reports the determinant
`b*(1-S)/(2*P*(1-S+P))`, the two g5 fingerprints
`(15,193,(4,9,10,2))` and `(15,235,(4,9,10,2))`, and the leakage fingerprint
`(6,17,(2,3,4,1))`. The second independently reports the exact smooth
Euler pivots and the quadratic Hermite relation. Both terminate with `PASS`.

## Algebra audit

For a nonvertical normalized branch, a unit can be absorbed into the
parameter, so `s=tau^n`. Along `F=Psi_v=0`,

```text
phi' = n*tau^(n-1)*Psi_s,
G = M*phi - (tau/n)*phi'
  = (1/n)*sum_j (M*n-j)*a_j*tau^j.
```

The coefficient at `j=M*n` is zero. Thus finite `N=ord_tau(G)` cannot equal
`M*n`; the three order alternatives for `f_c` in note 44 follow directly,
including the resonant value `K_gamma=a_(M*n)`. If a branch occurs with polar
multiplicity `e`, the local intersection contributions are `e*N` and
`e*ord_tau(f_c)`, respectively. This is the standard normalization formula
for a component of multiplicity `e`; it does not identify `e` with the
ramification index `n`.

If `N` is infinite, all nonresonant coefficients of `phi` vanish, so
`phi=K_gamma*tau^(M*n)` and both `F` and `G` contain that normalized branch.
This is exactly the local common-component obstruction to a finite polar
intersection, not an extra finite capacity contribution. The excluded
vertical branch `s=0` is explicitly outside the lemma. In the compactified
interpretation `Psi=s^M P(1/s,v)`, one has
`F=s^M P_v` and `G=s^(M-1)P_x`; on the punctured nonvertical branch a common
`F,G` component therefore gives affine critical points of `P`. Note 44
properly stops at this local implication and claims no global
compactification or source-to-normal-form theorem.

The Morse-to-delta specialization is also correctly limited. If
`Psi_vv(0,v_0) != 0`, the critical graph is smooth and simple, so `n=e=1`.
After transverse Morse preparation, a finite restriction order `r` gives
`y^2+s^r*unit`, whose delta is `floor(r/2)`. No such conversion is made for
the ramified example.

For that example,

```text
Psi=v^4/4-s^2*v,  F=v^3-s^2,
(s,v)=(tau^3,tau^2),  phi=-3*tau^8/4,  G=-tau^8.
```

Hence `n=3`, `e=1`, `N=8<12`, and `K=0`. Moreover
`f_0=-v*(4*s^2-v^3)/4`: the cusp factor has delta `1`, its intersection
with `v=0` is `2`, and the reduced union has delta `1+2=3`, not
`floor(8/2)=4`. This confirms the stated ramified warning.

## q=3 and native Hermite audit

At a q=3 double root `rho`, `A0(rho)=A0'(rho)=0` and
`A0''(rho) != 0`. Therefore the branch of `Psi_u=0` is smooth and simple,
with `n=e=1`; its valuation `N` is the marked contact `I_rho`. For `I_rho>4`
and `M=4`, the resonant fiber has order `I_rho`, while every other fiber has
order `4`, exactly as the coefficient identity predicts. The replay is only
for the marked double-root branches; it does not silently assert a statement
for other critical points or other passports.

For the normalized two-double-root chart set `R=1-S+Pi`. The local data are
`W_a=Pi`, `W_(a+1)=R`, `q_a=-b`, and `q_(a+1)=b`. Substitution into the exact
`J2/J3` equations gives the displayed native matrix

```text
[[1, a,   a^2,       0],
 [0, b/(2*Pi), a*b/Pi, 1],
 [1, a+1, (a+1)^2,    0],
 [0,-b/(2*R),-b*(a+1)/R,1]].
```

Direct determinant expansion gives
`b*(1-S)/(2*Pi*R)`, so the generic solve divides only by the legal pivot
factors `b`, `Pi`, `R`, and `S-1`. It does not divide by `a`, `a+1`, the
simple-root discriminant, or the leakage scalar. The replay reconstructs the
literal linked `C,D,E` bands and their `(x,y)` bidegree before computing g5;
this is a native coefficient image, not an independent toy-jet solve.

The complete open-chart divisor is correctly retained as

```text
b*Pi*(1-S+Pi)*(S^2-4*Pi)*(S-1)*lambda != 0.
```

For the polynomial `T=b^2` presentation, `b` is equivalently represented by
the factor `T`; the checker retains the primitive leakage numerator `b*L`
and imposes `L != 0` without inverting `L`. The factors `Pi`, `R`, and
`S^2-4*Pi` preserve root separation; `S-1` is the interpolation pivot; and
`lambda` is the packet/submersion leakage condition. The `S=1` augmented-minor
slice is explicitly separate. Thus the generic chart has no omitted rank or
degree stratum hidden in a division; `b=0`, `Pi=0`, `R=0`, discriminant zero,
`lambda=0`, and `S=1` are boundary/other-chart cases rather than silently
included survivors.

## Conditional suffix and nonclaims

```text
CONDITIONAL SUFFIX THAT SURVIVES: the branchwise valuation identity and its
Morse specialization may be reused on any explicitly nonvertical finite-
intersection branch; the q=3 native matrix is valid only on the stated
generic two-double-root chart and its legal divisor.
UNNECESSARY DEPENDENCIES: none for the audited claims.
NON-CLAIMS: no uniform ramified delta conversion, no global compactification
theorem, no closure of the simultaneous g5/g6/g7 system, no other q=3
multiplicity or rank strata, no unrestricted JC2 implication, and no
K0=K1 or unrestricted fixed-packet conclusion.
REOPENING CONDITION: reopen if a vertical branch is used, a common local
polar component is treated as finite contact, a legal divisor factor is
removed, or a native survivor is asserted outside the displayed chart.
```
