# R30 note 22 — independent Luna Max review

19 September 2026. **PASS — exact [2,2,1,1] budget-filter scope only; no
promotion.**

## Frozen inputs

The candidate was reviewed at base
97e3524f4278421b4916db2adbfbf5b1a40eb111 and candidate commit
c67695098ecd2da77ec4af7dc5f74aef64c1c396. Exact digests:

    7b37b31b1ac89ccacfb26b6efe54fd154e60f4128be0de8bc4cadb0cce523066  22-q3-two-two-one-one-contact-budget.md
    5c49cb851fa9ad701a368ca0afcab1f3af2df698d58b0b3a65fc12d1faecd79b  check_q3_two-two-one-one_budget_filter.py
    68fa7cc4881dc45487b29f1f87bd9baeaac19a3bbe65cb10ee7976e7ffcbe104  17-q3-two-two-two-two-zero-genus-g6.md
    42b092ec4df278b90966820b92cc5b0b2549fb936a577b7b827d3996f5daa40c  check_q3_two-two-two_two_zero_genus_g6.py
    231f89eaba030bec2364eca18380bd09d87af52d59b7195403a33fb8fc955d6e  16-q3-two-two-two-one-zero-genus-delta.md
    9112f18585612a380c6aa2f19bc7076f9796d25f64008b7c97ae6b9b409e8521  check_q3_two-two-two_one_zero_genus_delta.py

The candidate and both directly cited bridge checkers were replayed from the
frozen tree. The candidate output was:

    PASS R30 q3 [2,2,1,1] position-honest contact-budget filter
    simple A0 roots: no Psi_u branch at s=0; double-root contacts: 1/2/3/>=5
    B0=0 closes below 24; one double-root zero forces I=23, delta>=11>10
    two double-root zeros force both g5=0 via shared-fiber delta bridge
    scope: literal [2,2,1,1], packet/submersion/budget assumptions retained

The cited bridge replays also pass, with outputs identifying the (4,6) fiber,
genus 15, corner delta 6, and away-from-corner capacity 10.

## Audit

The checker reconstructs the literal position-honest packet from
A0=(u-a)^2(u-a-h)^2(u-c)(u-d), using the actual coefficient polynomial
without translating any root. Its gcd computation gives
gcd(A0,A0')=(u-a)(u-a-h), while A0'(c) and A0'(d) are the displayed
nonzero products on the stated root-separation locus

    Delta=(-h)(a-c)(a-d)(a+h-c)(a+h-d)(c-d) != 0.

Thus the simple roots c,d are not Psi_u=0 points at s=0, and any other
finite root of A0' has A0 != 0, hence cannot be a simultaneous G=0 point at
s=0. This validates the claim that only the two double roots carry the
origin-side contacts in the fixed budget.

At a double root, the Hensel unit is w^2=A0''/2, equal to the two stated
nonzero products. The local recursion divides only by powers of this unit.
It gives, exactly,

    g1=3p,
    g2=2*(C0l-q^2/(4*w^2)),
    g3=D0l-q*C1l/(2*w^2)+r*q^2/(4*w^4)-z*q^3/(4*w^5),
    g4=0.

No division by lambda, p, q, r, or a root-separation factor is used.
Consequently the contact alternatives 1, 2, 3, 5, and >=6 are exhaustive
on the legal Hensel locus.

The four quadratic B0 strata relative to the two double roots are
exhaustive: identically zero, nonzero at both, exactly one zero, or zeros at
both. In the first stratum b1=b2=0 and lambda=d0 != 0, so both contacts are
at most three. In the second, both contacts are one. In the one-zero
stratum the other double root has contact one, forcing the zero branch to
have contact 23. In the two-zero stratum
B0=beta*(u-a)*(u-a-h), with beta*h != 0, and
lambda=-beta*(2*a+h)+d0 is retained rather than divided out.

For every stratum used by the global argument, the fiber f_K=Psi-K*s^4
has exact bidegree (4,6) and arithmetic genus 15. The literal corner has
delta 6 and at most two branches when lambda != 0. The horizontal-component
pivots are complete: A0'(c) and A0'(d) at simple roots; B0 != 0 at a
double root; B0' != 0 for a simple B0-zero at a double root; and
D0'=-b2 != 0 for a double B0-zero. Under the stated submersion hypothesis
the fiber is reduced, so every remaining component reaches the unique
corner and R <= 2. The normalization sequence therefore gives
away-from-corner capacity 15+2-1-6=10.

The one-zero contact 23 contributes floor(23/2)=11 > 10. In the two-zero
stratum, if the lower contact is 2, 3, or 5, the corresponding
(I_low,I_high) rows are (2,22), (3,21), and (5,19), and the same-fiber
delta totals are respectively 12, 11, and 11, all exceeding 10. The
resonance at order four is handled correctly in the low-contact 5 row.
Hence both double-root contacts are at least six, so both g5=0 conditions
are necessary; the later two-zero system remains open as stated.

## Verdict and scope

**PASS**, with no candidate repair required. This is an independent exact
checker and proof audit for the literal packet-13 q=3 [2,2,1,1] profile,
under pairwise root separation, the packet/submersion hypotheses,
lambda != 0, and the fixed 24-unit opposite-face budget. It filters all
quadratic B0 zero distributions and forces the two-double-zero stratum to
later contacts, but it does not close those contacts, other partitions, or
unrestricted JC2.
