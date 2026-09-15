# R7-5: explicit common-coefficient systems and a uniform composition gauge

15 September 2026. GPT-6 Astra Pro. **AUTHOR PROOF at the reviewed H5
embedding; family emptiness OPEN.** Read with
r7-h10-normalized-families-gpt-6-astra-pro-20260915.md (N), and the R6
review cited there. The three degree families are never reduced to two.
All fields have characteristic zero. No computation below is an all-degree
emptiness proof, and no generic-rank hypothesis is imposed.

## 1. The coefficient system, with no unspecified projection

Choose family A, B or C of N(3), and its integer m,n. Write s=m+n and

    E=3s-2, I=6s+1, q_hl=max(0,ceil(l/2)),
    v_hl=max(0,3l-3h), D_hl=6h+2l-q_hl-v_hl,
    B_hl=3h-3l+v_hl.                                    (1)

For each h in {m,n}, EVERY -3h<=l<=6h and 0<=r<=D_hl, take a_hlr.
Here B_hl is an integer offset, not the infinity polynomial.
All D_hl and B_hl are nonnegative. Define binomial(N,j)=0 unless
0<=j<=N, for every nonnegative integer N below. With k=6h-l, set

    K_hl=(-1)^k sum_(a+d=k) binomial(6h,a) binomial(3h,d) 4^d;
    H_hl=(-beta)^k binomial(5h,k)                    [B,C];
    H_hl=(-beta)^k sum_(a+d=k) binomial(4h,a) binomial(h,d)b^d [A]. (2)

The H values are needed only for h<=l<=6h. These are exactly the
coefficients of K_1(z)^h and H(z)^h, not samples of either face.
Fix

    a_(h,l,D_hl)=K_hl for every l;
    a_(h,l,0)=H_hl for l>=h.                             (3)

For l=6h the two equations coincide with a=1. For l=-3h only the first
applies. These are the only D=0 rows. All intermediate a, including
zeros, are retained as variables. In particular the top-deficit sequence
is D_(h,6h-k)=floor(3k/2) for 0<=k<=5h: it begins 1,3,4,6, not 1,2.
The review's last escalation hint must use D=3 at l=6h-2.

The actual descended polynomials are specified by

    P_hl(u)=u^q_hl (u-1)^v_hl sum_r a_hlr (u-1)^r,
    Q_h(u,t)=sum_l P_hl(u)t^l,
    F(x,y)=Q_m(x*y^2,1/y), G(x,y)=Q_n(x*y^2,1/y).        (4)

Every exponent of x,y is nonnegative: a monomial u^i t^l has
j=2i-l>=0. This is an actual polynomial pair, not a pair of germs.
Let f_h=delta^(3h)Q_h(1+delta,z/delta^3), and
B_h=epsilon^(6h)Q_h(1/epsilon,epsilon^2 z). Their ENTIRE arrays are

    f_hlk=sum_r a_hlr binomial(q_hl,k-B_hl-r),
    b_hlk=sum_r a_hlr (-1)^(k-D_hl+r)
                          binomial(v_hl+r,k-D_hl+r).     (5)

The symbols f_hlk and b_hlk denote coefficients of delta^k z^l and
epsilon^k z^l. Their respective k-ranges are 0..12h and 0..15h;
out-of-range entries vanish. No independent endpoint variables occur.

For L=-3s,...,6s-2 define the EXPLICIT bilinear polynomials

    T_(r,L)=sum_(i+j=L+1, a+d=r)
        [i(d-3n)+j(3m-a)] f_(m,i,a) f_(n,j,d),
    U_(r,L)=sum_(i+j=L+1, a+d=r)
        [i(d-6n)+j(6m-a)] b_(m,i,a) b_(n,j,d).            (6)

Every summation index is bounded by (1),(5); in particular all negative
spectral exponents are kept. The requested finite system is (2)--(6),

    T_(r,L)=kappa*[r=E,L=0], 0<=r<=E;
    U_(r,L)=-kappa*[r=I,L=0], 0<=r<=I;
    w*beta*kappa=1;
    2b^2-5b+5=0 in family A only.                        (7)

Brackets denote the integer indicator, not an omitted generic equation.
One may eliminate the two face-fixed entries per row before generating
(6). No other coefficient or root is divided by. The source signs in (7)
are opposite, as required by the direct plane Jacobian.

**Theorem 3 (AUTHOR PROOF, equivalent specification).** At the H5 scope,
(7) is equivalent to a normalized marked Keller pair on the specified
family with beta*kappa!=0. Conversely every such pair has these same
coefficient arrays. Proof: R6 Theorem 1 proves the bijection (4),(5).
Direct differentiation of its two operators gives (6); R6 Theorem 3
proves that the two first-source windows impose the WHOLE Jacobian.
N Lemmas 1--2 prove the normalization and label restrictions, with both
quadratic roots retained. R6's support cancellation proves all rows
outside the displayed L-range vanish identically, not just at solutions.
Thus there is no missing negative row, tail, or opposite-face condition.
QED. This theorem is an equivalence, not an inconsistency theorem.

