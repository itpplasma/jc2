# R30 note 15 — Luna review of the q3 `[2,2,2]` next-contact filter

19 September 2026. **PASS AFTER SCOPED CHECKER REPAIR, EXACTLY THROUGH
`g4`.** The candidate is frozen at
`f157ebcea4d85c632c1b13805a1838b238ad70dc`, based on
`b6a647a598fa0492e01ac1b71b0aac42246f56e5`.

Reviewed note SHA-256:

```text
14-q3-two-two-two-next-contact-filter.md
4382e43da0dc57f51b8a51b1e39a9f1ff34cc744f192bd2200d85ca3c0c414d7
```

The frozen checker digest was
`48a5db0840f7d8c60f88043d9e378fcd0e3381f4b493ad1a277d0532595d6771`.
I made one candidate-scoped checker repair: the old separation assertion was
tautological. The repaired checker digest is
`491c5127e92a30b3da73aa2a57204b8d90c51d879e476ee5f5d7a994133ff5a4`.

## Replay

```text
python3 research/r30-general-polar-rules/check_q3_two-two-two_next_contacts.py

PASS R30 q3 [2,2,2] next-contact filter
g1=3*B(alpha), g2=2*J2, g3=J3, g4=0
B0=0: packet lambda=d0; every smooth branch has I<=3; total over three roots <=9
B0 nonzero: zero patterns are none, one simple, two simple, or one double
scope: literal q3 [2,2,2] through g4; g5 and later contacts remain open
```

## Audit and verdict

**PASS at the stated scope after the checker repair.** For
`W(alpha+x)=w*x+z*x^2+x^3`, the packet local form has `A2=w^2` and
`A3=2*w*z`. Hensel extraction therefore gives exactly

```text
g1=3*p
g2=2*(C0a-q^2/(4*w^2))
g3=D0a-q*C1a/(2*w^2)+r*q^2/(4*w^4)-z*q^3/(4*w^5)
g4=0.
```

The only Hensel division is by `2*w^2`; for the literal cubic `W`, each
`w=W'(alpha)` is a product of the two root separations. The legal locus is
therefore the stated distinct-root divisor
`Delta=(a-c)(a-d)(c-d)!=0`; neither `lambda`, `q`, nor `r` is divided out.
The `g4` vanishing is Euler resonance for `M=4`, so the first unresolved
coefficient after `J2=J3=0` is genuinely `g5`.

For nonzero quadratic `B0`, its zeros on three distinct roots are exhaustively
none, one simple, two simple, or one double. A nonzero quadratic cannot vanish
at all three roots by the value Vandermonde. At a zero, `q!=0` is the simple
case and `q=0,r!=0` the double case; the formulas remain valid without
dividing by either quantity.

If `B0=0`, then `b0=b1=b2=0`, so the literal packet relation gives
`D0=d0=lambda!=0`. Each branch has `g2=2*C0a`; if that vanishes, the next
coefficient is `g3=lambda`. Thus every branch has `I_alpha<=3` and the three
root sum is at most `9`. This is a valid fixed-stratum cap, not a full
`[2,2,2]` closure.

The original checker did reconstruct the position-honest packet bands and
local formulas, but its separation check was `separation-separation==0`.
The repair now checks the explicit `W'(a),W'(c),W'(d)` factors and the
separation polynomial, while retaining the rational-function-field
localization. No note formula required repair.

The exact open boundary is the nonzero-`B0` locus with `J2=J3=0`, where `g5`
and later contacts remain unanalyzed. No claim is made beyond `g4`, no other
multiplicity partition or global polar budget is closed, and no JC2 conclusion
is drawn. No PLAN or graph file was edited.
