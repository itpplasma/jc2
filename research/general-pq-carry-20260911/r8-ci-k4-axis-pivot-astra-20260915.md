# R8 CI continuation: uniform nonresonant quartic axis pivot

**AUTHOR PROOF**, unreviewed. Characteristic zero; exact corrected normalized
R5 descending GGV construction; BOTH leading roots. This note writes the
all-degree proof behind `check_r8_ci_k4_axis.py`, already present on the
working branch. It proves a scalar pivot on one-mode restrictions. It does
**not** replace the mixed-coordinate fiber problem, CI_d, B16, or JC2.

Branch: `worker/r7-finite-colength-ci-astra-20260915`.
Inherited head before this note: `c313ca46f2fd26e58519d273c7f85531daec6cdb`.

    TERMINAL CLAIM: J_d=(R_(2d),...,R_(3d-2)) is origin-supported for all d>=4.
    ESTABLISHED: R5 scalar descending pivots; R8 cubic response and finite
      free covers; recursive norm descent; all zero strata retained there.
    NEW RESULT: for d/2 <= r < 2d/3, away from the unique source resonance
      3r=2d-1, the pure q_r^4 coefficient of R_(4r) is a unit at both roots.
    FIRST GAP: turn this scalar pivot into a polynomial mixed-coordinate
      fiber certificate with every q_s (s>r) and c retained.
    FALSIFIER: vanishing of the displayed conjugate norm at an admissible
      integer pair (d,r), or disagreement with the original descending row.
    FORBIDDEN: an axis result as a section-to-global implication; finite
      modular signs as the proof; dropping the source resonance; inverting q_r.
    CHECK: `check_r8_ci_k4_axis.py`; symbolic norm identity plus independent
      finite original-recurrence replays, no Groebner basis.

## 1. Euclidean coordinates for the quartic band

Put

    theta^2=d/3,  lambda=1/(4(1-2 theta)),
    P=12 theta^2-6 theta.

Let r be an integer with

    d/2 <= r < 2d/3.

Define

    A=2d-3r,       B=2r-d.                                    (1)

Then A,B are nonnegative integers and

    d=2A+3B,       r=A+2B.                                    (2)

Conversely (2) parametrizes the integer lattice points of this band. The
source resonance is exactly

    3r=2d-1  <=>  A=1.                                       (3)

Indeed 2d-1-3r=A-1. Hence the nonresonant part relevant below is A>=2.
No statement about A=1 is made here; that row uses the altered b-pivot and
is handled by the source-resonant analyses on the sibling R8 notes.

## 2. The fourth formal one-mode response

Set c=0 and on the one-mode section put

    Q(t)=1+u t^r.

Temporarily continue the scalar descending recurrence formally through the
coefficient of u^4 t^(4r), whether or not that coefficient belongs to the
actual polynomial A. Write

    L=lambda + l_1 u t^r+l_2 u^2 t^(2r)+l_3 u^3 t^(3r)
             +l_4 u^4 t^(4r)+...

and k=6-8d. Coefficient extraction from the ORIGINAL mirrored square gives,
for n=1,...,4,

    l_n=-H_n/D_(nr),
    D_s=(2k+4s)lambda-3,                                    (4)

where H_n uses only l_0,...,l_(n-1) and the coefficients (1,4,6,4,1) of
(1+u t^r)^4. Direct elimination gives

    l_4 = 3 r^3(2 theta-1) F(theta,r)
          /[16 (r-12theta^2+6theta)^4
                (r-6theta^2+3theta)^2
                (r-4theta^2+2theta)
                (2r-6theta^2+3theta)],                     (5)

with

    F(theta,r)=r^4+172r^3 theta^2-138r^3 theta+26r^3
      -384r^2 theta^4-48r^2 theta^3+468r^2 theta^2
      -240r^2 theta+33r^2
      -5760r theta^6+13824r theta^5-12816r theta^4
      +5688r theta^3-1188r theta^2+90r theta
      +13824theta^8-34560theta^7+34560theta^6
      -17280theta^5+4320theta^4-432theta^3.                 (6)

This is obtained by four applications of (4), not by interpolation. The
checker derives the same expression from the coefficient recurrence before
specializing d or r.

All denominator factors in (5) are scalar descending pivots already known to
be nonzero in the R5 construction. Thus only the numerator can obstruct the
quartic pivot.

## 3. A coefficientwise-positive conjugate norm

Multiply the numerator in (5) by its conjugate theta -> -theta and reduce
using 3 theta^2=d. After removing the explicit nonzero factor
`-r^6(4d-3)/3`, the remaining polynomial is P_8(d,r). Substitute the exact
band coordinates (2), and then write

    A=2+U,       U>=0, B>=0.                                 (7)

