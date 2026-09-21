# Below-threshold coupling of the T123 single-cap family with the reviewed source-fibre inputs

21 September 2026. Fable/Claude lane-6 cross-lane packet (PLAN lane 6, user
authorized). AUTHOR-PROOF evidence for independent review. The universal
T1/T2/T3 exclusion and unrestricted JC2 remain OPEN. Nothing here is promoted.
Written at checkout `7a7100a644b125e1c174f2f2f0f4a48c0e5cf35a`; blob ids of the
consumed packets are in `README.md`.

## 0. Contract (docs/agent/research-workflow.md section 2)

    CLAIM: Under the hypotheses of T123/actual-gluing/09 (complete irreducible
      coprime divisor, source Euler one, N=1, marked minimal solid caps, one
      strict-threshold point z0, hence the single-cap family (A,r)), every
      finite point w of the divisor satisfies the exact defect caps
        Delta_w <= (m-1)(mult_w - b_w)                       (Theorem B)
        Delta_w <= d-1  when b_w = 1                          (Theorem C)
      and, at every unibranch A_{2k} point, the local group T(2,2k+1) must act
      transitively on e+Delta_w sheets with both meridians of type (e,1^Delta_w)
      (Theorem E). Summing gives d-1 <= (e-1)(delta_fin - b0(b0-1)/2)
      (Corollary D). For (p,q)=(3,4),(3,5) the ADE profile enumeration then
      leaves an exact finite list (Section 6).
    SOURCE: original target ring C[x,y], the complete reduced nonproper divisor
      D with birational polynomial normalization t -> (P_D(t),Q_D(t)),
      2<=p=deg P_D<q=deg Q_D, gcd(p,q)=1; the actual finite normalization
      Y -> A2 with X = Y \ M the source plane (C/201-202 interface); T123
      packets at the blob ids in README.md; C-lane reviews at HEAD 7a7100a6.
    INPUTS: established (reviewed at scope): C/126 branch separation (L);
      C/251-252 unibranch saturation n_w>=1 and the source Euler identity;
      C/267 s1 nontransitivity; C/02 Nori cost; C/127-128 ordinary node/cusp
      exclusion. Author-level: hs/01 s4-s6 (Delta decomposition, smooth-branch
      lemma), 09 (P),(D),(B) with the whole actual-cap chain 02/04/05/07;
      ag/05 point 1 (M -> D degree one), used only in Theorem E as hypothesis
      H-deg1. Classical: local Zariski-van Kampen generation by mult_w
      meridians; torus-knot local groups; Abhyankar-Moh semigroup / genus
      formula delta_fin = (p-1)(q-1)/2. Open: universal T123 exclusion.
    DELTA: new exact controls at points BELOW the strict threshold, which 09
      explicitly leaves open: a generation cap on every local defect, its
      coupling with the reviewed unibranch saturation and the d-1 budget, a
      decidable local-monodromy test, and the exact surviving list for
      (3,4),(3,5). Also the closed-form classification of threshold triples.
    FIRST GAP: the surviving records (Section 6) and the mu=30 (3,5) cases;
      more fundamentally the geometric premises of 02/04/05/07 and the
      realizability of a surviving profile on an actual (p,q) curve.
    CONTROLS: positive: B3 -> S3 (e,Delta)=(2,1); rs/03 family (4,2,k=1);
      T(2,5) on 5 points (3,2). Negative: T(2,5) -> S3 with a transposition;
      trefoil overlap-one (Lemma E.2). Mutations: relation exponent, threshold
      inequality direction, budget d instead of d-1, dropping Nori.
    OUTPUT: this note; check_below_threshold.py, .log, receipt.json.
      Consumer: T123 universal exclusion (README residual), PLAN lane 6.
    CHECK: `python3 check_below_threshold.py` (41 s, stdlib). Review targets:
      Theorem B's generation step, Theorem E's action type, Section 6 table.

## 1. Setting and the exact imported statements