An independent polynomial-coordinate oracle for (6),(7) is

    R_L(u)=sum_(i+j=L+1) [i P_mi P_nj' - j P_mi' P_nj],
    R_L(u)=kappa*[L=0].                                 (8)

Indeed J_(u,t)(x,y)=-1. Formula (8) checks both source signs without
using a jet-transfer matrix. All u coefficients, not just selected
samples, belong to this alternative specification.

## 2. A proved gauge, and a kernel a determinant must not overlook

**Lemma 4 (AUTHOR PROOF, every zero stratum).** Put q=floor((n-1)/m).
The target transformations

    G -> G+sum_(j=0)^q lambda_j F^j                       (9)

preserve ALL marks, both endpoint initial forms, both complete source
operators and kappa. Each orbit has a unique representative satisfying

    [x^(18jm)y^(30jm)]G=0, j=0,...,q.                    (10)

Proof. F^j has support in P_(jm), strictly inside both outer faces of
P_n. Its normalized finite and infinity series have factors
respectively delta^(3(n-jm)) and epsilon^(6(n-jm)), of positive order.
Thus (9) changes neither face nor finite H^n. Also {F,F^j}=0.
The unique highest-total-degree monomial of F is x^(18m)y^(30m),
with coefficient one, so that of F^j is its j-th power. Descending j
in (10) gives a unit-triangular system in lambda_j. Finally j=0 fixes
the constant, whether or not F(0,0) vanishes. No variable pivot occurs.
This also proves that the q+1 linear gauge equations are independent
on the face-constrained G-space. They can be eliminated with constant
rational pivots in (4), without making any F stratum generic. QED.

Consequently the UNGAUGED linear G-to-Jacobian matrix has at least q+1
kernel vectors for every F. Its arbitrary square determinant is not a
source-obstruction certificate. The gauge removes these known vectors;
no assertion about all further rank strata is made.

For fixed H,c, the coefficient count per size is N_h=(69h^2-13h)/2
(R6 Theorem 2). After c=1, add beta,kappa,w and in A also b; eliminate
(10). The three calibrations therefore have the following unknown counts:

    family   (m,n)    E    I    known gauge dimension   remaining unknowns
      C      (2,5)   19   43             3                    955
      A      (2,7)   25   55             4                   1770
      B      (3,7)   28   61             3                   1936

These include beta,kappa,w (and b in A), not just the remaining a's.
There is still the quadratic label equation in A and the saturation row
in every family. Counts are not a rank or emptiness argument.

Uniform source endpoints are (15m-5,30m-5) in A,
((21m-7)/2,21m-2) in B, and (12m-5,24m-5) in C.

## 3. The actual missing determinant

With the faces fixed, and (10) imposed or appended, the system is affine
linear in the remaining G coefficients g and in kappa. It has the form

    M(F,beta,b) g = kappa*e - v(F,beta,b).                (11)

Here M and v are given by (5),(6); e contains the two signed source
slots. Gauge rows have zero entry in e. For any proposed nonzero pivot
minor Delta, adjugate elimination leaves source-sensitive compatibility
rows. Delta=0 is a separate stratum, never permission to omit that F.
A proof must exclude the source vector in (11), with saturation, on
ALL strata and uniformly in m. The determinant of (5) merely identifies
two bases of a single coefficient space and does not do this.

No function of (m,n) alone with the required nonvanishing obstruction
property has been derived here. In particular the unit-triangular gauge
is not advertised as such a determinant. The accompanying polynomial
control shows that even both growing homogeneous prefixes plus a nonzero
source scalar and every face remain compatible.

## First gap

Prove the saturated system (7),(10) empty for each family, uniformly in
m, or give an all-stratum source-cokernel certificate for (11). Its
entries depend on the uneliminated coefficients of F. No exceptional
family, smallest calibration, or general atlas corner is excluded here.

## Controls and controller request

Run check_r7_h10_common_coefficients_gpt_6_astra_pro.py. The recorded run
has 1941 exact checks in 15.006 s; no rational Groebner basis or full large
system is computed. P2 checks the binomial arrays by direct expansions;
P3 independently differentiates actual plane polynomials; P4 checks the
gauge determinant without using the row-transfer construction. The
symbolic proofs above, not those finite tests, give the universal scope.

CONTROLLER CAS REQUEST: instantiate (7),(10), retaining BOTH b roots in
A and saturation, for (2,5),(2,7),(3,7). The indexed binomial formulas
remove ambiguity in the rebuilt systems. Keep rank-drop strata if using
linear-G elimination; no generic minor or bounded top strip suffices.
Use the complete source windows (or the proved shortened version in the
separate R7 corner-window note), not independent formal endpoint lifts.
No controller computation is asserted complete here.
