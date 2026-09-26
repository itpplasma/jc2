# Row8c leading-form checkpoint: overlap and exact first bridge

23 September 2026. Worker evidence, not a new theorem or independent review.
Author started at 42bdf64d9322c448611fa3f9e0c0bd02578f143f; incoming
bb3-r8c-keller-leading-forms was then read at origin/main=7d6dc351.
The controller subsequently advanced shared HEAD. No authoritative files changed.

The incoming Theorem NQ and its scoped review subsume the exclusion I
independently derived on the explicit Morrow chart. Do not publish a duplicate.
The existing proof and review are research/coord-20260922/
bb3-r8c-keller-leading-forms/{proof.md,review-opus/review.md}.

The exact first bad bridge in the original proposed attack is applying
(p_N,q_N)=(6,9) to every actual marked leaf. The correct reviewed formulas
are p_N=6+7z1+4z2+z3 and q_N=9+7z1prime+4z2prime+z3prime, where the
z terms are effective horizontal-zero intersections. The constant
Jacobian forces enough such zeros, not their absence. The node orders
(o,k,c)=(3,7,4) alone do not remove these terms.

There is a second transfer limitation: the incoming review explicitly
does not verify E1 and E2 monomial rays for arbitrary beta. My exact
pole-space calculation assumes the explicit beta=0 chart, so it cannot
silently supply the missing E1 grading in NQ section 5.

For retained computational evidence only, check.py computes the complete
pole spaces on that explicit chart. Let H=f^3u, t=f(H-l), l!=0. With
v_E1(f,u)=(-1,3), v_N(f,u)=(4,-19), and regularity under
f=1/z, u=z^3(l+zt), the bounds (2,6) give span(1,t,t²), and (3,9)
give span(1,t,t²,t³,H). Every monomial f^a u^b in the respective spaces
has a<=3b+r and 4a>=19b-3r, hence b<=r; this proves the finite support
bound independently of any search cutoff. Substitution and exact linear
algebra give dimensions 3 and 5. Thus P=A(t), Q=B(t)+dH and
Jac(P,Q)=d Aprime(t) f²t, which vanishes on the retained line f=0.
This exclusion is already implied by NQ max(p_N,q_N)>=19.

A useful explicit mutation is P=t², Q=t³-3t+H. These have nonzero
Jacobian 2f²t² and are algebraically independent, with nodal M restriction
(t²,t³-3t+l), but dependent N-leading forms. Therefore removing the old
control identity P³=Q² is insufficient: full algebraic independence
still leaves the same leading obstruction. This is not a Keller map,
a finite-normalizer realization, or a new row8c exclusion.

Check provenance: SymPy 1.14.0, exact Q[l] arithmetic. The support/kernel
calculation is independent from direct differentiation and restriction
of the bracket to f=0. Controls: (f,u) has bracket one; (t²,t³) has zero
bracket; the nodal mutation has nonconstant bracket. Direct chart
calculation gives df wedge du=-z^-16 v^-5 dz wedge dv for
f=z^4v,u=z^-19v^-5. Initial script assertions exposed structural
expression normalization and this chart coefficient; both were repaired
before the passing run. They did not affect the pole-space exclusion.

Recommended next distinct task: determine the lawful E1-face description
with general beta, and then use the retained-line identity
P1 Q0prime-P0prime Q1=1 without assuming the absent horizontal-zero
terms vanish. That producer remains open; this worker makes no status claim.