Notation follows 09: L=p+q, R=pq-L, mu the covering degree, d the retained
degree, m=mu-d the missing degree over D, b_w the number of analytic branches
of D at a finite point w, mult_w the multiplicity of the germ (D,w), n_w the
number of actual source points over w, Delta_w>=0 the local defect.

(I1) Local identity [C/251 eq. (1)-(2), reviewed C/252; C/126 (L)]:
     mu = n_w + Delta_w + b_w m, with Delta_w := b_w d - (b_w-1)mu - n_w >= 0.
(I2) Source Euler [C/251 eq. (2), reviewed C/252 with the C/31 interface]:
     chi(X)=1  <=>  sum_w Delta_w = d-1.
(I3) Unibranch saturation [C/251-252]: b_w=1 implies n_w>=1.
(I4) Orbit decomposition [hs/01 s3-s4, author; immediate from reviewed (L)]:
     the local complement group L_w acts on the mu sheets; retained source
     points are singleton orbits; each missing point y over w is one orbit
     O_y with exactly one missing analytic branch, over one target branch
     beta_j(y); |O_y| = e_y f_y + r_y, where e_y f_y counts the missing sheets
     (f_y cycles of length e_y under a meridian of beta_j(y)) and r_y the
     retained sheets in O_y; Delta_w = sum_y r_y. Every meridian of another
     branch beta_l, l != j(y), fixes O_y pointwise, because every prime of the
     germ (Y,y) over beta_l is retained with index one.
(I5) Single-cap family [09 (P),(D),(B), author, conditional on 02/04/05/07]:
     if some finite point z0 has b0 L > pq, then b0(L-1) <= pq, exactly one
     missing cap, A=1 or A>=2 dividing p or q, and for an integer r>=1
       mu = pqr/A, e = m = (Lr-1)/A, d = (Rr+1)/A, Lr = 1 (mod A),
       1 <= r <= floor(b0/(b0 L - pq)),  A(n_0+Delta_0) = b0 - r(b0 L - pq).
(I6) Nori cost [C/02, INDEPENDENT-PASS-WITH-SCOPE]: for the displayed
     birational coprime curve as the complete divisor of a degree mu>1 Keller
     source, the finite non-nodal resolution cost satisfies E_fin >= L-1.
(I7) Ordinary node/cusp exclusion [C/127-128, PASS (SCOPED)]: the complete
     divisor cannot have only ordinary nodes and ordinary cusps.
(I8) Genus budget [classical; Abhyankar-Moh semigroup <p,q> of a one-place
     curve with coprime degrees, delta = number of gaps]: the finite delta
     invariants sum to delta_fin = (p-1)(q-1)/2. C/02's identity
     2#nodes=(r-1)(s-1) is the nodal instance.
(I9) Local generation [classical Zariski-van Kampen for a germ]: pi_1 of the
     complement of (D,w) in a small ball is generated by mult_w meridians, one
     for each point of D on a nearby generic line; exactly mult(beta) of them
     are meridians of the branch beta. For a unibranch germ with one Puiseux
     pair (a,b') this group is the torus-knot group T(a,b'); for A_{2k},
     T(2,2k+1) = <g1,g2 | (g1 g2)^k g1 = g2 (g1 g2)^k> with g1,g2 meridians.

Nothing below re-derives (I5); everything after Theorem A is stated for a
general finite point w and specialised to the family only where said.

## 2. Theorem A: the strict-threshold triples in closed form

**Theorem A.** Let 2<=p<q be coprime and b>=1. Then pq < bL and b(L-1) <= pq
hold together if and only if b = p-k for some 1 <= k <= p-2 and

    (p-1)(p-k)/k  <=  q  <  p(p-k)/k.

In particular p>=3, 2<=b<=p-1, and a point with at least p analytic branches
never occurs (09 already notes b<p). For p=3 the only triples are
(3,4,2),(3,5,2); for p=4: (4,9,3),(4,11,3); for p=5: (5,6,3),(5,7,3),
(5,16..19,4); for p=6: (6,11,4),(6,25,5),(6,29,5).

