# Round-3 independent check: R6(a') id-12, U12 boundary + pi_1 at fresh points

    METHOD     (1) Own elimination of the U12 bad locus: substitute id-12 (k=6s(s^2+m))
               BEFORE building F, work in pure polynomial rings (no fraction-field
               discriminant), take squarefree decomposition of D=Res_y(F,F_y) in x over
               Frac(Q[s,m]), then Res_x(radical, radical') -- a genuinely different route
               from the reviewer's per-factor disc(quad)/disc(cub)/res(...) chain.
               (2) pi_1(A^2\C) via sirocco ZvK at a NEW generic U12 point and a residue-
               curve point, using a GENUINE second projection x'=x+c*y (c generic; this
               substitutes x -> x'-c*y, mixing x into the fibre, unlike y->y+cx which the
               review flagged as leaving the x-fibres unchanged).
    RESULT     U12 boundary: own route gives EXACTLY the same 9 irreducible curves as
               review-opus s.3 (equal, not sub/superset). At new point D=(1,2,18) in U12:
               pi_1=Z (2 independent genuine shears agree). At residue point E=(1,0,6)
               (c=m/s^2=0, outside U12): pi_1 = <x0,x1 | x1x0x1=x0x1x0>, the trefoil/B_3
               braid relation, NONABELIAN (abelianization Z), confirmed by 3 independent
               computations (default vertical projection + 2 distinct genuine shears).
    STATUS     EXACT-COMPUTATION-SCOPED
    BASE       6f745727 (origin/main; writes only this directory)
    CELL       FA/08 R6(a') I=2, E-stratum id-12 (bl2-r6a-E-stratum12-pi1 / review-opus)
    INPUTS     p,q formulas from bb6-r6a-i2-46-instance s.1; id-12 identity k=6s(s^2+m)
               from bb8-r6a-E-strata-zvk; U12's 9-curve list from review-opus s.3
    AGREEMENT  U12 boundary: EQUAL. pi_1=Z at D: AGREES with author/reviewer claim, now
               via a mechanism free of the flagged shear defect. pi_1 at E: nonabelian --
               NOT computed before (E lies outside U12, was not one of the 2 sample
               points checked by author/reviewer)
    NON-CLAIMS This does not extend the mu=9 exclusion to residue curve c=0: Lemma LC's
               abelian consumer does not apply when pi_1 is nonabelian, and no new
               exclusion mechanism for that case is attempted here. Does not touch id-12's
               other 7 residue curves, s=0, ids 7/8, or any other E-stratum. Does not
               upgrade U12 beyond ECS (still the reviewer's computation, now independently
               reproduced, not a fresh proof of Lemma LC's hypothesis from first principles)

## 1. Independent U12-boundary elimination (task 1)

`step1_id12_discofdisc.sage` substitutes k=6s(s^2+m) into p,q (bb6 s.1 formulas, own
re-derivation, checked against the stated p',q' by `.derivative()`), builds
F=Res_t(p-x,q-y) (monic in y, deg_y=4, deg_x=6, matching bb2/review-opus), and computes
D=Res_y(F,F_y) directly via Sylvester-matrix resultant over a pure polynomial ring
Q[s,m,x] (deg_x D=13, matching both prior computations exactly). A first naive attempt --
Res_x(D,D_x) -- comes out IDENTICALLY ZERO: D has a built-in repeated-factor structure
(quad(x)^3, cub(x)^2, from the two A2-cusp branches and their node images) for ALL (s,m),
so its own x-discriminant vanishes everywhere by construction, not just on a special
locus. This null result is itself a useful independent confirmation of the (1,3,2)
multiplicity pattern review-opus reports, obtained without ever forming quad/cub
explicitly.

Own fix: take the squarefree decomposition of D in x over Frac(Q[s,m]) (multiplicities
1,2,3 at degrees 1,2,3 -- again independently reproducing "1+2+3" distinct-root pattern),
multiply the distinct factors into a radical of degree 6, and take Res_x(radical,
radical'). Factoring the result over Q[s,m]:

    s^58, m^109, (-4s^2+3m)^2, (3s^2+4m)^2, (12s^2+m)^2, (32s^2+m)^4,
    (2s^2+m)^6, (-8s^2+81m)^7, (-s^2+4m)^9

The 9 REDUCED factors -- s, m, s^2-4m, 81m-8s^2, 2s^2+m, 3m-4s^2, 32s^2+m, 3s^2+4m,
12s^2+m -- are EXACTLY review-opus s.3's 9 curves (lc_x D = s^4 m^8; disc quad =
s^2(s^2-4m)^3; disc cub ~ s^4 m^7(81m-8s^2)^3; res(lin,quad) ~ m(2s^2+m)^3;
res(lin,cub) ~ m^3(3m-4s^2)(32s^2+m)^2; res(quad,cub) ~ s^4 m^3(3s^2+4m)(12s^2+m)
(81m-8s^2)^2(s^2-4m)^3), same set, no extra or missing curve. As a separate check, the
leading (x^6) coefficient of the radical itself is -84934656*s^4*m^8, vanishing exactly
on s=0 or m=0 -- both already in the list, so no additional degree-drop locus is missed
by using the formal degree-6 resultant. AGREEMENT: EQUAL.

## 2. pi_1 at a fresh U12 point and a residue point (task 2)

`step2_build_F.sage` builds F at D=(s,m,k)=(1,2,18) [checked against all 9 factors:
values 1,2,-7,154,4,2,34,11,14, all nonzero -- genuinely new, not A=(1,1,12),
B=(2,-1,36) or the reviewer's extra check C=(3,-2,90)] and at E=(s,m,k)=(1,0,6)
[m=0, i.e. c=m/s^2=0, one of review-opus s.3's 8 residue curves]. `step3_single_try.sage`
substitutes X -> X-c*Y into F(X,Y) (a genuine linear change mixing x into the fibre
coordinate, so the swept pencil becomes x-c*y=const, transverse to x=const) and calls
`zariski_vankampen.fundamental_group` on the result.

At D: c=1/3 succeeds directly (`step3_D_c13.log`, 6.8s): `<x0|>` (free on 1 gen = Z).
c=2/5 also succeeds after one internal sirocco retry (`step3_D_c25.log`, 17.4s): same
`<x0|>`. Two independent genuine shears agree: pi_1(A^2\C)=Z at D, corroborating the
author/reviewer claim by a mechanism the review's defect (i) does not apply to (unlike
y->y+cx, here the x-fibres genuinely change: c=2 and c=5/2 aborted with repeated
"Singularity detected" -- sirocco's braid-monodromy tracker chokes on some shear values
for this sextic-in-x curve, not all; this is a real (if intermittent) limitation of the
oracle at this degree, reported honestly rather than hidden by only trying values that
work).

At E: default (unsheared) vertical projection, c=1/3, and c=2/5 all succeed and AGREE
EXACTLY (`step4_E_cross.log`): `<x0,x1 | x1*x0*x1*x0^-1*x1^-1*x0^-1>`, i.e. the braid
relation x1x0x1=x0x1x0. `step5_gap_id.sage` computes abelian_invariants=(0,) (rank-1
free abelian, i.e. Z) but the group itself is nonabelian (2 generators, only 1 relator,
the standard trefoil-knot-group/B_3 presentation): pi_1(A^2\C) at E is NONABELIAN, not Z.
This is a genuinely new data point (E, on residue curve c=0, was not one of the 2+1
points the author/reviewer checked) and shows U12's genericity hypothesis is load-
bearing: leaving U12 changes the isomorphism type of pi_1, not merely its presentation.

## 3. F6-type reduction (task 3)

Not invoked. The reviewed F6 Galois/profinite reduction (bb7 r6c-galois-orbits) is valid
only when the consumer factors through a finite quotient of pi_1; Lemma LC's consumer
here (UNBLOCK_20260920_ABELIAN_COMPLEMENT_AUTOMORPHISM) uses the FULL abelianization of
pi_1=Z directly (every finite-index transitive action of Z is free), not a finite
quotient selected a priori, so F6 is orthogonal to this cell and was correctly not used
by the author or reviewer either.

## 4. Controls (unchanged from bb6/bl2, re-verified none is triggered here)

C*xC pairs fail at "the retained sheet" (source not A^2, chi(X)!=1 input to the
transfer); Danielewski A^2->Y_(l+1) (review-luna) fails because target Y is not A^2, no
plane-curve complement exists; the fold cusp W=(z^3+wz,w) fails at etaleness (critical
curve, no mate); Briancon fails for the same no-mate reason; the 3D control
(docs/control-normalization.md) fails at the plane ZvK input (its source is not A^2\C
for any such C); RK maps fail at the retained-sheet step, as for C*xC. None of these
lines change between id-12, U12 and the residue curve E: the mu=9-vs-mu=1 consumer, when
it applies at all, never touches the controls' constant-Jacobian / collision structure.

## Files

step1_id12_discofdisc.sage/.log (task 1, U12 boundary), step2_build_F.sage (build F at
D,E), step3_single_try.sage + step3_D_c13.log, step3_D_c25.log, step3_D_c2.log (aborted),
step4_E_default_and_cross.sage + step4_E_cross.log (task 2, point E, 3-way agreement),
step5_gap_id.sage (group identification), D1_id12.sobj, DD_own.sobj, FD.sobj, FE.sobj.

## Summary (10 lines)

U12 boundary AGREEMENT: EQUAL -- own squarefree-decomposition-of-radical route
reproduces review-opus's 9 curves exactly, no sub/superset, plus a degree-drop check
(lc of the radical) confirming no locus is missed. pi_1 at fresh generic point
D=(1,2,18): Z, cross-checked by 2 independent genuine transverse shears (x'=x+c*y,
c=1/3 and 2/5), agreeing with the author/reviewer claim via a mechanism free of the
review's flagged shear defect (sirocco does abort for some other shear values, e.g.
c=2, 5/2 -- a real, reported oracle limitation). pi_1 at residue point E=(1,0,6)
(c=0, outside U12): NONABELIAN, the trefoil/B_3 braid relation <x0,x1|x1x0x1=x0x1x0>,
abelianization Z, confirmed by 3 independent computations (default + 2 shears). This is
a new observation (E was not checked before) showing U12's genericity hypothesis is
necessary, not decorative; it does not itself exclude anything at c=0 (Lemma LC's
abelian consumer does not apply to a nonabelian pi_1). F6 profinite reduction correctly
not invoked (consumer uses full Z, not a finite quotient). No control is triggered.
