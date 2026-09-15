# R8 continuation: fifth-power annihilation and the limits of the border module

**AUTHOR PROOF**, computer-assisted symbolic identities, unreviewed.
**COUNTEREXAMPLE** to using only the seven border rows, not the full residual ideal.
The terminal claims b in radical(I_d) and uniform origin support are NOT proved.

Branch: worker/r8-resj-fitting-low-index-gpt-6-astra-pro-20260916.
Base main/max: 4a7add6104d021c2f2f3b0e903f66d15096b56c9.
This publishes the previously uncommitted continuation after GitHub write actions
became available. No main/max write and no independent promotion are made.
The standalone checker was rerun: all default checks PASS, 14.155 seconds.

    TERMINAL CLAIM: for all d>=10, b in radical(I_d), or the stronger
      Supp_B(A_d)={0}; both leading roots and all zero strata.
    ESTABLISHED: corrected original equation and scalar descending pivots;
      the upstream length-ten fiber and explicit relative presentation;
      upstream sharp q_r^3 theorem for 3r>2d, exact axes and plane sections.
    FIRST GAP: arbitrary low-coordinate characters whose first nonzero
      index is r<=floor(3d/5); no q_1^N or b^N certificate is supplied here.
    FALSIFIER: a failed symbolic identity, zero claimed scalar, or a
      retained higher-coordinate monomial in the asserted pure-power row.
    FORBIDDEN: finite fiber implies origin support; assume module free;
      use commutators without the remaining residual seeds; sampled rank
      implies uniform rank; invert a free coordinate without strata.
    CHECK: check_r8_ten_generator_fifth_support.py, symbolic identities
      and independent original-square reconstruction, no Q-Groebner basis.

## 1. Exact object and actual relative presentation

Let w^2=3d, lambda=3/[4(3-2w)], P=4d-2w, k=6-8d, both signs including
split coefficient algebras. Here c=q(0)=mu3, NOT the Route-B jet A_2.
Write

    q=y^d+sum_(i=1)^(d-2) q_i*y^(d-i)+c,
    A=sum_(j=0)^(2d) A_j*y^j,
    A_(2d)=lambda, A_0=-c^2/4, b=A_1,
    mu1=-c*A_2/3, mu0=b*A_2/3,
    E_y=6(A-q^2/4+cq/4-by/6)^2-4yAA'
        -6(cq/4-by/6)^2+byq^2-3mu1*y^2*q+6mu0*y^3.       (1)

Weights: wt(q_i)=i, wt(c)=d. With t=1/y, Theta=t*d/dt,
Q=t^d*q(1/t), L=t^(2d)*A(1/t), the exact mirrored error is

    E=(k+2Theta)L^2-3LQ^2+3c*t^d*LQ-2b*t^(2d-1)*L
      +3Q^4/8-3c*t^d*Q^3/4+3b*t^(2d-1)*Q^2/2
      -3mu1*t^(3d-2)*Q+6mu0*t^(4d-3).                    (2)

Solve L_j successively for 1<=j<=2d-2 using

    delta_j=(2k+4j)lambda-3=3(j-P)/(3-2w).

At j=2d-1 use k*lambda-3/2, and put L_(2d)=-c^2/4.
I_d=(R_(2d),...,R_(4d-4)), R_e=[t^e]E; every other original coefficient
vanishes identically. All descending pivots are nonzero for d>=10:
P-j>=2d+2-2w>0 and the b pivot is 3(w-2d)/(3-2w).
No free coordinate is inverted.

The actual relative presentation is the upstream ten-generator construction,
reproduced here so the input is explicit. Set u=q_(d-3), v=q_(d-2),
B=K[q1,...,q_(d-4)] and

    O=(1,u,v,c,u^2,uv,v^2,uc,vc,u^2c).                    (3)