*Proof.* If b>=p then b(L-1) >= p(p+q-1) = pq + p(p-1) > pq. So b=p-k with
k>=1. Now (p-k)(p+q) > pq <=> p^2-kp > kq <=> q < p(p-k)/k, and
(p-k)(p+q-1) <= pq <=> (p-1)(p-k) <= kq. b=1 is impossible since p+q<=pq.
The script compares this closed form with a direct scan for p<=12, q<=90
(68 triples, identical). QED

The 09 family therefore applies only to these sparse (p,q). Everything else
(in particular every p=2 and every (3,q) with q>=7) has no strict-threshold
point, and 09's single-cap conclusion is not available there. This is a
scope statement, not an exclusion.

## 3. Theorem B: a generation cap on every local defect

**Theorem B.** Assume the hs/01 interface (normal finite Y, smooth etale X,
full SNC missing boundary, H_1(Z;Q)=0) and (I9). Let w be a finite point of
the complete divisor and y a missing point over w with distinguished branch
beta = beta_j(y). Then

    r_y <= (mult(beta) - 1)(e_y f_y - 1),

hence, with m = mu-d and at least one missing point over each branch,

    Delta_w <= (m-1)(mult_w - b_w).

In particular r_y=0 whenever beta is smooth (this recovers hs/01 s5 by a
different argument), Delta_w=0 at every point all of whose branches are
smooth, and in the single-cap family Delta_w <= (e-1)(mult_w - b_w).

