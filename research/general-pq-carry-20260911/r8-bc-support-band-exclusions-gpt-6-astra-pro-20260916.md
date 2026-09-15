# R8-4: a mandatory support interval and uniform sparse-q exclusions

**Hypotheses and scope.** Over C, assume the FULL corrected normalized
GGV system, m=mu3=0, q monic of degree d>=4, k=ord_0 q>=2,
deg A=2d, A(0)=0, b=A'(0)!=0, c=[y^2]A!=0. Every coefficient of
q not explicitly zero on a named support stratum is unrestricted complex.
Both leading roots and all multiplicities/locations of A are retained.
All new results are **AUTHOR PROOF, unreviewed**. They exclude the specified
families completely, but the unrestricted bc!=0 target is still OPEN.

Branch: worker/r8-bc-many-point-gpt-6-astra-pro-20260916.
Dependency checkpoint: 0b9a6a7e3346b0322ca732a5825a78f1c2df54ab.
Initial main read: 4a98d94ac3fbdbed7f4b4995c687e3870386e9bc.
Reconciled main: 4a7add6104d021c2f2f3b0e903f66d15096b56c9.
The intervening diff changes none of this note's mathematical inputs or
worker files; its new mixed-profile computations are not used here.

    TERMINAL CLAIM: no complete bc!=0 solution, all d, both m strata.
    ESTABLISHED: [W] Theorem 1 (the entire nonzero origin window);
      [A3] Theorem 2 (the exact high-row polynomial construction).
    FIRST GAP: active supports whose semigroup contains the entire
      required interval, and the m!=0 stratum, are not excluded here.
    FALSIFIER: a high-row coefficient outside its support semigroup,
      or a vanishing constant f_n from [W].
    FORBIDDEN: finite d as all d; roots of q as roots of A; c_geom as
      c_res; dropping the b-source pivot or the first q-dependent row;
      algebraic-sign arguments on arbitrary complex coefficients.
    CHECK: check_r8_bc_origin_support.py, exact original-square oracle,
      66 PASS in 1.037 s. No Groebner bases or external CAS.

References relative to research/general-pq-carry-20260911/:
[W] r8-bc-origin-window-gpt-6-astra-pro-20260916.md, Theorem 1, Corollary 1.1.
[A3] r3-resj-uniform-gpt-6-astra-pro-A-20260914.md, Theorems 2 and 4.
[M5] r5-resj-miner-astra-20260914.md, Sections 1-3.
The all-d high-row construction is cited, not reclaimed as a new theorem.

## 1. Full high rows force a much longer support test

Write

    q=y^d+sum_(r=1)^(d-2) p_r*y^(d-r),
    Delta={r:p_r!=0}, Gamma=<Delta> subset Z_(>=0).

If Delta is empty then [A3, Theorem 2] already gives b=0. Otherwise let
s=max Delta=d-k, r0=min Delta. A coefficient can be complex, but its
weight is the indicated positive INTEGER. [A3, Theorem 2] determines
A_j=[y^j]A as a polynomial over the chosen leading-root field in the p_r,
with wt(A_j)=2d-j, and determines b with wt(b)=2d-1. Specializing m=0
removes exactly the monomials containing m, not any other stratum. Thus

    2d-j not in Gamma  ==> A_j=0.                         (1)

This implication uses all the descending high rows, including the
exceptional b pivot. It does NOT hold for an arbitrary polynomial A.
The scalar pivots are nonzero at both theta=+/-sqrt(d/3), as already
proved in [A3]. There is no division by a p_r.

**Theorem 2 (mandatory support interval, AUTHOR PROOF).** Every full
solution in the stated bc!=0, m=0 sector satisfies

    {2s+1,2s+2,...,2d-1} subset Gamma.                    (2)

In particular gcd Delta=1. If 2k-1>=r0, EVERY integer >=2s+1 lies in
Gamma (its conductor is at most 2s+1).

Proof. [W, Theorem 1] says A_j!=0 for every 1<=j<=2k-1. Apply the
contrapositive of (1); reversing the indices gives exactly (2), an
interval of length 2k-1. It contains consecutive integers, proving
gcd Delta=1. When its length is at least r0, its first r0 integers give
one representative of every residue class modulo r0. Add a nonnegative
multiple of r0, which belongs to Gamma, to obtain every integer above
the interval's left endpoint. QED.

This is strictly stronger than checking only wt(b),wt(c) in Gamma.
For example Gamma=<4,5> contains 2d-2,2d-1 for EVERY d>=8, but
11=2s+1 is absent. Thus the old endpoint support test allows these
supports and (2) excludes them. No count of multiple roots of A is used.

**Explicit row certificate.** If (2) fails, choose the largest missing
weight w in this interval and set j=2d-w. If b and c are nonzero then
j>=3, since their weights are already present. The high rows give A_j=0.
If an earlier origin row fails, the full system is already excluded.
Otherwise [W, Corollary 1.1] supplies the exact nonzero row

    R_(4d-j-1)=[y^(j+1)]E
      =2(2j-3)(-1)^(j-2)f_(j-1)*c^(j-1)*b^(3-j).        (3)