Successively normalize and reduce the ACTUAL rows of weights
2d,3d-9,3d-8,3d-7,3d-6,3d-5,3d-4 with leading high monomials
c^2,u^3,u^2v,uv^2,v^3,uvc,v^2c. The order is (high weight,v exponent,
u exponent,c exponent). Retain EVERY low-coordinate term. Its positive
low weight makes its high weight smaller, so division terminates.
The seven scalar coefficients are units by the upstream section theorem.

Let T_x[:,j]=coordinates_O NF(x O_j), x=u,v,c, on the FREE B^10.
Seeds S are every column of the three commutators and every NF(R_e).
The finite matrix has all columns

    T_u^a T_v^b T_c^h S, 0<=a,b,h<10.                    (4)

It presents A_d over B exactly. To check finite closure, commute a new
T_v or T_c to its ordered position; errors are ordered prefixes of
commutator columns with B coefficients. Reduce exponents with the
characteristic polynomials on FREE B^10. The span is invariant.
The order ideal O makes the commuting quotient cyclic, and the residual
seeds kill every defining relation; this gives inverse maps to A_d.
This uses neither freeness nor flatness of A_d. Its Fitting ideal is
the ideal of ten-row minors of (4). The checker implements all entries.

## 2. Uniform fifth-power annihilation

**Theorem 1 (AUTHOR PROOF).** For all d>=10 and 3d/5<r<=2d/3,
at both roots, with EVERY later q_i and c unrestricted,

    q_r^5 in I_d+(q_1,...,q_(r-1)).                      (5)

Together with the upstream cubic theorem, triangular annihilation is
therefore established for every r>3d/5. No minimal index is claimed.

### 2.1 All-index quartic-response identity

For the ordinary-degree calculation, absorb c by q -> q-c/2 modulo c^2.
Modulo earlier coordinates set

    U=sum_(i=r)^(d-2) q_i*t^i+(c/2)*t^d,
    V=(P-Theta)^(-1)U, T=(P-Theta)^(-1)(U^2),
    L1=-w V, L2=a T+beta V^2,
    a=-3(w-1)/2, beta=w(2w-3)^2/3.                       (6)

These inverses are coefficientwise scalar operations, not free-variable
localizations. For ordered indices i,j the exact quadratic response is

    M_ij=-[(k+2(i+j))ell_i ell_j-3lambda-3ell_i-3ell_j+9/4]
          /delta_(i+j)
        =a/(P-i-j)+beta/((P-i)(P-j)), ell_i=-w/(P-i).     (7)

Let F3,F4 be the ordinary cubic and quartic parts of (2) with
L=lambda+L1+L2 and source terms zero. For target weight n define

    D=(-3n+8w^2-12w)(3n+16w^2-48w+36),
    alpha=3(-15n+16w^2-36)/D,
    beta0=3(3n^2-56nw^2+114nw-45n+64w^4-160w^3+216w-108)/D,
    gamma=-2w(2w-3)(18n^2-144nw^2+234nw-27n+64w^4+96w^3
                       -864w^2+1080w-324)/(3D),
    h(n,i)=alpha*i+beta0+gamma/(P-i).                    (8)

The exact identity is

    [t^n]F4=sum_i h(n,i) U_i [t^(n-i)]F3.                (9)

Verification valid symbolically in n,w: use Theta V=PV-U and
Theta T=PT-U^2, and at weight n replace T^2,V^2T,V^4 respectively by
2TU^2/(2P-n), (U^2V^2+2UVT)/(3P-n), 4UV^3/(4P-n).
Integration by parts on each U^a V^b T^h gives

    [(Theta U)U^aV^bT^h]_n
     =[(n-(b+h)P)U^(a+1)V^bT^h+b U^(a+2)V^(b-1)T^h
                                      +h U^(a+3)V^bT^(h-1)]_n/(a+1).

All six coefficient differences in
F4-alpha(Theta U)F3-beta0 U F3-gamma V F3 then vanish in Q(w,n).
The checker derives F3,F4 from (2), not a fitted finite-degree table.

