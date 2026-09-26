# Lead audit: fixed-line collision narrowing

**Verdict: exact scoped narrowing.** The verifier defines (F=(p(x)-p(y))/(x-y)) and (G=(q(x)-q(y))/(x-y)), so their common zero set is exactly the collision locus (with the divided-difference closure also including diagonal points). The determinant numerator (E=p'(x)q'(y)-q'(x)p'(y)) differs from the stated motion determinant only by a sign and the factor ((x-y)^2), which is invertible on the off-diagonal locus. A unit ideal ((F,G,E)=(1)) over (mathbb Q[x,y]) remains the unit ideal over (mathbb C[x,y]); by the weak Nullstellensatz the common complex zero set is empty. Thus the (s=0) collision scheme has no (D=0) point for the exact displayed line pair.

The conclusion applies only to this fixed (d=6,h=2,k=3) line section. It provides no statement about moving fibers, arbitrary lower jets, or a complete source pair. The worker's verifier is exact rational algebra and the freeze records the exact input hash; I did not rerun it. No graph promotion is made.

Review base: `cad573c12911ab688aa21afc9cea734e9539237a`.
