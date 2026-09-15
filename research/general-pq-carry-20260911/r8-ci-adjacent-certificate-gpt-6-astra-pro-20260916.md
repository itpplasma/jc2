# R8 CI: marked cubic inversion gives polynomial boundary certificates

**Hypotheses and scope.** Characteristic zero; d=3h+2 with integer h>=2;
the exact corrected normalized R5 GGV rows; BOTH leading roots and EVERY
coefficient-zero stratum. Let R=K[q_1,...,q_(d-2),c], wt(q_i)=i, wt(c)=d,
and J_d=(R_(2d),...,R_(3d-2)). Theorems 1-2 are **AUTHOR PROOF**, unreviewed.
They give actual polynomial ideal certificates and a complete-intersection
SUBIDEAL over a smaller polynomial base. Full CI_d and B16 remain OPEN.

Branch: worker/r8-ci-regular-sequence-gpt-6-astra-pro-20260916.
Input checkpoint: 771274ecff1909d9999f7f889e508128493959ce.
Main read: 4a7add6104d021c2f2f3b0e903f66d15096b56c9.

    TERMINAL CLAIM: CI_d, every d>=4, both roots and all strata.
    ESTABLISHED: R5 Sections 1-3,8; cubic-resolvent Theorem 3 (K_h unit);
      half-band sections Theorem 2 (source-resonant quartic unit).
    FIRST GAP: non-origin support of the remaining polynomial base.
    FALSIFIER: a failed polynomial cofactor, missing c/higher mode,
      or a division by a free coordinate concealed in the construction.
    FORBIDDEN: an identity after u inversion is a polynomial certificate;
      a CI subideal is the whole prefix; relative freeness is Artinianity.
    CHECK: check_r8_ci_adjacent_certificate.py; original-square builder,
      complete cofactors and homogeneous lifts; 58-second cap.

## 1. Exact cubic rows and the last source-resonant row

Put r=2h+1, m=h-1, u=q_r, w=v_1=q_(r+1), v_j=q_(r+j), 1<=j<=m.
Let pi set ONLY q_i=0 for i<r, retaining ALL v_j and c. All polynomials
until Section 3 are in this section ring K[u,v_1,...,v_m,c]. Write

    G_j=pi(R_(3r+j)), 2<=j<=h, F=pi(R_(4r)).               (1)

They are ACTUAL prefix rows: 3r+2>2d, 3r+h=7h+3, 4r=8h+4<=3d-2.
The exact support calculation in the cubic-resolvent note gives

    G_j=beta_j*u^2*v_j+tail_j, 2<=j<h,
    beta_j=3N_(r,r,r+j),                                  (2)

where tail_j consists of q cubics with positive-index sum j, using
only v_i with i<j. At j=h there is no v_h: it would be q_(d-1), the
marked coefficient that is zero in the normalized system. G_h is still
an actual equation. There is no c term in any G_j. Indeed c^2 has weight
6h+4, below this window, c*q has weight at most6h+2, while c*q*q has
weight at least7h+4>3r+h. Four q factors have weight at least8h+4.

Use the scalar A_0=A_1=1, A_j of cubic-resolvent equations (8)-(9), so

    K_h=G_h(1,A_1,...,A_(h-1)) != 0.                       (3)

That note proves the nonvanishing at BOTH roots for EVERY h; it is not
an assumption inferred from the checker's finite cases. Each beta_j is
also a proved scalar unit. Scalars in (3) define the recursive comparison;
we do not set free coordinates u,w to1 in a global argument.

The pure-u quartic coefficient Gamma=[u^4]F is the SOURCE-RESONANT unit
of half-band sections Theorem 2: 3r=2d-1. The modified b pivot AND b's
contribution to this row were included in that theorem. Every other
monomial of F has one of the following exact types:

    c^0 * q-monomial of ordinary degree3, positive-index sum r;
    c^1 * q-monomial of ordinary degree2, positive-index sum h. (4)