### 2.2 Actual row identity, source resonance and boundary

Set n=5r. Since n>3d, ordinary degrees <=3 are absent at weight n.
Since 3r<=2d<4r, L has ordinary degree <=3, and its L1*L3 terms have
weight <=3d<n. Equation (9) cancels ALL quartics in

    F=R_(5r)-sum_(i=r)^(d-2) h(5r,i)q_i R_(5r-i)
                  -(1/2)h(5r,d)c R_(5r-d).              (10)

All used row indices are within [2d,4d-4]. Ordinary degree >=6 is
impossible at weight 5r; degree five has only q_r^5. For 3r<2d,
a c^2 times two other variables has weight >=2d+2r>5r; c^2 times
one variable would require index>d. The mu1 term cannot occur since
5r-(3d-2)<r; mu0 is outside the window. The b terms contribute only
to q_r^5 when 3r=2d-1, whose ALTERED pivot is retained.

Thus F=G_normal*q_r^5 for 3r<=2d-2 and F=G_b*q_r^5 for
3r=2d-1. The exact factorizations gamma_normal and gamma_b in the
checker are obtained from (2) by the one-variable specialization,
AFTER the preceding weight argument has excluded every other monomial.

At 3r=2d it is essential to retain the correction

    F=G0*q_r^5+Kappa*q_r^2*c^2,
    R_(2d)=eta*c^2+C3*q_r^3,
    F-(Kappa/eta)q_r^2 R_(2d)=G_boundary*q_r^5.            (11)

The initially predicted pure (10) FAILED at d12. Formula (11) repairs
it without discarding c!=0. The symbolic boundary oracle substitutes
q=z^3+u z+c with y*d_y=(d/3)z*d_z in (1) and derives the scalar.

### 2.3 Scalar units uniformly at both roots

The denominators in (8)-(9) do not vanish in the asserted band:
P-i>0, 2P-5r>=14d/3-4sqrt(3d)>0, and
15r+16w^2-48w+36=15r+4(2w-3)^2>0; 3P-5r and 4P-5r are larger.
The descending, source and boundary pivots are also nonzero.

After removing explicit nonzero factors from the three scalar
factorizations, the numerator polynomials Hnormal(w,r), Hb(w),
Hboundary(w) are printed in full in the checker. For Hnormal substitute

    r=w^2*(1/5+(2/9)t)/(1+t), w=5+x or w=-5-x,

and multiply by (1+t)^3. All coefficients are positive for the first
sign and negative for the second. The same shifts in Hb have those
signs; the shifts in Hboundary have positive coefficients for BOTH
signs. These finite polynomial identities cover the full closed ratio
interval r/w^2 in [1/5,2/9] and |w|>=5; the top t coefficient also
covers t=infinity. Denominator factors have fixed nonzero signs there.
Hence G_normal, G_b and G_boundary are units at BOTH roots for every
d>=10, including split cases. Division by those scalar units in
(10)-(11) proves (5). QED.

## 3. Fitting consequences

**Corollary 2 (AUTHOR PROOF).** For B'=B/(q_<r), M=A_d/(q_<r),
and a LOW index r<=d-4 in the band of Theorem 1,

    q_r^5 in Ann_(B')(M), q_r^50 in Fitt_0^(B')(M).        (12)

The first follows because M is a unital algebra. The ten kernel
columns q_r^5 e_j have determinant q_r^50. Expressing them in (4)
and using Cauchy-Binet proves the second; no free-module assertion
about M is used. Fitting base change gives equivalently membership
in Fitt_0^B(A_d)+(q_<r). The cubic band similarly gives exponent 30.
Indices that are high rather than low have assertion (5), not an
expression in a base ring that does not contain them.

Consequently any non-origin point of V(I_d) has a nonzero q_i with
i<=floor(3d/5). This does not say that high coordinates vanish when
an earlier coordinate is nonzero and does not prove origin support.

