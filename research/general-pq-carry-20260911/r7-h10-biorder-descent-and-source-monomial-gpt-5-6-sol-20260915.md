# H10: biorder descent and the universal transported source monomial

**AUTHOR PROOF; independent review pending. Full H10 A/B remains OPEN.**
GPT-5.6 Sol, 15 September 2026.

## Working packet

TERMINAL CLAIM: exclude the full marked A/B source systems.
ESTABLISHED HERE: matched finite/infinity vanishing is exactly a smaller H5
support condition, and exact commuting matched resonances reduce to the known
polynomial gauge. The first polar sourced remainder transports to one universal
primary monomial on both A and B.
FIRST GAP: the inhomogeneous source solution need not decompose into exact
globally commuting matched resonances; its fractional-power tails still have
to be shown nonterminating/incompatible with the other endpoint.
FALSIFIER: a row violating the shifted support equivalence, an exact commuting
matched resonance of non-multiple size, or failure of the A/B primitive
cancellation to z.
FORBIDDEN: truncated commutation is exact commutation; a formal fractional
power is a polynomial; the B below-support remainder is itself an actual G
coefficient rather than a tail-cancellation condition.
CHECK: `check_r7_h10_biorder_source_monomial.py`.

## 1. H5 support as two exact regularity conditions

Put u=x*y^2,t=1/y. For a plane polynomial Q write

    Qhat(u,t)=Q(u*t^2,t^-1)=sum_l P_l(u)t^l.              (1)

For an integer h>=0 define the H5 size-h polygon by

    2i-j<=6h,             2j-3i<=6h.                    (2)

**Lemma 1.** A plane polynomial Q has support in (2) iff BOTH

    delta^(3h) Qhat(1+delta,delta^-3 z),
    epsilon^(6h) Qhat(epsilon^-1,epsilon^2 z)             (3)

have no negative powers of delta, respectively epsilon.

*Proof.* Plane polynomiality first gives, in row l=2i-j,

    P_l(u)=u^q A_l(u),       q=max(0,ceil(l/2)).          (4)

The first expression in (3) has z^l coefficient

    delta^(3h-3l)P_l(1+delta).

It is regular exactly when

    ord_(u=1)P_l >= max(0,3l-3h).                        (5)

The second has z^l coefficient

    epsilon^(6h+2l)P_l(epsilon^-1),

regular exactly when

    deg P_l<=6h+2l.                                      (6)

For a monomial u^i t^l, (6) is i<=6h+2l, which after l=2i-j is
2j-3i<=6h. Condition (5), after factoring the common row zero at u=1,
is the other H5 supporting inequality including its possible coefficient
cancellations. Equivalently (4)-(6) are exactly R6's row factorization.
Thus (3) is equivalent to (2). QED.

The statement uses whole row polynomials; it does not incorrectly test the
u=1 order monomial by monomial.

## 2. Extra biorder is literally descent to a smaller size

Let Q already have size-n support. Define its normalized endpoint series

    q_f=delta^(3n)Qhat(1+delta,delta^-3 z),
    q_i=epsilon^(6n)Qhat(epsilon^-1,epsilon^2 z).         (7)

**Theorem 2 (biorder descent).** For every integer 0<=d<=n,

    delta^(3d) divides q_f  AND epsilon^(6d) divides q_i

if and only if Q has size-(n-d) support.                          (8)

*Proof.* Dividing the two series in (7) by the stated powers gives exactly

    delta^(3(n-d))Qhat(...),   epsilon^(6(n-d))Qhat(...).

Apply Lemma 1 at h=n-d. No coefficient, face value or generic pivot is
divided out. QED.

If the first nonzero endpoint coefficients after division are H^(n-d) and
K_c^(n-d), respectively, then Q is a member of the corresponding marked
size-(n-d) affine space, up to whatever lower coefficients remain free in
that space. This is an exact SAME-polynomial assertion, not gluing of two
germs.

## 3. Exact commuting matched resonances are only gauge modes

Let F be a size-m marked polynomial which admits a polynomial Keller mate.
Then F is non-composite. Suppose Q is a nonzero plane polynomial satisfying

    J(F,Q)=0                                                (9)

and the matched biorder condition of Theorem 2 with h=n-d. Assume its first
endpoint forms are nonzero size-h marks, so its H5 outer degree is exactly
6h.

