# R30 note 28 — q=3 `[2,2,1,1]` rank-drop asymmetric-contact bridge

19 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED; independent
review pending.** The q=3 frontier and unrestricted JC2 remain **OPEN**.
This note uses the independently reviewed budget/capacity bridge of notes
22--23 and the exact rank-drop contact filter of note 27.

## Claim and legal packet

Consider the literal packet-13 two-double-zero stratum

```text
A0=(u-a)^2*(u-a-1)^2*(u-c)*(u-d),
B0=b*(u-a)*(u-a-1),
```

after the legal weighted scaling `h=1`. The absolute position `a` is retained;
no translation is used. Write `c=a+k`, `d=a+l`, so `k+l=1` and `p=k*l`.
The legal root-separation factors in this chart include

```text
b*p*(1-4*p) != 0,
lambda=b1+d0 != 0.                                  (1)
```

The two double-root quadratic coefficients are `A0''(a)/2=p` and
`A0''(a+1)/2=p`, so the local Morse/Hensel units are legal. At the simple
roots,

```text
A0'(c)=(c-a)^2*(c-a-1)^2*(c-d) != 0,
A0'(d)=(d-a)^2*(d-a-1)^2*(d-c) != 0.                (2)
```

Thus `s=0,u=c,d` are smooth points of the fiber and carry no origin-side
critical contact. At the two double roots, the horizontal-component pivots
are `[x^3]P_y=B0'(a)=-b` and
`[x^3]P_y=B0'(a+1)=b`; they are nonzero by (1). These are exactly the
position-honest pivots audited in note 22.

## Contact allocation forced by notes 22 and 27

The reviewed note-22 shared-fiber budget gives

```text
I_a+I_(a+1)=24,       I_a>=6,       I_(a+1)>=6,       (3)
```

so both `g5` coefficients vanish. Note 27's exact characteristic-zero
saturation, separately at the two legal compatibility positions `a=0` and
`a=-1`, returns the unit ideal after imposing both `g6` equations and the
legal divisor `T*p*(1-4*p)*L`. Therefore both `g6` coefficients cannot vanish.
Since `g5=0` at both roots, at least one local contact is exactly `6`; (3)
then forces the unordered contact pair to be

```text
{I_a,I_(a+1)}={6,18}.                                (4)
```

This is the only use of the finite computation in the present bridge. It does
not classify the g5-only locus or assume a generic dimension count.

## Shared-fiber delta contradiction

Let `rho_high` be the root with contact `18`, let `phi_high(s)` be its local
critical value, and set

```text
K_high=[s^4] phi_high(s),
f(s,u)=Psi(s,u)-K_high*s^4.                          (5)
```

The literal packet has bidegree `(4,6)` in the compactification
`P^1_s x P^1_u`, with no boundary line components, hence arithmetic genus
`(4-1)*(6-1)=15`. The `lambda != 0` corner calculation from note 22 gives
corner delta `6` and at most two local branches. The reviewed note-22
normalization argument applies verbatim here: after the horizontal pivots
above, submersion makes the fiber reduced, and its away-from-corner delta
capacity is

```text
sum_(q != infinity) delta_q <= 15+2-1-6 = 10.       (6)
```

No new component-count assertion is made here; (6), including its `R<=2`
normalization input, is the reviewed bridge of notes 22--23.

At the high branch, contact `18` means that all nonresonant critical-value
coefficients below order `18` vanish after choosing `K_high` for the order-4
coefficient. The local Morse splitting therefore has the form

```text
Y^2+s^18*unit=0,
```

and contributes

```text
delta_high=floor(18/2)=9.                           (7)
```

Let `K_low=[s^4]phi_low(s)` at the contact-6 root. If `K_low != K_high`,
then (5) restricts to a unit times `s^4` on the low critical branch, so its
Morse form has delta `floor(4/2)=2`. If `K_low=K_high`, the contact-6
condition (`g5=0`, `g6 != 0`) makes the restriction begin at order `6`, so
the low branch has delta `floor(6/2)=3`. In either case,

```text
delta_high+delta_low >= 9+2 = 11 > 10,              (8)
```

contradicting (6). Thus the S=1 rank-drop chart has no legal asymmetric
contact allocation under the fixed packet-13 submersion and 24-unit budget,
conditional only on the reviewed note-22 fiber bridge and the exact note-27
finite filter.

## Failure criterion, scope, and verification

The bridge would fail only if one of its named inputs fails on this literal
rank-drop packet: a missed root-separation or horizontal-component divisor,
failure of the `lambda != 0` corner/Morse calculation, failure of reducedness
under submersion, failure of the reviewed normalization capacity (6), or a
scope error in note 27's saturated `g5/g6` systems. The two existing checkers
replay the algebraic inputs:

```text
python3 research/r30-general-polar-rules/check_q3_two-two-one-one_budget_filter.py
python3 research/r30-general-polar-rules/check_q3_two-two-one-one_g56_rankdrop.py
```

This note covers only the literal q=3 `[2,2,1,1]` two-double-zero `S=1`
chart, separately at `a=0` and `a=-1`, at the fixed normalized
`q=3, ell=0, r=2` scope. It does not close the generic `S != 1` saturation
probe, other multiplicity partitions, other passports, or unrestricted JC2.
