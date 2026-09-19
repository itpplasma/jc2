# R30 note 18 — Luna review of the q3 two-zero bridge and g6 controls

19 September 2026. **PASS AFTER SCOPED CHECKER/PROSE REPAIR, EXACTLY THE
STATED SLICES.** The candidate is frozen at
`10282b62fbde25376ce8d89fa371ca1290b14bb1`, based on
`02b9a2fa2050b4ebf2efdc0d98c4236ef61cb4a2`.

Original reviewed-file digests:

```text
17-q3-two-two-two-two-zero-genus-g6.md
5ac105a20fa9c1845d5db26c35ed03cbb3c04c625741e88ef317541a27ab990f

check_q3_two-two-two_two_zero_genus_g6.py
60050dcf918b0efacf287c460fca7866fb61215d73a8a281ab0d64e45f534398
```

I made scoped repairs only: the note now states explicitly that the monic
leading coefficients rule out boundary lines and that the checker embeds
rather than prints `Q6`; the checker now declares the root-separation and
`b` units used by its symbolic pivots. Repaired digests are:

```text
note:    68fa7cc4881dc45487b29f1f87bd9baeaac19a3bbe65cb10ee7976e7ffcbe104
checker: 42b092ec4df278b90966820b92cc5b0b2549fb936a577b7b827d3996f5daa40c
```

## Replay

```text
python3 research/r30-general-polar-rules/check_q3_two-two-two_two_zero_genus_g6.py

PASS R30 q3 [2,2,2] two-zero bridge and bounded g6 controls
shared fiber: I_a+I_(a+h)=23 and lower 2/3/5 gives delta 1/1/2
generic control (h,k)=(1,2): legal g5 sextic, but g6 Groebner filter
midpoint (h,k)=(2,1): compatibility a=0 or -2; legal g5, nonzero g6
scope: free-position generic control and midpoint slices only; full two-zero closure open
```

## Audit and verdict

**PASS at the stated scope after the repairs.** In the literal packet,
`B0=b(u-a)(u-a-h)` has nonzero value at `a+k`, so the third branch contributes
exactly one unit and the fixed 24-unit budget gives
`I_a+I_(a+h)=23`. The lower possible contacts at the two zero roots are
`2,3,5` (Euler-resonant `g4=0`), or at least `6` after `g5=0`.

The shared-fiber bridge is valid. For a chosen high-contact root, the same
`K=[s^4]phi` fiber has high local delta `floor(I_high/2)`. If the other contact
is `2,3,5`, its fiber contact has delta at least `1,1,2` respectively, even
when its order-five `s^4` coefficient agrees with `K`. The three possibilities
`(I_low,I_high)=(2,21),(3,20),(5,18)` therefore contribute at least `11`
delta units away from the corner, contradicting the capacity `10`. Hence both
zero roots must have contact at least `6`; this does not close the remaining
allocations.

The packet fiber has exact bidegree `(4,6)` and arithmetic genus `15`. The
monic `s^4` and `u^6` leading coefficients exclude boundary line components.
The checked corner identity gives the Morse forms `Y^2+X^12` or
`Y^2+X^13`, delta `6`, and at most two branches. Simple-zero pivots
`B0'(a)=-b*h` and `B0'(a+h)=b*h` exclude horizontal components on the legal
locus `b*h*k*(h-k)!=0`; the third root is nonhorizontal from its nonzero
`B0` value. Thus every global component meets the unique corner, `R<=2`, and
the normalization sequence gives away-corner capacity
`15+2-1-6=10`.

For the `(h,k)=(1,2)` free-position slice, the displayed lower-contact
solution, `lambda`, sextic resultant, `T_*` specialization, gcd checks, and
the embedded `Q6` Groebner basis `[T,a(a+1)]` are all reproduced exactly. The
`H` roots give legal nonzero `T_*` and `lambda`, but no such legal g5 survivor
also has `g6=0`. This is a slice control only. For the midpoint `(h,k)=(2,1)`
rank-drop, the augmented minors force `a=0` or `a=-2`; the legal solutions
`(T,t)=(-32/3,4)` and `(32/3,-4)` have nonzero lambda and the stated nonzero
g6 values.

The checker repair makes explicit the nonzero root-separation and `b` factors
that its rational pivots require. The theorem remains conditional on the
literal packet reconstruction, submersion, and fixed 24-unit budget. It does
not cover arbitrary `h!=2*k`, the rank-drop family globally, g7 or later
contacts, two-zero closure beyond the two controls, or JC2. No PLAN or graph
file was edited.