Here the positive-index sum counts j for each v_j factor, with u index0.
To prove (4), a q-monomial with p factors has weight pr+j; after one c
factor the weight is d+pr+j. At weight4r, four q factors force j=0 and
hence u^4; five factors exceed the weight. Two q factors, or c plus one
q, cannot reach4r with available indices <=d-2. The smallest c^2*q
weight is 2d+r=4r+1, and c^3 is larger. The remaining possibilities
are exactly (4). These are support facts about the complete actual row,
including its source terms, not a discarded-row approximation.

## 2. A polynomial telescope; no inversion of u

**Theorem 1.** There are explicit naturally homogeneous polynomial
cofactors using ONLY the rows (1) such that

    u^(2h+3) = sum_(j=2)^h C_j*G_j + C_F*F.               (5)

Consequently q_(2h+1)^(2h+3) belongs to
J_(3h+2)+(q_1,...,q_(2h)), with every higher q coordinate and c retained.
The exponent is a certified bound, not a claim of minimality.

Here is a complete cofactor algorithm, including its division audit.
For 1<=i<=m define

    B_i=u^(i-1)*v_i, b_i=A_i*w^i, T_i=B_i-b_i.

T_1=0, with the zero cofactor vector. Inductively construct a vector
D_j supported on G_2,...,G_j whose value is u*T_j. At j>=2 begin with
u^(j-2)*G_j. A tail monomial of G_j has k positive indices
(i_1,...,i_k), with sum j, and u-power3-k. Thus after multiplication
by u^(j-2) it is a scalar multiple of u*prod B_(i_l). Use the identity

    prod_(l=1)^k B_(i_l)-prod_(l=1)^k b_(i_l)
      =sum_(l=1)^k T_(i_l)*prod_(t<l)B_(i_t)*prod_(t>l)b_(i_t). (6)

Every positive index in the tail is <j. Multiply (6) by u and replace
u*T_i by the previously constructed cofactor vector D_i. After all tail
differences have been subtracted, the remaining value is

    beta_j*u*B_j + u*w^j*tail_j(1,A_1,...,A_(j-1))
      =beta_j*u*(B_j-A_j*w^j).

The equality is precisely the defining scalar recurrence for A_j.
Divide the cofactor vector by the scalar beta_j. This constructs D_j.
All u exponents are nonnegative; no u division has occurred.

Next multiply the missing-index equation G_h by u^(h-2), and apply (6)
to all its monomials. The remainder is K_h*u*w^h. Division by K_h gives
a polynomial cofactor vector D_w with value u*w^h. This construction
also covers h=2, when the D_j list is empty and only G_2 is used.

Finally put L=r-2=2h-1 and begin with u^L*F. For any tail monomial in
(4), write its ordinary q-degree as p, c-exponent as epsilon and
positive-index sum as j. After multiplication its form is

    a*c^epsilon*u^E*prod B_(i_l), E=L+p-j.

The two cases are (p,epsilon,j)=(3,0,r) or (2,1,h), so E>=1 and j>=h.
Subtract a*c^epsilon*u^(E-1) times the cofactor telescope (6). Its value
removes the difference from the constant product, leaving

    a*c^epsilon*u^E*(prod A_(i_l))*w^j.

This is cancelled by a*c^epsilon*u^(E-1)*(prod A_(i_l))*w^(j-h)*D_w.
After every tail is cancelled, the remaining value is Gamma*u^(L+4).
Divide by the proved scalar unit Gamma. Since L+4=r+2=2h+3, this is (5).
Every operation preserves natural weight r(r+2), and every inverse is
one of beta_j,K_h,Gamma in the coefficient field. QED.

This is stronger than the implication obtained by working on u!=0:
(5) is valid on u=0, w=0, c=0 and all other coordinate-zero strata.
The normalized scalar recursion was used only to choose the cofactor
constants; it never replaced the polynomial ideal by its localization.

## 3. Lift to a smaller-base complete intersection of actual polynomials

Embed the cofactors of (5) in the FULL ring R and form F_h by replacing
each section row in (5) by its actual R_e. Then

    F_h in J_d, pi(F_h)=u^N, N=2h+3,
    F_h-u^N in (q_1,...,q_(r-1)), wt(F_h)=rN.              (7)

Let n=d-2=3h and B'=K[q_1,...,q_(r-1)]. Consider

    P'_d=(R_(2d), R_(3(r+1)),...,R_(3n), F_h) subset J_d. (8)