*Proof.* L_w acts transitively on O_y. By (I9) L_w is generated by the
images of mult_w meridians g_1,...,g_{mult_w}. By (I4) a generator that is a
meridian of a branch other than beta fixes O_y pointwise: the germ (Y,y) is
unramified over that branch near y, so the small loop lifts closed on every
sheet of O_y. A generator that is a meridian of beta acts on O_y as f_y
disjoint cycles of length e_y on the missing sheets and fixes the r_y
retained sheets (retained primes have index one); its support in O_y has
exactly e_y f_y elements. Transitivity forces the supports of the mult(beta)
beta-meridians to cover O_y and to form a connected hypergraph; a connected
hypergraph with g edges of size s has at most gs-(g-1) vertices. Hence
|O_y| <= mult(beta) e_y f_y - (mult(beta)-1), i.e. the first bound. Summing
over the missing points y over beta gives, with sum_y e_y f_y = m and at
least one such y (m>=1 because d<mu, C/267 s1),
sum_y r_y <= (mult(beta)-1)(m - #y) <= (mult(beta)-1)(m-1); summing over the
branches of w gives the second bound. If beta is smooth, mult(beta)=1 and
r_y=0. QED

Remark. rs/03's family (cusp, e=4k, r=2k, degree 6k) satisfies
2k <= (2-1)(4k-1); the cap is attained up to one. So Theorem B is sharp in
order and cannot be improved to a Milnor-number bound, exactly as rs/03 warns.

## 4. Theorem C and Corollary D: coupling with the reviewed inputs

**Theorem C (unibranch cap).** Under (I1)-(I3): at every unibranch finite
point w, n_w >= 1 and therefore

    Delta_w <= d-1,   and the missing orbits over w carry mu-n_w <= mu-1 sheets.

Under the additional hypothesis H-deg1 (ag/05 point 1: the missing prime
maps with degree one onto D, so f_y=1 and there is exactly one missing point
over each analytic branch), the unique missing orbit over w has size exactly
e + Delta_w = mu - n_w, and a meridian of the branch acts on it as one
e-cycle with Delta_w fixed points.

*Proof.* (I1) at b_w=1 reads n_w + Delta_w = d; (I3) gives n_w>=1. The rest
is (I4) with one missing point. QED

**Corollary D (global budget).** Under (I1),(I2),(I8) and Theorem B, with a
strict-threshold point z0 of b0 branches,

    d-1 = sum_w Delta_w <= (m-1) sum_w (mult_w - b_w)
        <= (m-1)( delta_fin - b0(b0-1)/2 ),   delta_fin=(p-1)(q-1)/2.

*Proof.* delta_w >= sum_beta mult(beta)(mult(beta)-1)/2 + C(b_w,2) >=
(mult_w-b_w) + C(b_w,2); sum over w and drop all C(b_w,2) except at z0. QED

In the single-cap family the left side is (Rr+1-A)/A and m-1=(Lr-1-A)/A.
The script evaluates Corollary D for all 111 families with p<=7, q<=40: it
is never violated. It is an exact but weak inequality; the strength lies in
the pointwise caps and Theorem E.

Consequences already visible without any profile census:

* sum_w Delta_w = d-1 >= 1 in every family (d=1 would need A=Rr+1>q). So the
  divisor has at least one branch of multiplicity >=2 (also hs/03 s5).
* At the threshold point, 09 (D) bounds Delta_0 by b0 - r(b0 L-pq) (zero in
  the equality case); the budget d-1 must therefore be paid at OTHER points
  whenever d-1 exceeds that value, each paying at most
  min(d-1,(e-1)(mult_w-1)) if unibranch and (e-1)(mult_w-b_w) otherwise.
* If e=2 (i.e. Lr = 2A+1, e.g. (3,4) with A=3), every A_{2k} point carries
  Delta_w <= 1 (Theorem B), so at least d-1 distinct singular-branch points
  are needed; for (3,4), A=3 this is one point.

## 5. Theorem E: the local monodromy record at an A_{2k} defect point

**Theorem E.** Assume (I4),(I9) and H-deg1, and let w be a unibranch point of
type A_{2k} (one branch, multiplicity 2, link the torus knot T(2,2k+1)) with
defect Delta_w and missing index e. Then there is a transitive action of

    T(2,2k+1) = < a,b | (ab)^k a = b (ab)^k >

on N = e + Delta_w points in which a and b both have cycle type (e, 1^Delta_w).
Equivalently the pair (a,b) is fixed by the Hurwitz action of sigma_1^(2k+1)
(the local braid of y^2 = x^(2k+1)). In particular Delta_w <= e-1 (Theorem B
with mult=2), and the exact feasible set F_k(e) := {Delta >= 1 : such an action
exists} is a finite decidable invariant.

*Proof.* By H-deg1 the unique missing orbit O_y over w has e+Delta_w sheets
(Theorem C). The two Zariski-van Kampen generators are meridians of the
single branch and act as in Theorem B's proof: one e-cycle on the missing
sheets, identity on the Delta_w retained sheets. The group is T(2,2k+1) with
its standard two-meridian presentation; the relation is the fixed-tuple
condition for sigma_1^(2k+1) under (P1,P2) -> (P1 P2 P1^-1, P1). Transitivity
is the orbit property. QED

**Lemma E.2 (trefoil, overlap one).** For k=1 and e>=3, Delta_w = e-1 is
impossible.

*Proof.* Delta=e-1 means supp(a) and supp(b) share exactly one point x.
Choose y in supp(a) with y != x and a(y) != x (possible as e>=3). Then b
fixes y and a(y), so bab(y) = a(y) while aba(y) = a^2(y); the braid relation
forces a(y)=y, a contradiction. QED

**Lemma E.3 (e=2).** At an A_{2k} point with e=2, Delta_w <= 1, and
Delta_w = 1 requires k = 1 (mod 3).

*Proof.* N<=3 by Theorem B. For N=3 the only transitive choice up to
relabelling is a=(12), b=(23); c=ab is a 3-cycle and the relation reads
c^k a c^-k = b, i.e. the k-fold rotation of (12) equals (23), true exactly
for k = 1 (mod 3). QED

The script decides F_k(e) by exhaustive search over all e-cycles b whose
support meets the complement of supp(a) (transitivity forces this), with two
independent implementations of the relation (explicit word and Hurwitz
action) cross-checked against a full brute force over S_N for N<=7. Result
(k=1..4, 2<=e<=8; each cell lists the feasible Delta>=1):

    k=1 (A2):  e=2:{1} e=3:{1} e=4:{2} e=5:{1} e=6:{1,3} e=7:{1,2} e=8:{1,2,4}
    k=2 (A4):  e=2:{}  e=3:{2} e=4:{1,2} e=5:{1} e=6:{1,4} e=7:{1,3} e=8:{2,3,4}
    k=3 (A6):  e=2:{}  e=3:{}  e=4:{3} e=5:{2,3} e=6:{1,2} e=7:{1,2} e=8:{1,2,6}
    k=4 (A8):  e=2:{1} e=3:{1} e=4:{2} e=5:{1,4} e=6:{1,3,4} e=7:{1,2,3,5} e=8:{1,2,3,4}

Delta=0 is always feasible (b=a, the cyclic cover). rs/03's family is the
k=1 entry (e,Delta)=(4,2). No pattern beyond Lemmas E.2-E.3 is claimed.

Scope of Theorem E. It uses H-deg1 (ag/05 point 1, author level). Without
it the action type is (e_y^(f_y), 1^(r_y)) on each missing orbit and the
same fixed-tuple test applies orbit by orbit; the script does not run that
variant. For E6/E8 points the group is T(3,4)/T(3,5) with three meridian
generators; the same Hurwitz test with the braid (sigma_1 sigma_2)^(b') is
valid but is not executed here. Multibranch points with a singular branch
(D5, D7, E7) receive only the Theorem B cap.

## 6. Application: the exact surviving lists for (3,4) and (3,5)

By (I8) delta_fin = 3 for (3,4) and 4 for (3,5); every plane-curve
singularity with delta<=4 is simple (Milnor number 2delta-b+1 <= 8 < 9 =
mu(X9)), so the finite singularity profile is a multiset of ADE types. The
script encodes for each type (delta, b, mult, Nori cost, singular branches);
the costs are the multiplicities along the minimal embedded resolution to
SNC transversality (A_{2k}: 2k+2; A_{2k-1}, k>=2: 2k; A1: 0; D4: 3; D5: 5;
D6: 5; D7: 7; E6: 6; E7: 7; E8: 7), verified against 2delta = sum m_i(m_i-1).
Filters, in order: a strict-threshold point exists (else the 09 family does
not apply: 'outside'); 09 (B) and (I1) b <= 1+d/e at every point; (I6) total
cost >= L-1; (I7); the budget d-1 <= sum of the pointwise caps of Theorems
B, C and 09 (D); finally Theorem E over every distribution of d-1 among the
singular-branch points.

(3,4): L=7, threshold b0=2 (equality 2(L-1)=12=pq), r=1, three families.
13 profiles. Nori leaves D5 out (cost 5<6). Results:

    mu=12 (A=1,e=6,d=6, budget 5): A2+A3 and A1+A4 pass the arithmetic filters;
        both fail Theorem E (Delta=5=e-1: Lemma E.2 for A2; exhaustive for A4).
        The mu=12 family has NO surviving ADE profile.
    mu=6  (A=2,e=3,d=3, budget 2): A1+A4 survives (Delta=2 at A4, action
        a=(123), b=(345) of T(2,5)); A2+A3 fails (Lemma E.2).
    mu=4  (A=3,e=2,d=2, budget 1): A2+A3 survives (Delta=1 at A2, B3->S3);
        A1+A4 fails (Lemma E.3, k=2).

(3,5): L=8, threshold b0=2 (2L=16>15, 2(L-1)=14<=15), r<=2, four families.
30 profiles. Results:

    mu=15 (A=1,r=1,e=7,d=8, budget 7, n0+Delta0=1): arithmetic survivors
        A2+D5, 2A2+A3, A1+A2+A4; all fail Theorem E (F_1(7)={1,2},
        F_2(7)={1,3}; the budget 7 cannot be met). NO survivor.
    mu=10 (A=3,r=2,e=5,d=5, budget 4): seven arithmetic survivors, all fail
        Theorem E (F_1(5)={1}, F_2(5)={1}, F_3(5)={2,3}). NO survivor.
    mu=6  (A=5,r=2,e=3,d=3, budget 2): survivors A3+A4 (Delta=2 at A4),
        2A2+A3 (Delta=(1,1)), A1+A2+A4 (Delta=(0,2)); excluded: A2+D5, A2+A5,
        A1+A6, A1+A2+A3.
    mu=30 (A=1,r=2,e=15,d=15, budget 14): excluded A2+D5, A2+A5, A1+A2+A3
        (Lemma E.2 or cap); UNDECIDED A3+A4, 2A2+A3, A1+A6, A1+A2+A4 because
        the search space (15-cycles in S_29) exceeds the run limit.

Mutation controls (arithmetic survivors per family): with the budget d
instead of d-1 the counts change from 2 to 0 for every (3,4) family and from
3/7 to 2 for the (3,5) families; without Nori they grow from 3 to 4 (mu=15)
and from 7 to 9 (other (3,5) families), while the (3,4) counts stay 2 (the
only Nori-killed (3,4) profile, D5, is then killed by the budget: it is the
threshold point with n_0+Delta_0=0, so its cap is 0 < d-1);
the wrong threshold inequality direction gives a different triple list;
changing the relation exponent flips the (e,Delta)=(2,1) verdict.

**Theorem F (exact surviving parameter list, conditional).** Under (I1)-(I9)
and H-deg1, a complete irreducible coprime divisor with p=3 that carries a
strict-threshold point can only be one of
    (3,4): mu=6 with profile A1+A4, or mu=4 with profile A2+A3;
    (3,5): mu=6 with profile A3+A4, 2A2+A3 or A1+A2+A4;
    (3,5): mu=30 with profile A3+A4, 2A2+A3, A1+A6 or A1+A2+A4 (undecided).
Each listed record also fixes the local data: e.g. (3,4), mu=4 has d=2, e=2,
n_0=Delta_0=0 at the tacnode, n_w=1 and a 3-sheet missing orbit with the
standard B3->S3 action at the cusp. Not excluded here; see Section 7.

## 7. Non-claims, first open implication, consumer

* Nothing here proves JC2, the universal T123 exclusion, or that any listed
  record is realized by a polynomial Keller map. The lists are necessary
  conditions only.
* The geometric premises of 02/04/05/07 (actual caps, corner, transfer,
  N=1) and 09's derivation of (P),(D) are consumed as author-level inputs and
  not re-proved. H-deg1 is used only in Theorem E and the orbit sizes.
* Realizability of a surviving profile on an actual (3,4) or (3,5) polynomial
  curve (e.g. whether some t -> (t^3+at, t^4+bt^2+ct) has A1+A4 or A2+A3)
  is NOT checked; it is the natural next exact test and would remove
  records independently of the cap chain.
* Theorem E is not run for E6/E8 points, for multibranch singular points,
  or for the (3,5) mu=30 cases; those receive only Theorems B-D.
* The p>=4 threshold pairs ((4,9),(4,11),(5,6),...) receive only Theorems
  A-D (no profile census; delta_fin >= 10 exceeds the ADE range).
* Theorem B's step "(I9) generators of other branches fix O_y" is the (L)
  mechanism of C/126 applied to every meridian, not only to the transported
  retained test; a reviewer should confirm that reading.

First open implication (for the family): exclude the records of Theorem F,
either by realizability of the profile on a (p,q) curve, by the E6/E8 and
multibranch versions of Theorem E, by T1 (simply connected source) applied
to the explicit retained/missing incidence forced by these local records, or
by a universal argument replacing the profile census. Below the threshold
for other (p,q), 09's single-cap structure is unavailable and the multi-cap
case remains as open as before this packet.

Consumer: the T123 universal exclusion (T123/README.md residual) and PLAN
lane 6. Proposed evidence node (author level, not promoted):
T123_BELOW_THRESHOLD_DEFECT_CAPS, depends_on T123_FINITE_BRANCH_CAP_FORCING,
T123_ARBITRARY_LOCAL_BRANCH_BUDGET, C251/C252, C02, C127/C128.
