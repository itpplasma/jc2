# All-degree trigonal two-cusp exclusion with empty actual finite tails

21 September 2026. AUTHOR-PROOF-CONDITIONAL; fresh independent review pending.
Initial source pin: ea118a912e1cfb950374ce3def51fba4cc0391b9.
This is a continuation of the T123 all-template lane, not a review of its author.

## EXACT TARGET

For every integer q>3 coprime to 3, exclude an actual degree-mu>1 polynomial
Keller source whose COMPLETE reduced nonproper divisor C has a birational
polynomial normalization of coordinate degrees (3,q), exactly two distinct
unibranch multiplicity-two finite singular points, and otherwise only ordinary
nodes, provided its SAME finite normalization and actual source boundary satisfy
the empty-tail contracts below. The number and analytic coefficients of the
nodes and the two cusp orders are not bounded in the statement. Zero nodes are
allowed. The degree q of the normalization coordinate is not the source field
degree mu or a polynomial degree of the Keller map.

The downstream consumer is C_20260921_T123_GLUING_RESIDUAL. This theorem removes
the entire stated empty-tail two-cusp class, uniformly in q, rather than adding
a necessary condition with no exclusion. It complements, rather than repeats,
R1-TUBE/one-bad-mult2-aacfe482-astra (exactly one bad point) and the earlier
(3,7) packet. It does not assert that every source is in this class.

## FIRST UNSUPPORTED BRIDGE AND SOURCE CONTRACT

The actual source-to-cap construction remains an AUTHOR premise. In particular,
one may NOT infer it from abstract Seifert fillings or a numerical passport.
We use the following exact inputs on one actual finite normalization Y, its
retained open X=A2, its original sheet action and its actual end.

1. The closed missing set is a nonempty union of c separated primes, without
   isolated omissions. Each missing prime has normalization mapping isomorphically
   to the normalization A1 of C. At every finite missing point the pair is smooth
   with one smooth missing axis; the finite local map is etale off that axis.
2. Each actual relatively minimal finite arm is empty. Its determinant is one.
   The canonical cap equation in the transported meridian marking is

       e_j A_j = q+2,       e_j>=2, A_j>=1.                 (C)

   This is the alpha=1 specialization of actual-gluing/04--05. The lower bound
   e_j>=2 also follows from the local singular-branch degree test below. Index-one
   points may not be silently discarded in other applications.
3. The connected ACTUAL exterior has fibre degree one. Its inherited exceptional
   orders C_i>1 each divide 3 or q. The completed boundary is S3. All retained
   caps are the actual retained meridians. Missing slopes are

       lambda_j=A_j m_j-h,

   with positive target relation [h]=3q[m]. The inherited and added genuine
   cone orders are pairwise coprime and their total number is at most two.
4. The original-source Euler identity, the smooth-branch zero-defect lemma,
   the one-pair local degree theorem, and the exact covered-base and signed
   filling equations written below hold on these SAME primes and sheets.

The source scope of these assumptions is exactly the empty-tail part of
T123/actual-gluing/02,04,05,07, with local-degree.md and its one-pair
 topological-transfer.md. Those author inputs are not independently certified
by this packet. The numerical no-solution theorem below is unconditional once
its explicit integer equations/inequalities are supplied.

## 1. Curve and local-source inputs

A unibranch multiplicity-two complex plane germ has one Puiseux pair. Write
our two types as (2,2U-1), (2,2V-1), with U,V>=2. Their delta invariants are
U-1 and V-1. The total finite delta of a birational (3,q) polynomial curve
is q-1: its projective degree is q, arithmetic genus is (q-1)(q-2)/2, and
its unique infinity branch has orders (q-3,q), hence delta (q-4)(q-1)/2.
For q=4 that infinity branch is smooth and the same formula gives zero.
Consequently, with n ordinary finite nodes,

       n=q+1-U-V>=0.                                     (G)

