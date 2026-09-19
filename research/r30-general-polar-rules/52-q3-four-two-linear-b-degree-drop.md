# R30 note 52 — q=3 `[4,2]` `(0,1)` linear-`B` degree-drop chart

19 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED.** JC2 remains
**OPEN**. This note treats only the fixed normalized packet-13 chart

```text
q=3, ell=0, r=2,     A0=(u-a)^4 (u-a-1)^2,
B0 has a simple zero at u=a+1 and degree drop b2=0.
```

The second projective zero of `B0` is at infinity. The calculation keeps the
absolute fourfold-root position `a`, uses the literal global packet relations,
and never introduces the finite-chart variable `u=1/j` or divides by it.
The companion checker is
`check_four_two_linear_b_degree_drop.py`.

## Scope, inputs and first open implication

**CLAIM.** In the literal normalized packet-13 `q=3, ell=0, r=2` cell, on the
`[4,2]` allocation `(0,1)` where the quadratic coefficient of `B0` vanishes,
the smooth branch at the double root has local polar contribution at most
`9`. Since the fourfold root contributes `3`, this chart contributes at most
`12`, below the required opposite-infinity strict-transform budget `24`.

**SOURCE.** The global packet-13 family with
`A0=(u-a)^4(u-a-1)^2`, the literal `C0,D0,E0` coefficient relations, and the
fixed q=3 polar identity `G=4 Psi-s Psi_s`.

**INPUTS.** The fixed-cell 24-unit budget and the reviewed first-band rule
(`B0` nonzero at a multiplicity-four root gives contribution `3`) are used
conditionally. The source-to-chart/passport bridge, arbitrary `r` or `ell`,
and all other opposite-face partitions remain open.

**FIRST OPEN IMPLICATION.** Transporting this normalized, fixed-support chart
to arbitrary claimed q=3 passport data. No such transport is asserted here.

## Freeze and replay identity

The frozen base is

```text
79b835006a41c0613f0ae6d34963074d51b62ae2
```

The tracked source inputs were unchanged from this base; the binary patch
digest over the named predecessor note/checker paths is the empty-patch hash

```text
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

After this note and checker were written, the checker digest was recorded as

```text
CHECKER_SHA256: b5c45c42330aabdd090dc1eaca0330bb366ff2fbc1b2d88abb380bf26b675d15
```

The exact replay command is:

```text
python3 research/r30-general-polar-rules/check_four_two_linear_b_degree_drop.py
```

Replay environment: Python 3.14.6, SymPy 1.14.0, msolve 0.10.1. The
checker uses no Singular call.

The output on the frozen base is:

```text
PASS R30 [4,2] (0,1) linear-B degree-drop chart
literal chart: B=p*t, p!=0; projective second zero is infinity
contact pivot: H=C1+3*p^2+1; leakage factor: L=C1+p^2+2
direct fingerprints P5..P9: {5: (5, 13), 6: (6, 24), 7: (7, 35), 8: (8, 71), 9: (9, 88)}
H=0 fingerprints: {5: (5, 8), 6: (6, 13), 7: (7, 21), 8: (8, 33)}
H!=0 fingerprints R6..R9: {6: (10, 56), 7: (11, 61), 8: (14, 136), 9: (15, 157)}
H=0 rank-drop system g5..g8: [-1]:
H!=0 pivot system R6..R9: [-1]:
direct branch-complete system g5..g9: [-1]:
scope: fixed packet-13 q=3, ell=0, r=2 [4,2] (0,1), b2=0 only
```

Here `[-1]` is msolve's exact no-solution marker for the algebraic closure of
the characteristic-zero coefficient field. The checker expands every
auxiliary equation `z*h-1` before invoking msolve. No finite-field unit ideal,
timeout, or real-root test is used as a characteristic-zero conclusion.

## Literal position-honest degree-drop source

Let `c=a+1` and retain `a` as the absolute fourfold-root position. In global
coordinates the packet source is

```text
A0=(u-a)^4(u-c)^2,
B0=p(u-c),                         p != 0,
C0=c0+c1*u+c2*u^2-2*a4*u^3-2*a5*u^4-2*u^5,
D0=d0,                              (b2=0),
E0=u^4+a5*u^3+a4*u^2-(c2+a3)*u-(c1+a2),
```

where `a_i` are the coefficients of `A0`. The local coordinate at the actual
double root is `t=u-c`. Solving the three triangular equations

```text
C0(c)=C0,   C0'(c)=C1,   C0''(c)/2=C2
```

for the global `c0,c1,c2` gives the local literal family

```text
A=t^2(t+1)^4,
B=p*t,
C=C0+C1*t+C2*t^2+(-2*a^2+4*a-6)*t^3
  +(2*a-6)*t^4-2*t^5,
D=D0,
E=(-C1+C2*a+C2+a^4+4*a^3+2)
  +(-C2-2*a^3-2*a^2+2*a-2)*t
  +(3*a^2-2*a+1)*t^2+(-2*a+2)*t^3+t^4.