## 4. A decisive control for the seven-row shortcut

**Theorem 3 (COUNTEREXAMPLE / AUTHOR PROOF).** Let J7 consist of
exactly the seven actual border rows in Section 1. For every d>=13,

    q_(d-4)=s, all other q_i=0, c=0                      (13)

is a K[s]-valued solution of J7, but not of I_d for s!=0.

Proof. Put r=d-4>=9. The seven weights are 2r+8 and 3r+3,...,3r+8;
none is divisible by r, so their restrictions vanish by homogeneity.
The omitted actual row R_(3r) equals a nonzero cubic scalar times s^3
by the upstream cubic theorem, since 3r>2d. QED.

The quotient by J7 has the SAME high section and reduction matrices,
and its commuting quotient still has (13). Thus the table and
commutator closure alone cannot prove origin support. Evaluation
at u=v=c=0 kills every commutator seed and its image on this axis,
but does not kill the omitted full row. The checker reconstructs
these assertions from (1) at both roots in its finite regressions.
Also seven equations in d-1 variables have dimension at least d-8.

**FAILED ROUTE: scalar low-coordinate norm.** On FREE B^10,
low multiplication is q_r I_10, determinant q_r^10 and characteristic
polynomial (z-q_r)^10. Cayley-Hamilton is a tautology, not a kernel
certificate. The actual family (13) prevents treating it as one.

**FAILED ROUTE: transfer the special-fiber dual globally.** If C is
the ten-state fiber, B tensor C and (B/m) tensor C have the same
fiber, multiplication and socle data, but different support. The
second has Hom_B(-,B)=0 for a positive-dimensional polynomial B,
whereas the first has rank-ten dual. Correct dual transfer must
retain the actual residual seeds; a global finite-dimensional dual
cannot be inferred from the ten-dimensional special fiber.

## 5. Checks, failures and first gap

**EXACT COMPUTATION.** The extended checker retains ALL later variables
and c at (d,r)=(11,7),(12,8),(13,8),(14,9),(18,11),(18,12),
(16,10),(17,11),(20,13),(24,15),(27,17),(30,19),(36,22), BOTH roots.
The original extended delivery reported 26 successful regressions.
The current default replay checked the first six pairs at both roots,
as well as every symbolic and hostile-control check, in 14.155 seconds.
Finite regressions do not replace the symbolic all-d derivation.

The fourth-power guess FAILED: the upstream exact d10,q6-axis
annihilator is (q6^6), so q6^4 and q6^5 survive. It also prevents
changing the strict 5r>3d to equality. The boundary omission and
repair are in (11). An optional source-stratum scout excludes
q=y^12+a*y^6+1 over Q at both roots by univariate gcd=1; a larger
periodic ansatz has modular unit ideal only, NOT a characteristic-zero
conclusion. No nonzero point of the FULL residual algebra was found.

At 5r<=3d the row combination acquires additional cubic and L1*L3
terms and no longer gives a pure power. The seven-row axis prohibits
filling that gap with fiber/table/commutator information alone.
Arbitrary low-index mixed support remains the first unproved step.
Uniform CI, maximal rank, b-rigidity and B16 are NOT claimed here.

Both roots, every coefficient-zero stratum, c=0/c!=0 are retained.
The d3 exceptional family q=y^3+c,A=-q^2/4 is checked and not
extended to d>=10. The nonflat 66-to-338 length control is checked.
No new descent, coverage, truncation or leading-perfect-power
inference is made; completion, finite-row, near-Keller, extreme-row,
Jacobian-zero, automorphism and Abhyankar controls remain upstream.

Sources: R5 exact miner, R7 high-section theorem, R8 ten-generator
presentation/cubic/axis/two-plane notes; R7 structure Opus review;
R8 CI and maximal-rank notes at their stated author-level scope.
No repository-wide gate or independent review was run by this worker.
Replay: python3 check_r8_ten_generator_fifth_support.py [--extended].