The reduced cusp (2,2U-1) requires U-1 multiplicity-two blowups and two final
multiplicity-one separations for SNC transversality. Its finite resolution cost
in C/02 is therefore 2U. The two-cusp cost is 2(U+V). C/02's reviewed Nori
consumer excludes the actual source when that cost is less than q+2. Thus it
suffices to treat

       2(U+V)>=q+2.                                      (N)

No other finite singularities are permitted in this cost calculation. In
particular a tacnode, cusp-smooth collision or triple point cannot be inserted
without redoing (G),(N). This is why arbitrary finite contacts remain outside
this theorem.

For a missing prime of index e_j, the actual smooth-axis local-degree theorem
at the two cusps gives respectively

       N_U=e_j(2U-1)/U,   N_V=e_j(2V-1)/V.

Integrality and gcd(U,2U-1)=gcd(V,2V-1)=1 give

       U|e_j,  V|e_j.                                    (I)

These equations fail for a nontrivial cyclic quotient point; that is exactly
where the empty-tail restriction is used. The defects at the two cusps are
respectively e_j(1-1/U) and e_j(1-1/V). Nodes contribute zero. Set M=sum e_j.
The exact retained Euler equation consequently gives

       d-1=M(2-1/U-1/V),  mu=M+d.                       (E)

This counts retained SHEETS of the original source, not retained curve germs
and not a quotient action. Both cusps meet each missing normalized prime once
by the degree-one source contract.

## 2. One integer system preserves the actual marking

Put D=q+2, L=D+1, r=D/U, s=D/V, and exchange cusp names so r<=s. Equation (C)
and (I) make r,s integers. If A_j is a genuine added cone order, it divides
both r and s. Write g=gcd(r,s). Let v be the number of regular missing caps
(A_j=1), let u be the number of nonregular missing caps, and t the number of
inherited cones. Define

       S=v+sum_added 1/A_j,       Q=product_all_cones orders.

An empty product is one. Then

       M=D S,  c=v+u,
       mu=1+(3D-R)S,       R=r+s.                        (2.1)

The actual orbifold and signed filling equations are

       mu L/(3q) = M-c+2-t+sum_inherited 1/C_i,          (2.2)
       |Q*(mu/(3q)-S)|=1.                              (2.3)

Equation (2.3) uses alpha=1 and the ACTUAL slopes A_j m_j-h. It is not a
homology conclusion from a chosen reembedding. In particular (2.1) gives

       Q*[1+(6-R)S]=+3q or -3q.                         (2.4)

Eliminating mu from (2.2)--(2.3) gives the five possible cap-count formulas
below. These are also exactly the appropriate rows of actual-gluing/07.
Two new nonregular cones will be excluded in the next paragraph.

    t u  old orders     added order    v
    0 0  -              -              (D+3)/2
    1 0  C              -              (D+2+C)/(2C)
    2 0  C,E            -              (D+1+C+E)/(2CE)
    0 1  -              a              (D+a)/(2a)
    1 1  C              a              (D+1-C+a)/(2Ca).   (2.5)

Here v is an integer >=1. The v=0 one-added-cone rows would require a=L+1 or
L+C, whereas a|D; they are impossible. The two-added-cone row is unavailable
because of (2.6) below, not omitted by the checker.

By (G), U+V<=D-1, and by (N), 1/r+1/s>=1/2. Thus r=s=2 is impossible and
all profiles belong to

       r=2, s>=3;  r=3, 3<=s<=6;  r=s=4.               (2.6)

In particular g is 1,2,3 or 4. All added orders divide g. There cannot be two
coprime added orders greater than one. Hence u<=1 and any added order is 2,3
or 4. At most two total genuine cones is part of the actual S3 contract.
This proves the exhaustiveness of (2.5); it does not classify arbitrary
Seifert fillings.

## 3. Uniform bound R<=11, not a search cutoff

Only r=2 in (2.6) could have R>=12. Then D is even and any added order is 2.
The (0,0) row is impossible by the parity of (D+3)/2. For the (1,0) row,
(2.4) and (2.5), with C the old order, give one of

       R D=(8-R)C+24-2R,
       (12-R)D=(R-8)C+2R.                               (3.1)