```

This is a re-expression of the global coefficient image, not a source
translation followed by reuse of translated packet relations. The checker
reconstructs the global family and asserts these identities exactly.

For projective bookkeeping, write a general band vanishing at the double root
as

```text
B0=beta*t+gamma*t^2.
```

When `gamma!=0`, its second zero is the finite point `-beta/gamma`; the
finite note-04 chart writes this as `b*t*(t-j)`. The present chart is the
separate specialization `gamma=b2=0`, `beta=p`, so the second zero is the
point at infinity. No limit with a fixed finite `j`, and no division by the
finite-chart `u=1/j`, is used.

The literal leakage is `lambda=b1+d0=p+D0`. The fourfold root is `t=-1`, and
`B(-1)=-p!=0`, so the imported first-band rule gives

```text
I_a=3.
```

## Smooth double-root branch and the 24-unit test

Put

```text
F=partial_t Psi,
G=4*Psi-s*partial_s Psi.
```

Since `F_t(0,0)=2`, there is a unique formal (indeed analytic) critical graph
`t=t(s)`. Write `G(s,t(s))=sum g_n s^n`. Direct exact recursion gives

```text
g1=0,
g2=(4*C0-p^2)/2,
g3=(2*D0-C1*p-p^3)/2,
g4=0.
```

Thus any contact beyond order four forces

```text
C0=p^2/4,
D0=(C1*p+p^3)/2.
```

After these two equations,

```text
lambda=p+D0 = p*(C1+p^2+2)/2.
```

The legal leakage divisor is therefore

```text
p*L != 0,       L=C1+p^2+2.
```

To absorb the 24-unit budget with `I_a=3`, the double root would need
`I_c>=21`; in particular it would need `g5=...=g9=0`. The checker constructs
all five exact coefficients from the literal graph recursion. The first one is

```text
g5=p*N5/8,

N5 = 12*C1^2 - 4*C1*C2 + 60*C1*p^2 - 12*C2*p^2 - 4*C2
     - 8*a^3 - 2*a^2*p^2 - 8*a^2 + 4*a*p^2 + 8*a
     + 73*p^4 - 6*p^2 - 8.
```

The coefficient of `C2` in `N5` is `-4 H`, where

```text
H=C1+3*p^2+1.
```

This is the only pivot split needed for the local recursion; rank drops are
not discarded.

## Exact rank/pivot split

### Rank drop `H=0`

Substitute `C1=-3*p^2-1`. The leakage factor becomes

```text
L=1-2*p^2,
```

and the checker retains the full equations `g5,...,g8` in `(a,p,C2)`, with
the legal inverse equation

```text
z*p*(1-2*p^2)-1=0.
```

The exact characteristic-zero replay returns `[-1]`. Its primitive equation
fingerprints `(total degree, term count)` are

```text
g5: (5, 8),  g6: (6, 13),  g7: (7, 21),  g8: (8, 33).
```

Thus no legal rank-drop point can reach contact nine, much less contact 21.

### Pivot chart `H!=0`

Solving `N5=0` for the unused local coefficient gives

```text
C2 = (12*C1^2 + 60*C1*p^2 - 8*a^3 - 2*a^2*p^2 - 8*a^2
      +4*a*p^2 + 8*a + 73*p^4 - 6*p^2 - 8)
     /(4*H).
```

Substitution into `g6,...,g9` gives primitive equations `R6,...,R9` in
`(a,p,C1)`, with fingerprints

```text
R6: (10, 56),  R7: (11, 61),
R8: (14, 136), R9: (15, 157).
```

The legal factors are retained through the expanded inverse equation

```text
z*p*H*L-1=0.
```

The exact characteristic-zero replay again returns `[-1]`. No division by
`L` is made, and `H` is inverted only in this explicitly separated pivot
chart.

### Direct branch-complete replay

Independently, without solving for `C2` and without dividing by `H`, the
checker forms the primitive direct equations `P5,...,P9` in `(a,p,C1,C2)`.
Their fingerprints are

```text
P5: (5, 13), P6: (6, 24), P7: (7, 35),
P8: (8, 71),  P9: (9, 88).
```

The single legal inverse equation is

```text
z*p*L-1=0.
```

The exact replay of `P5=...=P9=0` plus this equation returns `[-1]`. This
direct system contains both `H=0` and `H!=0`, all values of `C2`, and all
other rank strata; it is the branch-complete certificate used for the final
contact bound.

## Consequence and boundary

There is no legal degree-drop point with `g5=...=g9=0`. If either `g2` or
`g3` is nonzero, the smooth branch stops earlier. Otherwise `g4=0`, and the
direct certificate forces the first nonzero coefficient to occur by `g9`.
Hence

```text
I_c <= 9,
I_a+I_c <= 3+9 = 12 < 24.
```

Therefore the fixed normalized packet-13 `(0,1)` degree-drop chart cannot
absorb the required opposite-infinity polar budget, conditionally on the
inherited first-band contribution and 24-unit budget.

This does **not** close the finite `(0,2)` allocation with a double `B0` zero
at the separate double root, does not provide a source-to-chart theorem, and
does not address other passports, `r>2`, `ell=1`, the immersed endpoint, or
JC2. No `PLAN.md` or `docs/proof-graph.yaml` entry is changed by this packet.