Hence the support stratum with bc!=0 is EMPTY, not just generically
empty. In the coefficient ring localized at b, c^(j-1) belongs to the
ideal of these origin rows after imposing the high-row construction
and the support restriction. This follows by successive substitution
using only the unit pivots -2b(2i-3). The exponent depends on the support
and degree; no forbidden uniform fixed-exponent certificate is asserted.

## 2. Exclusion of an upper-band support, uniformly in every parameter

**Corollary 2.1 (AUTHOR PROOF).** If Delta is nonempty and

    min Delta > (2 max Delta+1)/3,                         (4)

then there is NO full bc!=0, m=0 solution on that support, for any d>=4.

Proof. Set s=max Delta. A sum of zero, one or two elements of Delta,
with repetitions, is at most 2s. A sum of three or more is strictly
larger than 2s+1 by (4). Thus 2s+1 is absent from Gamma, contradicting
(2). The case s=1 does not satisfy (4) and is not silently excluded.
QED.

This is a restriction on coefficient DROP indices, not on the number
or multiplicities of the roots of A. Unlike a fixed upper band in d,
its threshold depends on the ACTUAL s=d-k. In particular it continues
to apply when k grows with d.

## 3. Complete all-degree exclusion for two active drops

**Theorem 3 (AUTHOR PROOF).** For EVERY 4<=r<s and d>=s+2, there is
NO full normalized bc!=0 solution with

    m=0, q=y^d+u*y^(d-r)+v*y^(d-s), u*v!=0.              (5)

Both leading roots are covered. Every complex u,v is covered; A can
have arbitrarily many simple roots in any complex configuration.
There is NO extra lower bound on k=d-s beyond k>=2.

Proof. The mandatory interval (2) contains 2s+1,2s+2,2s+3 because
2k-1>=3. Consider a representation

    2s+h=i*r+j*s, i,j>=0, 1<=h<=3.

Since s>=5, j>=3 is too large. If j=2, then i*r=h, impossible because
0<h<r. Therefore a representation must have j=0 or 1, and its residue
modulo r must be either 0 or s. But the three numbers 2s+1,2s+2,2s+3
have three DISTINCT residues modulo r>=4. They cannot all lie in those
two residue classes. One is absent from Gamma, contradicting (2). QED.

This argument does not even need gcd(r,s)=1. An explicit missing weight
is obtained by choosing h in {1,2,3} with

    (2s+h) mod r not in {0, s mod r}, and w=2s+h.          (6)

Then j_A=2d-w=2k-h is the forced-zero coefficient index. If j_A=1 or 2,
the high rows already force b=0 or c=0. Otherwise (3) provides a nonzero
origin residual after the preceding rows have vanished. Thus the proof
has a concrete certificate in EVERY admissible degree, not a conductor
bound valid only for sufficiently large k.

Examples with genuinely UNBOUNDED degree:

    q=y^d+u*y^(d-4)+v*y^(d-5), d>=7, u*v!=0;
    q=y^d+u*y^(d-4)+v*y^(d-7), d>=9, u*v!=0.

These are not claims merely about the computed d<=8 or d=12 systems.
For the first family, w=11 is missing, so its certificate uses
j_A=2d-11 and origin row y^(2d-10). At d=8 it is
E_6=-58*c^4/(15*b^2) after preceding rows have vanished.
For the second family w=17 is missing; at d=9 it is the b coefficient,
and for d>=10 it supplies the origin row with j_A=2d-17.

The threshold r>=4 is essential to this three-weight argument:
Gamma=<3,4> contains 9,10,11. No exclusion of r=1,2,3 is inferred.

Zero-coefficient boundaries: u=0 or v=0 leave a single active drop
>=4, so the weights of b and c cannot both occur; both zero is the
homogeneous q=y^d control with b=0. Thus the entire closed coefficient
family in (5), including its u/v-zero boundaries, is excluded in the
bc!=0 sector. The statement does NOT remove all one-active-drop
families: drop 1 is not covered, and no numerical sign conjecture is used.

## Controls, cross-lane scope and checkpoint

[W]'s exact checker and hostile controls apply. In particular it
constructs q=y^12+2y^8+3y^5, then solves EVERY high row directly from
the square at a=-1/12 and a=1/20. In both cases b*c!=0 and A_7=0
(weight 17 is absent), and the complete E is nonzero. These are useful
high-row controls, NOT solutions. The theorem never asserts that the
later certificate row must be the first failing row before preceding
origin equations have been imposed.

The active R8 ten-generator/Fitting lane's exact low-axis sections at
d=10..13 and its two-low-coordinate computations are different claims.
This theorem is uniform in d,r,s but explicitly m=0 and bc!=0, and
uses neither their numerical matrices nor their finite-colength claims.
It does not duplicate or finish the active general CI/MR proof.

66 PASS, 0 FAIL, 1.037 s. Exact identities and arithmetic predictions
passed; finite one-drop sign and log-moment scouting was not promoted.
No independent review or repository-wide integration gate was run.

## First gap

The mandatory interval can hold, for example whenever 1 is an active
drop. No argument here excludes every point on such supports. The
m!=0 stratum is untouched by Theorems 2-3. Hence the full bc!=0
squarefree/many-point exclusion, CI_d, MR_d and B16 remain OPEN.
