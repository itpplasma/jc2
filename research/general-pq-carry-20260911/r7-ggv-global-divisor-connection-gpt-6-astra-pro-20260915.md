# R7 global connection: coefficient-field descent and contact square classes

15 September 2026. GPT-6 Astra Pro. **AUTHOR PROOF, unreviewed.**
The arbitrary mixed c=0, b!=0 sector is **OPEN**. New theorems below concern
m=0 explicitly; no extension of their descent assertion to m!=0 is claimed.
All root locations may be complex and all multiplicities are retained.

```text
TERMINAL CLAIM: exclude every corrected normalized polynomial GGV solution
  with c=0,b!=0,d>=3, both m strata and both leading roots.
ESTABLISHED: reviewed C1/C2 reconstruction and principal parts; R5 source
  coefficient; R6 full connection identity and rational-kernel injectivity.
NEW CHECKPOINT: T alone determines q,A,b over its coefficient field at m=0;
  a contact Artin-algebra square class must vanish; exact fixed T profiles
  underlying the rational d=48 and d=243 controls cannot have ANY full lift.
FIRST GAP: no universal obstruction to the remaining T profiles is proved;
  m!=0 forcing contains mq, so the scalar descent proof does not apply.
FALSIFIER: a full m=0 solution whose coefficients do not descend to T's
  field, or whose specified contact-algebra unit is not a square there.
FORBIDDEN: assume q or its roots real; use a generic nonsquare to rule out
  every specialization; replace E=0 by local polynomiality; divide by m;
  promote a rational-kernel uniqueness statement to inhomogeneous emptiness.
CHECK: check_r7_ggv_global_connection.py; 35 PASS, 0 FAIL, 0.397 s.
```

## 0. Inputs and exact scope

Paths below are relative to research/general-pq-carry-20260911/.
[C1] r3-resj-uniform-astra-c1-20260914.md, sections 3-4.
[C2] r3-resj-uniform-astra-c2-20260914.md, sections 1 and 4.
[R5] r5-mixed-contact-divisor-gpt-6-astra-pro-20260914.md, sections 1-4.
[R6] r6-mixed-moment-gpt-6-astra-pro-20260915.md, sections 1-2, and
r6-mixed-moment-full-bounds-gpt-6-astra-pro-20260915.md, section 3.
Reviewed scopes: controller-uniform/reviews/r3-resj-uniform-astra-b-r4-opus.md
and controller-uniform/reviews/r6-mixed-moment-astra-opus.md.
[R7-origin] r7-mixed-origin-rows-astra-20260915.md at worker tip 80ede582:
its higher-row formula and d=48 row are reused as a regression, not reproved
or claimed as new. The three-location duality continuation at 438ea65 was
also inspected; none of its exclusions is an assumption of our theorems.
The existing C5 residue closure merely recovers the leading equation;
we do not repeat it as a new invariant.

Read AGENTS.md, current PLAN.md, docs/target.md and packets/preamble.md.
Branch: worker/r7-ggv-global-divisor-connection-gpt-6-astra-pro-20260915,
created at main 6227898 and reconciled to 7d323cd before this checkpoint.
The live R7 tips and the relevant R6 mixed/origin/duality work were inspected.
No main/max, controller dashboard, proof graph, or existing note is edited.

A full solution has q monic of degree d>=3, deg A=2d,
q(0)=m, q'(0)=0, A(0)=-m^2/4, A'(0)=b!=0, [y^2]A=c=0, and

 B0=mq/4-by/6,
 E=6(A-q^2/4+B0)^2-4yAA'-6B0^2+byq^2=0.

Write C=q^2-2mq+4by, R=1-2yT, so 4AR=C. The reviewed T has
T=O(y^2) at zero and T=theta/y+O(y^-2) at infinity, where

 theta^2=d/3,  a=lc(A)=1/[4(1-2theta)].                   (1)

Both signs of theta are retained. At a nonzero contact alpha of q
multiplicity e, T has pole order 2e; at a simple-A noncontact it has a
simple pole of residue one; it is regular elsewhere. These are exhaustive.

## 1. A connection over the field of its own coefficients