For R>=12, the first right side is negative and the second is positive while
its left side is nonpositive. Both are impossible. The (0,1) row has the
same equations with C replaced by a=2.

For the (1,1) row with a=2 the corresponding equations are

       R D=(10-R)C+30-3R,
       (12-R)D=(R-10)C+3R-6.                            (3.2)

Again neither has a solution with R>=12.

For (2,0), denote Q=CE. The two signs give

       R D=2CE+(6-R)(1+C+E)+12,
       (12-R)D=(R-6)(1+C+E)+12-2CE.                    (3.3)

The cap count v>=1 gives 2CE<=D+1+C+E. The first equation would imply
(R-1)D<0 for R>=12. The second implies

       (13-R)D >= (R-7)(1+C+E)+12,

so R<=12. At R=12 it requires (C-3)(E-3)=18. The only unordered positive
solutions with C,E>=2 are (4,21),(5,12),(6,9). In each, an order divisible by
3 and greater than 3 would have to divide q, impossible because gcd(3,q)=1.
Thus R=12 is also excluded. We have proved

       5<=R<=11.                                       (3.4)

This argument applies to every q and all allowed cap counts.

## 4. Uniform bound D<=267

We now bound D without enumerating q. The positive sign of (2.4) is
impossible in the (0,0),(1,0),(0,1),(1,1) rows. For (1,0) and (0,1), use
(3.1) and C<=D-2 (or a<=D/2): if R<=8 it implies (2R-8)D<=8, and if R>8
its right side is at most 4. Since D>=6, neither is possible. For (0,0),
positive sign gives R D=32-3R, also impossible. For (1,1), v>=1 implies
2Ca<=D+1-C+a; positive sign would imply

       (R-1)D <= (7-R)(1+a)+(5-R)C+12 <=22,

for 5<=R<=11, a<=4, C>=2. Already R=5 gives D<6, and larger R only worsens
this inequality.

The negative-sign equations give these uniform bounds:

* (0,0): (12-R)D=3R-8, hence D<=25.
* (0,1): (12-R)D=(R-8)a+2R, hence D<=34.
* (1,0): if C=3, D<=31. Otherwise C divides q, so write D=kC+2.
  Then [(12-R)k-(R-8)]C=4(R-6). For R<=8 this is impossible for D>=6
  (at R=8 it gives D=4). For R=9,10,11 respectively, kC=4+C/3,
  kC=8+C, kC=20+3C, and positivity of the integer bracket gives
  C<=12,16,20. These imply D<=10,26,82 respectively. Thus D<=82.
* (1,1): (12-R)D=C(R-6-2a)+(R-6)(1+a)+12. If the coefficient of C is
  nonpositive, D<=37. The only positive-coefficient possibility is R=11,a=2,
  giving D=C+27. If C=3 this is 30; otherwise C|q=C+25, so C|25 and D<=52.

For completeness the (2,0) row, with old coprime orders C,E, has two cases.
If neither order is 3, both divide q; their coprimality makes CE|q and
D>=CE+2. Positive sign in (3.3) is then impossible: at R=5 it implies
3CE<=C+E+3, which fails for coprime C,E>=2; at R=6 it gives D=CE/3+2;
for R>=7 the right side is too small for D>=CE+2. For negative sign,
R=5,6 also give D<=0. For 7<=R<=11, put w=R-6. Equation (3.3) and
D>=CE+2 imply

       3CE <= 5C+5E+15.

Order C<=E. If C=2, this gives E<=25. If C>=3, it gives
E<=(5C+15)/(3C-5)<=15/2. In either case C,E<=25. Then (3.3) gives

       D <= 5*(1+25+25)+12=267.

If one old order is 3, write the other as B|q and q=kB. Positive sign gives
[Rk-(12-R)]B=6(6-R). R=5 allows only k=2,B=2,D=6; R=6 requires k=1 but
then v=(B+3)/(3B)<1; R>=7 is impossible by sign. Negative sign gives
(12-R)(k+1)B=6(R-6); its positive solutions have (k+1)B<=30, hence D<32.
Both old orders cannot be 3, by coprimality.

