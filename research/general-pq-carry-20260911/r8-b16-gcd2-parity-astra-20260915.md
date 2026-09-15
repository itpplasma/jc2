# B16 source-open: exact parity factorization of the residual gcd-2 sector

**AUTHOR PROOF**, unreviewed. This is a new structural theorem for the
remaining cyclic support class of the MINIMAL B16 target `b*eta != 0`.
It does **not** exclude that class completely. Both leading roots and every
coefficient-zero stratum inside the stated support class are retained.

Branch: `worker/r7-finite-colength-ci-astra-20260915`.
Checker: `check_r8_b16_gcd2_parity_astra.py`.
Read input: `r7-b16-nb-support-gcd-gpt-5-6-sol-20260915.md` at
`worker/r7-b16-ci-gpt-5-6-sol-20260915@9fd7805`, which proves that any
B16-source point with active-drop gcd two has `m!=0`, odd d, and no odd
active drop. The present note starts exactly from that surviving class.

    TERMINAL CLAIM: exclude every corrected normalized polynomial solution
      with b*eta!=0, hence B!=16 by the minimal Route-B reduction.
    ESTABLISHED: corrected square, mu1=-m eta/3, mu0=b eta/3; exact R5
      descending polynomial construction; support-gcd pruning above.
    NEW RESULT: in the gcd-2 class, after z=y^2 the full square is equivalent
      to two compact factor identities. One polynomial M built only from the
      EVEN part of A and q factors as 8 z^2 O J1 with degrees n and n-1.
    FIRST GAP: exclude this exact factorization for arbitrary complex data,
      or use it to force a contradiction with the high-row reconstruction.
    FALSIFIER: failure of either polynomial syzygy below, or a full source
      solution violating the degree statements.
    FORBIDDEN: call the factorization a contradiction by itself; divide by a
      root of E,O,J; assume real roots; confuse eta with miner c=m.

## 1. Parity forced by support gcd two

Let a full corrected normalized solution lie on the principal open

    b*eta != 0,

where

    m=q(0), b=A'(0), eta=[y^2]A.

In the surviving support-gcd-two class, the prior support theorem gives

    m!=0,       d odd,       every active drop of q is even.             (1)

Write

    d=2n+1,       z=y^2.

Because `d-(even drop)` is odd and q'(0)=0,

    q(y)=m+y R(z),       R(0)=0,       deg R=n,              (2)

with R monic. Decompose

    A(y)=E(z)+y O(z).                                        (3)

The exact descending construction is weighted homogeneous in the active
even drop variables and m, whose weight d is odd. For an odd exponent j>d,
`[y^j]A` has odd weight `2d-j<d`; no monomial in even drop weights and m can
have that weight. Hence those coefficients vanish and

    deg O <= n.                                               (4)

At j=d the weight is exactly d. The only possible monomial is a scalar
multiple of m. On the q_i=0 axis, R5 Section 8 gives

    [y^d]A = g_d m,
    g_d=-1/(2(3 theta-2)),       theta^2=d/3.                 (5)

For d>=5 this is nonzero at both theta signs, so

    deg O=n.                                                   (6)

Also `deg E=d`, from the nonzero leading coefficient lambda of A.

This degree drop of the odd part is an ACTUAL consequence of the full high
construction. It is not an assumed parity of A.

## 2. Even/odd form of the original corrected square

Use prime for d/dz. Substitute (2)-(3),

    mu1=-m eta/3,      mu0=b eta/3,

into the ORIGINAL square and write

    E_square(y)=EV(z)+y OD(z).

Direct expansion gives

    8 EV =
      24 b m R z -16 b O z +48 E^2 -64 z E E'
      -24 z E R^2 +8 eta m^2 z -3m^4 -24m O R z
      +16O^2 -64 z^2 O O' +3 z^2 R^4,                       (7)

and

    4 OD =
      -8bE+8b eta z+6bm^2+6bR^2z-12EmR+32EO
      -32zEO'-32zE'O+4eta mRz-3m^3R+3mR^3z-12OR^2z.        (8)

A full solution is exactly EV=OD=0. No division by m,b,eta or a polynomial
factor was made.

## 3. Four compact polynomials and two exact syzygies

Define

    K=-6E+8zE'+3zR^2,                                        (9)

    L=3mzR^3+6bzR^2+4eta mzR-3m^3R+8b eta z+6bm^2,          (10)

    M=48E^2-64zEE'-24zER^2+3z^2R^4
        +24bmzR+8eta m^2 z-3m^4,                            (11)

    J=-2O+8zO'+3mR+2b.                                      (12)

