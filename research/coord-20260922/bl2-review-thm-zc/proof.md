# bl2: fresh review of Theorem ZC (harness card; details in review.md)

| Card | |
|---|---|
| Claim | Theorem ZC (docs/zero-correction-cyclic-germs.md, sha256 3b845218...): on an original plane Keller map, b=ell-e*k=0 at a boundary point forces a smooth cyclic germ (u,w)->(u^e,w), a smooth branch and k=1. |
| Evidence status | INDEPENDENT-PASS-WITH-SCOPE (fresh reviewer, not the author). Orevkov jc86 Lemma 2.1 QUOTED-CHECKED (primary text, statement p.2 and proof p.4; Lemma 2.2's induction not re-audited). |
| Base commit | 0e45682c7cd22def94ad3639b283b066cdb3e710 |
| Cell | R4 f=2 at mu=11 (FA/16): D' with a cuspidal branch. It is now excluded at the reviewed scope. |
| Mechanism | Orevkov endpoint chain, giving pi_1(X_z-E)=Z. Then b=0 gives pi_z^{-1}(C)=E and a connected etale cover of B-C. A finite-index cyclic subgroup of a knot group means C is smooth. Normal extension gives the smooth cyclic germ and k=1. |
| Depends on | Orevkov Lemma 2.1; normalization-boundary-budget item 1 (separation) and (B5); good neighbourhoods; Milnor fibration; Grauert-Remmert. |
| Controls | The s.6 germ and w^2=x^2-y^3 fail at ZC l.78 (the endpoint input of l.44; H1=Z+Z/3). The A_{n-1} germ uv=r^n fails at l.68 (separation). The fold cusp has b=1 (l.60-64). C*xC, Danielewski, Briancon and RK fail at l.8/l.38 (not an original A^2->A^2 polynomial map). The 3D control: dimension two is used at l.38-50 and l.80, the triple-root locus has b>0, and nothing over-proves. |
| First gap | None in ZC. Editorial: l.68 should cite separation (budget item 1). Registry: add Orevkov L2.1 and a ZC row. Residual after ZC: nodal quartic D' and (L) at mu=11 (smooth branches, crossing unconstrained by ZC). |
| Oracle | zc_oracle.py / zc_oracle.log (sympy: Groebner, Reidemeister-Schreier and Fox cross-check, Smith forms of chains). |
