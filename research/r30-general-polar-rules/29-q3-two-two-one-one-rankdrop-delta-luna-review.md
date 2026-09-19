# R30 note 28 — independent Luna Max review

19 September 2026. **PASS — exact S=1 rank-drop scope only; no broader
promotion.**

## Frozen inputs

The reviewed main checkpoint is
5f9d365dab1921007efc8792e4518351966bf6df. Exact digests:

    2ccb3e032b8c0af7c8126cad826879400e4d37e406bba76bad37365a3c772c9f  28-q3-two-two-one-one-rankdrop-delta-closure.md
    92a962b61890b548f6db26dc5cc3c52bcfcb3b3b033c34b28105883b7ad3e3fa  27-q3-two-two-one-one-g56-rankdrop.md
    d2786e5bd9af1a19be5c77b991299fce009ff223279d82fd62e42db38aa3c863  27-q3-two-two-one-one-g56-rankdrop-luna-review.md
    7b37b31b1ac89ccacfb26b6efe54fd154e60f4128be0de8bc4cadb0cce523066  22-q3-two-two-one-one-contact-budget.md
    5c49cb851fa9ad701a368ca0afcab1f3af2df698d58b0b3a65fc12d1faecd79b  check_q3_two-two-one-one_budget_filter.py
    27dd4e4a8b75282db7a77f3ae0b49c78f98de604d19eb1b54ad8f689109a2210  check_q3_two-two-one-one_g56_rankdrop.py

Both referenced checkers were replayed. The rank-drop replay returns a unit
ideal for the g5+g6 system at both a=0 and a=-1, while the g5-only systems
remain OPEN/non-unit. The note-22 checker returns the previously reviewed
capacity-10 and both-contact-at-least-6 bridge.

## Audit

The rank-drop packet remains literal and position-honest. At a=0 and a=-1
the global coordinate u is retained; writing t=u-a is only factorization.
The simple roots are smooth at s=0 by the A0' pivots, and the double-root
horizontal pivots are B0'(a)=-b and B0'(a+1)=b. The legal factors are
b != 0, p != 0, and 1-4p != 0, with lambda != 0. The local Morse units
at both double roots are p.

Note 22 gives, on this exact literal packet, I_a+I_(a+1)=24 and both
contacts at least six. Note 27's saturated g5+g6 unit ideals imply that
both g6 coefficients cannot vanish once both necessary g5 equations hold.
Therefore at least one contact is exactly six; the budget forces the
unordered pair to be {6,18}. This implication uses no generic-dimension
argument and does not treat the OPEN g5-only output as a certificate.

For the shared fiber with K_high equal to the order-four critical-value
coefficient at the contact-18 branch, the local Morse form is
Y^2+s^18*unit, giving delta 9. At the contact-6 branch, if its order-four
coefficient differs from K_high, the restriction starts at order four and
has delta 2. If the coefficients agree, g5=0 and g6 != 0 make the
restriction start at order six and give delta 3. Thus every possible
shared-fiber realization has finite delta at least 9+2=11.

The note-22 compactification applies without modification: exact bidegree
(4,6), arithmetic genus 15, corner delta 6 with at most two branches,
no horizontal components on the displayed pivots, reducedness under the
submersion hypothesis, and R <= 2. Its normalization inequality gives
away-from-corner capacity 15+2-1-6=10. Hence the shared-fiber delta lower
bound contradicts the capacity in both K_high-equal and K_high-different
cases.

## Verdict and scope

**PASS**, with no scoped repair required. The literal q=3 [2,2,1,1]
two-double-zero S=1 rank-drop chart is excluded at this exact packet,
submersion, leakage, root-separation, and fixed-24-budget scope, using the
finite g5+g6 filter and the reviewed genus/delta bridge. This does not
close the generic S != 1 probe, other partitions, later independent
claims, or unrestricted JC2.