Together these cases prove the absolute bound

       6<=D<=267, or 4<=q<=265.                         (4.1)

This is a theorem derived under the source equations, not a degree bound on
arbitrary Keller pairs, and not a value selected because a scan stopped there.

## 5. Exhaust the proved finite remainder

The finite specification is precisely (G),(N),(C),(I),(2.1)--(2.3), old
orders dividing 3 or q, and the cone constraints stated above. The first
checker lists divisors U,V of D, all five rows (2.5), and all old/added orders
in their proved ranges. It keeps exactly integer v>=1 and tests both raw
(2.2) and signed (2.3). Every source admitted by the paper maps into this
finite set by Sections 1--4.

Executed with Python 3.13.5:

    python check_trigonal.py > checks.log

It checks 175 values of q, 408 cusp profiles after (3.4), 6688 cone templates,
and 676 integral cap-count records. There are ZERO survivors.

A separately written second author implementation does not import the first
checker, use R<=11, or use the five formulas for v. It solves the RAW linear
orbifold equation (2.2) for v, with the geometric cap-count bound
0<=v<=floor((D+3)/2); an identically zero equation is explicitly handled by
that finite range. It then tests the signed determinant and exact local
integrality. It checks 12106 raw configurations, including 41 integral
orbifold candidates; there are ZERO survivors and no identically zero
linear equations. Command:

    python verify_direct.py > direct-checks.log

These implementations are distinct author computations, not independent
mathematical review. Their shared geometric specification and the proof of
(4.1) still require a fresh reviewer. No source existence or rejection is
inferred from a solver timeout or an unproved cutoff.

The zero result contradicts the image of any stipulated actual source.
This proves the target theorem under the written source contracts. QED.

## 6. Negative controls and what remains

Dropping the Nori condition admits the following exact numerical record:
q=10, (U,V)=(2,3), four regular caps of e=12, one inherited cone of order 2,
M=48, d=57, mu=105. Its source-Euler equation, genus count (six nodes), local
degree integrality, orbifold equation and signed filling determinant all
pass. In fact |2*(105/30-4)|=1. But its actual finite resolution cost would
be 2(U+V)=10<12, so Nori rejects any curve/source with that profile.
This is not a constructed complete source or an exterior monodromy action.
Reversing the cap sign gives 15 instead of one; changing the cap count or
one cusp denominator is detected separately by the checker.

The theorem needs NO general inverse-line Milnor bound, no local-to-global
ordinary subgroup generation, no guessed source disks and no reverse
Ramanujam/Fujita reconstruction. It does use actual slopes and empty finite
tails. Nonempty tails, higher/multibranch finite contacts, more than two
intrinsic branches outside trigonal degree, special infinity and reducible
complete divisors remain outside scope. The universal T123 node and all four
unrestricted inverse identities remain OPEN.

## Provenance and read depth

The consumed repository files and blob pins are in sources.json. The actual
local-degree and topological-transfer producers are AUTHOR; C/02's Nori
consumer is INDEPENDENT-PASS-WITH-SCOPE. No status is promoted here.

Nori, Zariski's conjecture and related problems, Ann. Sci. ENS 16 (1983),
305--344, DOI 10.24033/asens.1450, Proposition 3.27 on printed p.331: the
primary statement and proof were read in parsed text and visually checked on
PDF page 27 (zero-based). It assumes a smooth projective surface, a nodal
curve transverse to the additional removed divisor, and C^2>2r(C). C/02's
resolved-pair construction and the explicit cusp costs above are the
applicability map, not an assertion that the unresolved curve is nodal.
Primary PDF: https://www.numdam.org/article/ASENS_1983_4_16_2_305_0.pdf .
The direct `item/...pdf` endpoint initially failed; the `article` endpoint
succeeded. No claim of independently replaying Nori's complete paper is made.

Novelty is unresolved. The new contribution claimed at author scope is the
uniform integer reduction (3.4),(4.1) and its exhaustive empty finite
consumer for this actual-source class, not the classical genus/Nori/local
polar theory. All coordinator changes are proposed in integration.md only.