Let K be any subfield of C containing the coefficients of T in reduced
monic-denominator form. On the trivial line over P^1 consider the
meromorphic connection

 nabla_T V=(V'-6yT^2 V)dy.                               (2)

Its finite singularities lie away from the marked origin. Infinity has
residue 6theta^2=2d for the connection form -6yT^2dy, so its polynomial
horizontal exponent is the resonant integer 2d. This is not an assertion
that a rational horizontal section exists.

**Lemma 1.** For a nonzero proper T regular at 0, with at least one finite
pole, the operator L_T=partial_y-6yT^2 is injective on C(y). Every rational
solution of L_T V=1+3yT is polynomial. At each pole alpha of T of order r,
that polynomial V has a zero of EXACT order r.

Proof. Every pole alpha is nonzero. A nonzero homogeneous solution would
satisfy V'/V=6yT^2, whose right side has a pole of order 2r>=2, while a
rational logarithmic derivative has only simple poles. This is [R6]'s
argument, extended to simple poles as well as contact poles.
If an inhomogeneous V had a pole of order s away from poles of T, V'
would have the unmatched pole s+1. At a pole of T its potential term
would instead have order 2r+s, strictly greater than s+1 and the forcing
order r. Thus V has no finite poles and is polynomial. At a T pole, if
V vanishes to order v>=0, the unique lowest term on the left has order
v-2r, whereas the forcing has order -r. Hence v=r. QED.

**Theorem 2 (T-only rigidity and field descent, m=0).** For a full solution
with m=c=0,b!=0, the coefficients of q,A,b belong to K. Moreover at a fixed
T there is AT MOST ONE normalized triple (q,A,b), even allowing arbitrary
complex coefficients initially. In particular its coefficient field equals
the field generated by the reduced rational function T.

Proof. The reviewed exact identity [R6], section 1, gives

 L_T(A/b)=1+3yT.                                        (3)

There is a finite nonzero pole: otherwise the nonzero proper rational T
would be polynomial. Put V=A/b. Lemma 1 proves uniqueness. The coefficient
equations for a polynomial V of degree <=2d form a finite linear system
over K. Its unique solution over C therefore lies in K, by row reduction
over K; no assertion about fixed fields of arbitrary automorphism groups
is needed. Write lambda=lc V!=0. Equation (1) then gives

 b=a/lambda in K, A=bV in K[y], q^2=4AR-4by in K[y].      (4)

The unique monic square root of the last polynomial lies in K[y]: solve
its coefficients successively from the top, dividing only by 2. Therefore
q also descends. Every step determines its object uniquely from T.
Conversely T=(1-(q^2+4by)/(4A))/(2y), proving equality of the two coefficient
fields when K is taken minimal. QED.

This is stronger than [R6]'s uniqueness for fixed T,b: b and q are no
longer independent data. It uses the FULL equation (3). Local principal
parts and A polynomial do not imply the descent and cannot replace (3).
It does not say that a complex T has a real coefficient field.

**Corollary 2.1 (exact T-only test).** Fix d>=3 and a reduced nonzero
T=N/P in K(y), P monic, P(0)!=0, T=O(y^2), deg N=deg P-1, with (1).
Solve the linear rational equation (3) with V(0)=0. If it has no solution,
there is no m=0 full lift. If it does, the solution is polynomial of
degree 2d and P|V. Set b=a/lc V, A=bV and

 W_T=4b[V(1-2yT)-y].                                   (5)

There is a full normalized m=c=0 lift exactly when W_T is the square of
a monic polynomial q. The lift is then unique.

Proof. Lemma 1 supplies polynomiality and P|V. A polynomial solution of
degree D>1 has leading left coefficient (D-6theta^2)lc(V)y^(D-1), so
D=2d. Degree <=1 with V(0)=0 would force V=y by the equation at zero;
then (3) forces T=0 or T=-1/(2y), both excluded. Thus D=2d.
The numerator (5) is polynomial and monic of degree 2d by (1).
At zero (3) gives V=y+O(y^4), so W_T=O(y^4). A polynomial square root
therefore has q(0)=q'(0)=0. All initial conditions follow, and the reviewed
independent square identity E=-4Ay F_T on 4AR=C proves E=0. Necessity
is (3)-(4). No local condition has been substituted for this last equation.
QED. This reduces the m=0 problem to a linear connection test and ONE
polynomial-square test without separate unknown A,b or root configurations.

## 2. A global square class in the contact Artin algebra

For a full m=0 solution write q=y^k HJ as in [C1], with k>=2, contacts H
including full multiplicities, and S the squarefree simple-A factor.
Thus P=H^2S. The canonical squarefree decomposition of P over K determines
H,S over K: its simple factors constitute S, its even-order factors give
H. Set eta=(q/y^k)(0), tau=[y^(2k-2)]T and c_k=3(4k-3)/k.
The source formula [R5] is EXACT and nonzero:

 tau=-k eta^2/[2b(4k-3)].                               (6)

If ord_0 T is not an even integer >=2, an m=0 lift is already impossible.
Assume H!=1, and form the finite, possibly NONREDUCED algebra B=K[y]/(H).
Both N and S are units in B.

**Theorem 3 (contact square class).** The unit

 Xi_T=c_k tau N/S in B^*                                (7)

is a square IN B, not merely after extension to C. Consequently

 (c_k tau)^(deg H) Res(H,N)/Res(H,S) in K^{*2}.           (8)

Proof. Theorem 2 puts q,b and eta in K. Let v=q/H, a unit modulo H.
The exact contact congruence in [C1] is 3y v^2 U=-2by modulo H^2;
y is a unit there. Therefore U=-2b/(3v^2) modulo H.
From N=H^2 S'-2HH'S+US obtain N/S=U modulo H. Equations (6)-(7)
now give Xi_T=(eta/v)^2 in B. This proves the assertion including every
nilpotent direction. Taking determinants of multiplication on B gives
(8); for monic H the determinant is the polynomial resultant. QED.

Equivalently, at a contact alpha of multiplicity e, with
q_e=[(y-alpha)^e]q and t_alpha=[(y-alpha)^(-2e)]T,

 c_k tau t_alpha=(eta/q_e)^2 in K(alpha)^{*2}.            (9)

Thus any discrete valuation of this unit must be even. Under any REAL
embedding of K(alpha), its value must be strictly positive. Roots are not
assumed real: the embedding condition is an explicit additional test.
Being a nonsquare in a generic function field is not a proof of nonsquareness
at every specialization; (7)-(9) must be tested in the actual profile field.

## 3. CRT hostile controls: the full equation forces more than local squares

Consider the two exact rational profiles from the earlier CRT controls:

 T_48=4y^2/[(y-1)^2(y+1)],
 T_243=9y^2/[(y-1)^2(y-1/4)].                            (10)

Their minimal coefficient field is Q and k=2. At contact alpha=1 the
pairs (tau,t_alpha) are (4,2) and (-36,12), respectively. Equation (9)
would require, respectively,

 60 in Q^{*2},             -3240 in Q^{*2}.              (11)

Both are false. Therefore NEITHER T admits ANY full normalized m=0 lift,
regardless of b or the number/multiplicities of regular noncontact roots.
This removes even exceptional CRT parameters at these fixed profiles,
not merely the generic non-solutions verified in [R6]. These fixed large
profiles also violate the inherited R6 degree bounds; we do not claim they
were previously viable full solutions. The new mechanism is field descent,
which is independent of those bounds and valid at every contact profile.

The local CRT solutions themselves are not contradicted: their origin and
contact square roots can live in extension fields of Q. It is the FULL
connection that forbids that extension at a full normalized solution.
In particular (11) is NOT an assertion that negative complex numbers cannot
be squares. No m!=0 control is excluded by Theorems 2-3.
The original-square y^6 coefficient -1008 of the older d=48 m=0 control is
also recovered independently, matching [R7-origin].

## First gap

For arbitrary complex T, neither rational connection solvability nor the
monic square in (5) is ruled out. The field K can be nonreal, and (7) can
be a square; (8) is only a necessary norm test. For m!=0 the forcing in
L_T A=b(1+3yT)-(3/2)mqT still depends on mq and no T-only descent is proved.
Thus neither general mixed-sector emptiness nor (Res_j) nor JC2 is claimed.

## Controls and verification

The checker derives the source/contact coefficients from the original E,
not from (7), checks the congruence in a repeated-contact algebra, and
computes (11) directly from (10). It retains both leading roots through
b=0 homogeneous calibrations. T=-1/[2(y-1)], V=y-1 is an exact rational
inhomogeneous solution outside the marked hypotheses: injectivity does not
mean inhomogeneous emptiness. T=1/y has the homogeneous solution y^6,
showing why excluding a pole at the marked origin matters.
Abhyankar, triangular and Jacobian-zero controls are checked only at their
actual bracket scope; no chart-to-scalar image or perfect-power inference
is asserted. The completion, finite-row, (32,48) and extreme-row controls
have no new scalar transfer here. Predictions all matched. No rational
Groebner basis, repository-wide gate, independent referee, or promotion to
PROVED HERE is claimed. The standalone oracle gives 35 PASS, 0 FAIL.