One obtains

    P_8(2+U,B)=sum_(j=0)^8 U^j p_j(B),                       (8)

where

    p_0=41990400 B^8+404331264 B^7+1743419008 B^6
        +4383066496 B^5+6999598864 B^4+7240813680 B^3
        +4719975552 B^2+1766715120 B+289942992,

    p_1=291340800 B^7+2527089664 B^6+9539884416 B^5
        +20254801856 B^4+26040066048 B^3+20213025840 B^2
        +8749522800 B+1625911488,

    p_2=866986240 B^6+6556825152 B^5+20863520160 B^4
        +35661882624 B^3+34455809880 B^2+17805955356 B
        +3838596264,

    p_3=1447564160 B^5+9213757376 B^4+23594015040 B^3
        +30324826656 B^2+19529591328 B+5034538512,

    p_4=1485852256 B^4+7607541456 B^3+14650351992 B^2
        +12558480840 B+4038207561,

    p_5=961791456 B^3+3703141728 B^2+4757626584 B+2037337164,

    p_6=384005520 B^2+986501628 B+633337902,
    p_7=86582088 B+111169692,
    p_8=8450649.                                             (9)

Every coefficient in (9) is strictly positive. Therefore P_8(2+U,B)>0
for every U,B>=0. The conjugate product of the numerator of l_4 is nonzero,
so l_4 is nonzero at BOTH leading-root embeddings for every admissible
integer d,r with A>=2. This is a literal all-degree positivity certificate,
not a finite sign table.

For completeness, no denominator can cross zero in this range. For the
positive root the strongest needed inequality follows from

    4(A+B)^2-3(2A+3B)>0                                     (10)

at A>=2,B>=0; after A=2+U its coefficients are nonnegative and its constant
term is positive. The negative root only increases the relevant gaps. This
is also replayed by the checker.

## 4. Passage from the formal coefficient to the ACTUAL residual row

Assume A>=2. Then by (3)

    3r <= 2d-2,

so the source coefficient b has no pure power of u on this one-mode section.
Also c=0. Up through weight 2d-2 the actual descending construction agrees
with the formal solve (4). At weight 4r the formal continuation would cancel
the row by inserting l_4 u^4 t^(4r). In the actual polynomial construction
that coefficient is absent (at 4r=2d its prescribed value is zero because
c=0). Consequently the pure fourth-power coefficient in the actual residual
row is exactly

    [u^4] R_(4r) = -D_(4r) l_4.                              (11)

Both factors are scalar units. Since r<2d/3,

    2d <= 4r < 8d/3 <= 3d-2

for every nonempty integer case (the small boundary cases are checked
directly in the same inequality), so R_(4r) belongs to the ACTUAL CI prefix
J_d. Thus on the one-mode section

    R_(4r)=gamma_(d,r) q_r^4,    gamma_(d,r) in K_d^*.       (12)

This proves the promised uniform quartic axis pivot.

## 5. Scope and next consumer

Equation (12) is deliberately weaker than

    q_r^N in J_d+(q_1,...,q_(r-1)).

When q_(r+1),...,q_(d-2) and c are retained, R_(4r) can contain mixed terms;
indeed the exact ten-generator computations show that such higher-coordinate
cancellation is real. Therefore (12) is NOT used to infer mixed-fiber
nilpotence or origin support.

Its proper consumer is the recursive norm-descent architecture: after a
finite-free high-coordinate cover, (12) supplies the nonzero scalar top
coefficient one expects in a norm coefficient or an explicit polynomial
S-pair. The next load-bearing task is to construct that mixed-coordinate
cofactor without dividing by q_r.

`check_r8_ci_k4_axis.py` verifies (1)-(11) symbolically and replays the
original recurrence at split primes for many d,r and both root factors. The
finite cases are regressions only; (8)-(9) prove the quantifier.

## Controls

Both roots are retained through the conjugate norm. The result is a section
statement, so c=0 and the other q's are set to zero only in the explicitly
named scalar-pivot computation; no conclusion about their complementary
strata is drawn. The A=1 source resonance is excluded rather than silently
using the wrong pivot. No free parameter is inverted. No generic Hilbert,
Groebner, perfect-power, descent, or coverage inference occurs. The d=3
exception and all upstream completion/finite-row/near-Keller/extreme-row/
Abhyankar/automorphism/composition controls retain their prior scope.

## First gap

Construct a denominator-free mixed-coordinate lift of (12), or otherwise
prove the recursive low-coordinate fiber unit theorem required by norm
descent. Until then CI_d, uniform origin support, b-rigidity, B16 and JC2
remain OPEN.