The characteristic-zero centralizer theorem used in the reviewed R7 source-
rank note gives Q=P(F) for P in C[T]. If deg P=j>0, the outer degree is
exactly 6m*j, because the monic corner of F cannot cancel against lower
powers. Therefore

    h=m*j,                d=n-m*j.                        (10)

Conversely F^j has precisely the matched endpoint orders
3(n-mj),6(n-mj) inside the size-n difference space whenever mj<n.
Thus every EXACT globally commuting matched resonance is one of the already
known target-gauge modes. There is no extra determinant-zero stratum.

This theorem does NOT say a first locally commuting coefficient of a truncated
source solution already satisfies (9). That is precisely the remaining
inhomogeneous gluing problem.

## 4. The polar source primitive transports to z^(3m+1)

Use the two-ended differential-Laurent note. At the polar end let

    b=e0^3 A0^3,        A0=H^3/(z R^3),
    r=-9m-2.                                               (11)

The first noncommuting formal remainder is c(z)Y^r and Q=b^m c solves

    9 Q_s+2(b_s/b)Q=constant.                             (12)

The rational solutions previously proved are

 A: Q_A=z(z-gamma)^2/(z-1)^6, gamma=(5-a)/3;
 B: Q_B=z q2^2/(z-1)^8, q2=z^2-7z/3+14/9.                (13)

The actual coefficient lattice in the primary variable delta=1/T obeys

    g_r(z)Y^r = A_r(z) delta^r,
    A_r=(R/H)^r g_r.                                     (14)

For the sourced remainder c=Q/b^m, substitution of (11) gives

    A_r = constant * z^(3m) * Q * H^2/R^2.               (15)

But the two corrected primitives satisfy the exact identities

    Q_A H_A^2/R_A^2=z,
    Q_B H_B^2/R_B^2=z.                                   (16)

Hence in BOTH surviving families

    A_r = nonzero constant * z^(3m+1).                   (17)

This cancellation is uniform in m and retains both A conjugates. It explains
why the first polar source equation is compatible with polynomial coefficient
geometry rather than excluded by a pole.

For family A, n=4m-1, the corresponding order in the normalized finite G is

    r+3n=3m-5 >=1.                                       (18)

For family B, 2n=5m-1,

    r+3n=-(3m+7)/2 <0.                                   (19)

Thus on B the sourced polar remainder lies strictly BELOW the actual finite
G support. It cannot be an actual G coefficient. Instead it must be cancelled
exactly by the below-support tails of the commuting fractional powers used in
the polar formal reduction. Equation (17) turns that abstract requirement into
a concrete F-only tail-coefficient condition with target monomial z^(3m+1).
A timeout or a local regularity check cannot decide it.

On A the remainder lies inside the allowed finite range, so the same shortcut
is unavailable; A needs either a later termination coefficient or a genuinely
two-ended cokernel argument.

## 5. Next exact targets

Theorem 2 gives a useful induction rule for a two-ended Schur complement:
whenever a correction acquires matched endpoint orders (3d,6d), factor those
orders globally and work in the smaller size n-d space. If the corrected
piece then has zero complete bracket, Theorem 3 removes it by the polynomial
gauge. Therefore a terminal proof need only track the genuinely inhomogeneous
unmatched pieces.

For B the first such piece already has the exact below-support target (17).
The immediate computational/theoretical target is

    [delta^(-9m-2)] sum c_j F^(lambda_j)
       = -const*z^(3m+1),                                (20)

where the c_j,lambda_j are the complete polar commuting modes determined by
the coefficients of the SAME marked G above its lower cutoff. Prove (20)
impossible under the finite H^m face, or identify its next necessary tail and
iterate. For A start one sourced layer later, because (18) remains inside the
band.

## First gap

Turn the formal commuting subtraction in (20) into an intrinsic finite
coefficient identity and exclude it. The existing all-order primitive-tower
theorem supplies such identities, but no uniform A/B nonvanishing theorem for
the resulting tail coefficient has yet been proved.

## Controls

The full-marked sourced-contact lifts remain valid because their bracket is not
zero in the omitted homogeneous windows. Zero-source powers F^j realize every
allowed exact resonance in Theorem 3. Formal algebraic source germs may have
infinite below-support tails and are not contradicted. No fractional power is
called a polynomial merely because its endpoint leading coefficient is rational.
