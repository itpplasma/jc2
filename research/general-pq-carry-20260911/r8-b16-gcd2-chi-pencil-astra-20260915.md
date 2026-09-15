# B16 source-open: elimination of m^2 from the gcd-2 parity system

**AUTHOR PROOF**, unreviewed. Continuation of
`r8-b16-gcd2-parity-astra-20260915.md`. The theorem removes the source
constant `m` from the remaining cyclic-support equations and produces exact
parameter-free polynomial constraints. It does not yet exclude all solutions.

Branch: `worker/r7-finite-colength-ci-astra-20260915`.
Checker: `check_r8_b16_gcd2_pencil_astra.py`.

    TERMINAL CLAIM: exclude every full corrected source-open solution
      b*eta!=0, hence B!=16 by the minimal Route-B theorem.
    ESTABLISHED: in the gcd-2 sector m!=0, d=2n+1, q=m+yR(z),
      A=E(z)+yO(z), and the exact parity identities of the preceding note.
    NEW RESULT: after extracting parity weights, both full equations are
      AFFINE in chi=m^2. Eliminating chi gives a parameter-free determinant
      identity and two constant-ratio/Wronskian constraints.
    FIRST GAP: prove those m-free constraints incompatible with the actual
      high-row reconstruction, or exploit their divisor structure.
    FALSIFIER: a monomial involving m in E or more than one power of m in O,
      or failure of the exact affine decompositions below.
    FORBIDDEN: divide by the polynomial A1 or N1 globally; treat the
      determinant condition as sufficient; discard their zero strata.

## 1. Exact m-parity of the reconstructed A

Retain the notation of the preceding note:

    d=2n+1, z=y^2,
    q=m+yR(z),        A=E(z)+yO(z).                         (1)

All active drop weights are even, while `wt(m)=d` is odd. The exact R5
reconstruction is weighted homogeneous. Therefore every even coefficient
`[y^(2k)]A`, except the prescribed constant, contains NO m: its target
weight is even and strictly below `2d`, whereas the least positive even
power of m has weight `2d`. Every odd coefficient of A has EXACTLY one
factor m: its odd target weight is below `2d`, so one m is possible and
three are impossible.

Consequently there exist polynomials P,S, depending only on the even-drop
coefficients and the chosen leading root, such that

    E=P-m^2/4,       O=m S,                                 (2)

with

    P(0)=0,       S(0)=beta:=b/m.                           (3)

Likewise eta=[y^2]A is m-independent. This is an equality in the exact
coefficient ring; no value of m has been normalized.

## 2. m-free building blocks

Put `chi=m^2` and define

    K0=-6P+8zP'+3zR^2,                                      (4)
    J0=-2S+8zS'+3R+2beta,                                   (5)

    L0=3zR^3+6beta zR^2+4eta zR+8beta eta z,                (6)
    L1=-3R+6beta,                                           (7)

    M0=48P^2-64zPP'-24zPR^2+3z^2R^4,                       (8)
    M1=-24P+16zP'+6zR^2+24beta zR+8eta z.                  (9)

The four parity polynomials K,L,M,J of the previous checkpoint become
EXACTLY

    K = K0 + (3/2) chi,
    J = m J0,
    L = m(L0+chi L1),
    M = M0+chi M1.                                         (10)

The apparent `m^4` terms of M cancel: `48(-m^2/4)^2` cancels the explicit
`-3m^4`. This cancellation is structural and is why the source parameter
enters linearly.

## 3. Two affine pencils

Recall the full parity equations

    L-4KO-4EJ=0,
    M-8zOJ=0.                                               (11)

After (2),(10) and division only by the already nonzero scalar m in the
FIRST equation, they are

    A0 + chi A1 =0,                                        (12)
    M0 + chi N1 =0,                                        (13)

where

    A0=L0-4K0 S-4P J0,                                     (14)
    A1=L1-6S+J0
       =8(zS'-S+beta),                                     (15)

    N1=M1-8zS J0.                                          (16)

No polynomial coordinate is divided out. Equation (15) is particularly
useful: if

    S=beta+s1 z+...+sn z^n,

then

    A1=8 sum_(k=2)^n (k-1) s_k z^k.                        (17)

The exact leading coefficient from the prior parity note is `s_n=g_d!=0`.
For n>=2 (equivalently d>=5),

    A1 !=0,       deg A1=n,       z^2 | A1.                (18)

Thus a full gcd-2 source point forces the m-free polynomial A0 to be the
CONSTANT scalar multiple

    A0 = -chi A1.                                          (19)

This is much stronger than pointwise vanishing of a resultant: the quotient
has no z-dependence.

## 4. Eliminate chi without division

Equations (12)-(13) imply the polynomial identity

    D := A0 N1 - M0 A1 =0.                                 (20)

This contains no m. It is a necessary condition on the even-drop data alone.
It is valid also on every zero locus of A1 or N1 because it was obtained by
cross multiplication, not by forming a rational quotient.

Since chi is a constant, differentiating (12)-(13) gives the two Wronskian
conditions

    A0' A1 - A0 A1' =0,                                    (21)
    M0' N1 - M0 N1' =0.                                    (22)

Again these are polynomial identities and retain common zeros. Conversely,
(20)-(22) are not claimed sufficient: they forget the common value
`chi=m^2` and the remaining normalization.

A useful geometric reading is that the polynomial maps

    z -> [A0(z):A1(z)],       z -> [M0(z):N1(z)]            (23)

must both be constant, with the SAME affine value `-chi`. Thus the cyclic
B16 source sector has been reduced to a simultaneous rank-one condition on
two explicit m-free polynomial pencils.

## 5. Degree/weight information

The high reconstruction gives

    deg R=n,       deg P=2n+1,       deg S=n.               (24)

The leading scalar of S is nonzero at both roots, so (18) is unconditional
inside this sector. Every coefficient of P,S,R,beta,eta is a weighted
homogeneous polynomial in the HALF-drop variables. Therefore (20)-(22) may
be attacked entirely in that smaller graded ring; the awkward source
parameter m is gone.

This also explains the single-drop-2 specialization. There the half-drop
ring has one variable, hence every coefficient of (20) is a scalar multiple
of one monomial. Any one nonzero coefficient of D excludes the whole family,
including arbitrary nonzero amplitude. A separate all-d proof of such a
coefficient has not yet been supplied here.

## 6. Verification and controls

`check_r8_b16_gcd2_pencil_astra.py` starts from symbolic P,S,R and verifies
(10), both pencils, the determinant elimination, Wronskian implications and
the exact Euler simplification (15). A private independent SymPy replay gave
zero for every symbolic difference. The proof of (2) is the all-degree
weight-parity argument in Section 1, not a finite computation.

The legal scalar division by m occurs only because the prior support theorem
proves `m!=0` throughout the gcd-2 B16 source sector. No division by eta,b,
A1,N1 or a polynomial root is used. Both leading roots enter only through
the already proved nonzero top coefficient of S. Repeated roots and every
coefficient-zero stratum in the half-drop variables remain.

## First gap

Prove that the ACTUAL high-row reconstruction cannot make both polynomial
pencils (12)-(13) constant with a common nonzero `chi`, for arbitrary
half-drop support. The sharp first test is the one-active-half-drop family;
the general target is the parameter-free determinant (20). Until this is
closed, the gcd-2 source sector, the gcd-1 sector, B16 and JC2 remain OPEN.