**Theorem 2.** After dividing the raw rows in (8) by their scalar
pure-power coefficients, the generators form a monic Groebner basis
over B' under an explicit order, with

    in(P'_d)=(c^2,q_(r+1)^3,...,q_n^3,u^N).               (9)

They form a regular sequence, and R/P'_d is FREE over B', basis

    u^i*c^epsilon*prod_(j=1)^(h-1)v_j^alpha_j,
      0<=i<N, 0<=epsilon<2, 0<=alpha_j<3,

of rank 2(2h+3)*3^(h-1). No full CI_d hypothesis is used.

Proof. Put M=3d^2+1 and C=(N+4)(M+d^2)+1. Give every low q_i weight0;
give each other variable of natural index s weight Cs-M-s^2, where c
has index d. Refine by a monomial order. These high weights are positive.
In R_(2d) the only high-only terms are c^2 and u^2*v_1. The omega-weight
difference favoring c^2 is M+2r^2+(r+1)^2-2d^2>0. Its coefficient eta
is the reviewed unit. Low-factor terms have high natural weight at
most2d-1 and lose since C>2(M+d^2).

For R_(3s), r<s<=n, a high-only term has at least three factors because
3s>2d. For three indices summing to3s, their squares sum to at least
3s^2 with equality only for q_s^3. Four or more factors lose because
M>3s^2. Every low-factor term loses since C>3(M+s^2). Thus the leading
term is the scalar-unit q_s^3, just as in the earlier free-cover theorem.
Finally (7) makes every monomial of F_h except u^N have high natural
weight at most rN-1, so it loses since C>N(M+r^2).

The leading monomials are monic and pairwise coprime. Their S-polynomials
have the product-criterion standard representations over the whole
coefficient ring B', using no polynomial inverses. Hence division is
confluent and gives exactly the free basis above. For any initial
segment, a normal nonzero polynomial times the next generator has a
leading monomial not divisible by any earlier leading power. It cannot
vanish in that quotient. This proves regularity directly. QED.

The relative Hilbert numerator is

    (1+t^r+...+t^((N-1)r))*(1+t^d)*
       prod_(s=r+1)^n(1+t^s+t^(2s)),

over denominator prod_(i=1)^(r-1)(1-t^i). The basis has a perfect
top-coefficient pairing over B' by the earlier free-cover Theorem 2:
its proof needs only this rectangular basis and strict weight-decrease
of the monic rewrites. F_h is a polynomial COMBINATION, not a unit row
replacement. Any subsequent presentation of R/J_d must still impose
all original rows not already among the selected raw rows in (8).

## 4. Checks, controls and first gap

`python3 check_r8_ci_adjacent_certificate.py`: 30 PASS, zero failures,
3.095 seconds in the first complete run, 58-second cap. All section
cofactor identities use ALL higher coordinates and c at d=8,11,...,32,
both roots. The actual homogeneous lift is checked with all coordinates
at d=8, and all high coordinates plus q_1 at d=11,14. Full original-square
construction is also replayed at d=4,5,6. Finite-field checks are
regressions for the coefficient circuits; the all-degree nonvanishing
and polynomial identities are proved in the cited note and above.

The first implementation accessed an absent scalar dictionary entry
for a factor of exponent zero. Skipping zero exponents repaired that
implementation error. No mathematical prediction or identity changed.
No rational Groebner search, independent referee, or repository-wide
gate is claimed. The inherited full d=4 length90/top20 remains unchanged.

Controls: u*w^h=0 alone does not imply u=0; the source-corrected F row
is essential and is used explicitly. Every higher coordinate and c is
retained; K_h nonzero is a scalar theorem, not a claim that complex free
variables are positive. The marked v_h stays absent. The d=3 genuine
family is outside the scope and is retained by the sibling checkers.
The completion, finite-row, near-Keller, extreme-row, Abhyankar,
triangular and composition controls retain their upstream dictionary
scope: no descent, coverage or perfect-power inference is introduced.

First gap: B' still has 2h independent coordinates. The remaining actual
rows are not proved to remove its non-origin support. Freeness over B'
is not finite colength over K. Full CI_d, B16 and JC2 remain unproved.
