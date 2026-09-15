# R8-4 continuation: complementary factor and a coprime Mason identity

**Scope.** Over C, full corrected normalized GGV, m=mu3=0, d>=4,
q monic with q(0)=q'(0)=0, deg A=2d, b=A'(0)!=0,
c=[y^2]A!=0, both leading roots. New statements are **AUTHOR PROOF,
unreviewed** and retain every root multiplicity. The terminal bc!=0 theorem
remains OPEN.

Branch: `worker/r8-bc-many-point-gpt-6-astra-pro-20260916`.
Preceding handoff: `r8-bc-rational-map-to-residual-lanes-20260916.md`.

Normalize b=c=1 by the standard reversible dilation. Put

    S=q/y,             deg S=d-1,  S(0)=0,
    D=A/y,             deg D=2d-1, D(0)=D'(0)=1.            (1)

## 1. Exact complementary factor

Define

    H=4D' - 2(D-1)/y + 3S^2.                               (2)

The quotient is polynomial because D(0)=1. Direct substitution in the
ORIGINAL square gives

    8 D H = 3 y S^4 + 12 S^2 + 16.                         (3)

Conversely (3), with (1)-(2), is exactly the normalized m=0 square equation.
Thus H is not an auxiliary generic factor: yH is precisely the complementary
factor M=V/A in the reviewed factorization E=V-AM. Its degree is 2d-2 and
H(0)=2. In particular D,H,S and 3S^2+4 obey the coprimalities used below
without saturation or genericity.

Proof. In the notation W=q^2/y=yS^2, the exact DWT form of the square is

    3W^2+12W+16y = 8D(4yD'-2D+3W+2).

Divide by y; the parenthesis on the right is yH by (2), and W=yS^2.
This gives (3). Reversing these algebraic steps proves the converse. QED.

## 2. A pairwise-coprime abc identity

Set

    X=3yS^4,
    Y=12S^2+16=4(3S^2+4),
    Z=8DH.                                                   (4)

Then X+Y=Z and X,Y,Z are pairwise coprime.

Indeed a zero of X is either zero or a zero of S; there Y=16. If Y=0,
then S is nonzero and y cannot be zero because S(0)=0, so X=3yS^4 is
nonzero and hence Z=X is nonzero. This proves all three gcd statements.
No information about the relative gcd of D and H is assumed.

Let

    s_S  = #Supp(S),
    s_Y  = #Supp(3S^2+4),
    s_DH = #Supp(DH),                                      (5)

all over C and without multiplicity.

**Theorem 2.1 (Mason support inequality).** Every full solution satisfies

    s_S+s_Y+s_DH >= 4d-2.                                  (6)

Equivalently

    s_DH >= 4d-2-s_S-s_Y.                                  (7)

Proof. deg X=deg Z=4d-3 and deg Y=2d-2. Mason-Stothers for the pairwise
coprime nonconstant identity X+Y=Z gives

    4d-3 <= deg rad(XYZ)-1.

Because S(0)=0, rad(yS)=rad(S), so the radical degrees are exactly
s_S,s_Y,s_DH. This is (6). For completeness, Mason here is the elementary
Wronskian proof: XYZ/rad(XYZ) divides X'Y-XY', whose degree is at most
deg X+deg Y-1; cancel XY and cyclically repeat to obtain the maximum-degree
bound. No literature theorem is required. QED.

If s_q denotes the number of distinct NONZERO roots of q, then s_S=s_q+1
and s_Y<=2d-2. Therefore

    s_DH >= 2d-1-s_q >= d+k-1,                             (8)

where k=ord_0(q), since s_q<=d-k.

This is a global restriction that sees simple roots and uses the whole source
factorization. It is independent of the earlier multiplicity operators and of
the Phi/Psi ramification proof. It is still compatible with squarefree D.

## 3. Exact ramification budget of S and why abc alone stops

The polynomial map S:P1->P1 has degree d-1. The fibre S=0 consists of the
origin with multiplicity k-1 and the s_q distinct nonzero q-roots; its
ramification contribution is

    (d-1)-(s_q+1)=d-2-s_q.                                 (9)

Infinity contributes d-2. Thus only s_q units of ramification remain over
all other finite values. In particular the two fibres
S=+2i/sqrt(3), S=-2i/sqrt(3), whose union is the zero set counted by s_Y,
satisfy

    s_Y >= 2d-2-s_q.                                       (10)

This lower bound does NOT combine with (7) to force a contradiction; the
Mason inequality is near-sharp in the many-simple-root sector. Equation (10)
is recorded to prevent the false inference that 3S^2+4 can be assumed to
have few roots. A successful continuation needs the differential content in
H, not merely the factorization (3).

## 4. First gap

The complementary factor H is constrained by the first-order differential
formula (2), but the support inequalities allow D to be squarefree and H to
have many simple roots. No reality or positivity is available over C. The
unrestricted m=0 surrounding-origin sector, general m!=0, B16 and JC2 remain
OPEN. This checkpoint is intended for the CI/Fitting and global-divisor lanes
as an exact additional invariant, not as a status promotion.