The original square has the following polynomial recombinations:

    L-4KO-4EJ = 4 OD,                                       (13)
    M-8zOJ    = 8 EV.                                       (14)

These are identities in the free jet symbols E,O,R,E',O'; the checker derives
EV,OD independently from the square and expands both sides to zero.
Therefore EVERY full solution in this parity class satisfies

    L-4KO = 4EJ,                                             (15)
    M = 8z O J.                                              (16)

Equation (16) is the key new factorization. The polynomial M contains no O
or O': it is constructed entirely from the even part E, the monic R, and the
three source scalars m,b,eta. Nevertheless the full equation forces it to
split through the odd part O and its first-order transform J.

For reference, eliminating O' between (7)-(8) gives the equivalent quadratic
constraint

    8zK O^2 -2zL O + E M =0.                                (17)

Its discriminant has the exact polynomial square relation modulo (17):

    (-2zL)^2-4(8zK)(EM)
      = [-2z(L-8KO)]^2 -32zK(8zKO^2-2zLO+EM).              (18)

Thus the parity sector also carries a denominator-free square test; (15)-(16)
are the more informative factor form.

## 4. Exact degrees of the two factors

The initial conditions give

    O(0)=b,       R(0)=0,

hence J(0)=0. Write

    J=z J1.                                                  (19)

By (5), the leading coefficient of O is g_d m. The leading coefficient of J
is

    m((4d-6)g_d+3)
      = -3m (theta-1)(2theta-1)/(3theta-2).                  (20)

For every integer d>=5 and both roots `theta=+-sqrt(d/3)`, none of the three
linear factors in (20) vanishes. Consequently

    deg J=n,       deg J1=n-1.                               (21)

Combining (6), (16), and (19) gives the exact statement

    M = 8 z^2 O J1,
    deg O=n,       deg J1=n-1,       deg M=d=2n+1.           (22)

In particular the apparently degree-2d expression (11) suffers an enforced
high-degree collapse and its quotient `M/(8z^2)` has a prescribed factor of
degree n and a complementary factor of degree n-1 over the ACTUAL coefficient
field. This is much stronger than the support-gcd congruence alone.

Another useful rearrangement is

    M+8EK = 3z^2R^4+24bmzR+8eta m^2z-3m^4,                 (23)

so (22) is an explicit Padé/divisor constraint between the even high
reconstruction E and the lower-degree monic R.

## 5. What this proves and what it does not

The theorem reduces the only gcd-2 B16 source sector to the existence of
polynomials

    R (monic degree n, R(0)=0),
    E (degree 2n+1, E(0)=-m^2/4),
    O (degree n, O(0)=b)

obeying (15)-(16), the prescribed leading coefficients, and the remaining
normalization. It provides two immediate continuation routes:

1. show the degree split (22) is incompatible with the high-row E,R
   reconstruction; or
2. use roots of O and J1 in (23) to obtain a divisor/ramification budget
   contradicting b*eta!=0.

No such terminal contradiction is claimed here. Over C an arbitrary scalar
is a square, so (18) alone is not an exclusion. Likewise factorization of M
is not finite-colength.

The gcd-1 support class, including the entire m=0 source-open, is untouched
by this theorem.

## 6. Checker and controls

`check_r8_b16_gcd2_parity_astra.py` builds the pair algebra
`C[z] + y C[z]` with y^2=z, differentiates A and q, and reconstructs the
corrected square from its definition. It verifies (7)-(8), both syzygies
(13)-(14), the quadratic/discriminant syzygies, origin guards, and the closed
leading scalar (20). A private replay of the symbolic identities returned
zero identically; there is no finite-d extrapolation in the proof.

No polynomial factor is divided out, so repeated roots and every O/J zero
stratum remain. The result uses only the already isolated gcd-two sector;
it does not discard the gcd-one source class. Both leading roots enter only
through the nonvanishing scalar (20). No real ordering, positivity of free
coefficients, Groebner basis, or chart/descent inference is used.

## First gap

Exclude the factor system (15)-(22) over C for every n>=2, or derive from it
a contradiction with the high-row reconstruction of E from R. If that is
done, the minimal B16 target is reduced to support gcd one only. The full
source-open exclusion, B16 and JC2 remain OPEN.