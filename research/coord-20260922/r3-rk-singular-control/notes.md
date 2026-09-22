# Checkpoint notes: RK singular-control search

See `proof.md` for the card and the full verdict. This file records the (a)-(e) checklist for G2, and
the abbreviated record for G3 (both computed exactly; the automorphism argument in `proof.md` Section 2
disposes of G4/G5 without new computation). Scripts: `g2_algebraic.py`, `g2_branch.py`, `g3_algebraic.py`,
`g3_branch.py`(inline, see logs), `g4_algebraic.py`, `g4_branch.py`, `g5_algebraic.py`. Logs are the
`.log` files with matching basenames.

## G2 = tau_2 o S o tau_3, S = (x+y^2, y)

**(a) Jac = 1.** `g2_algebraic.py`: `Jac G2 = 1` (sympy, exact, identically — printed directly, no
approximation).

**(b) mu and S_G2, exact.** Elimination (lex Groebner, saturating by the inverted non-properness locus
x*(9x^7+y^2)): f(x,s,t) = 16 s^2 t^4 + 8 s t^2 x^3 - s + x^6, monic and degree 6 in x, so mu = 6
(= 3*1*2: deg(tau_3)=3, deg(shear)=1 since the shear (a+b^2,b) is a source automorphism, deg(tau_2)=2).
disc_x f = 46656 s^5 (16 s t^4 - 1)^2 (`g2_branch.py`). Removing the non-properness image (x=0, i.e.
s=0, is already IN this list, not removed — it is a genuine ramification locus, checked in (c) below;
the Jelonek/complement-of-Omega locus for this word is contained in the same x=0, P=0 strata already
tracked from the tau_2/tau_3 denominators, consistent with R1's G1 treatment) leaves the reduced curve
S_G2 = {s=0} u {16 s t^4 - 1 = 0}.

**(c) Singular points of S_G2, with type.** Both components are smooth as plane curves (s=0 is a
coordinate line; 16st^4=1 is the smooth graph s=1/(16t^4) over t != 0), and they are disjoint (s=0 is
incompatible with s=1/(16t^4)). `solve([D,D_s,D_t])`-style checks and the direct substitution in
`g2_branch2.log` confirm no common point. **S_G2 has no singular points**: delta=0, Milnor number 0,
branch count 1 at every point (unibranch trivially, since smooth).

**(d) Global monodromy, two methods.** Not run to completion this checkpoint (time budget): the answer
is not needed to settle (c)/(e), since no singular point exists to test locally, and R1 already
establishes the analogous global computation (D_4) for the structurally identical G1. Flagged as
deferred, not invented.

**(e) Local monodromy at each singular point.** Vacuous: S_G2 has no singular points, so there is no
point at which to test abelian vs. nonabelian local image. At the two smooth-branch strata themselves
(s=0, order 6; 16st^4=1, order 3 plus 3 unramified sheets), the local image is cyclic by construction
(Lemma 2, `zero-excess-orevkov/proof.md`: a smooth branch forces an abelian, in fact cyclic, local
image) — consistent, not a new fact, not computed further.

**Conclusion for G2:** no nonabelian singular unibranch point. Reason: S_G2 is smooth (disjoint union of
one A^1 and one C^*), so by Lemma 2 every local image on it is already forced abelian; a nonabelian local
image needs S_G itself to have an actual singular point, which G2 does not produce.

## G3 = tau_3 o S o tau_2 (abbreviated: same shape as G2)

f = x^6 + 729 s^4 t^6 - 243 s^3 t^4 + 27 s^2 t^2 - s = x^6 + c(s,t), a pure 6th power, so disc_x f is
c(s,t)^5 up to a constant. c = s*(9st^2-1)^3 (`g3_branch.log`). Reduced S_G3 = {s=0} u {9st^2-1=0}: two
smooth disjoint components again (A^1 and C^*). No singular point of S_G3. Same conclusion as G2. (The
3-fold model V(f) is singular along a curve because c carries an odd power beyond 1, but that is a
non-reducedness artifact of the (x,s,t) elimination model, not a singularity of the branch curve S_G3
itself — recorded in `proof.md` Section 3 so it is not mistaken for a hit.)

## G4, G5 (automorphism-precomposed G1): disposed of without new singular-point search

`g4_algebraic.py`/`g4_branch.py` give f_G4(x,s,t) = 16s^2t^4+8st^2x^2-s+x^4, identical to R1's f_G1.
`g5_algebraic.py` gives G5(x,y) algebraically equal to G1(x+y^3, y). Both are explained by the
automorphism-invariance fact in `proof.md` Section 2: precomposing with a source automorphism cannot
change S_G or rho, since both live in the target plane. Neither is a new control.

## Checklist status

- First nonabelian singular unibranch example: **none found** among the 5 words checkpointed.
- Reason: every S_G tried is smooth (a disjoint A^1 union C^*); Lemma 2 already forces cyclic local
  monodromy on a smooth branch, so a nonabelian local image was structurally impossible on these 5
  words before the singular-locus computation even ran.
- T1-T3 (torsion note 19) flag: **not raised** — no candidate reached the stage of having a singular
  unibranch point to feed those tests, so nothing "seemed to pass" them.
- Status: OPEN for the search target (no control built yet); EXACT-COMPUTATION-SCOPED for each of the 5
  individual (Jac, S_G, singular-locus) computations reported above.
- Next step (not done, flagged for the covering lane / next checkpoint): three-tau words (e.g.
  tau_2 S tau_2 S tau_2) or repeated-same-side tau_2 tau_2 words, where the outer branch locus is no
  longer a bare coordinate line and so has room to meet the inner one — see `proof.md` Section 4.
