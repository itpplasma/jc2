# H10: biorder descent and the universal transported source monomial

**AUTHOR PROOF; independent review pending. Full H10 A/B remains OPEN.**
GPT-5.6 Sol, 15 September 2026.

## Working packet

TERMINAL CLAIM: exclude the full marked A/B source systems.
ESTABLISHED HERE: matched finite/infinity vanishing is exactly descent in the
**full H10 two-ended row filtration**, and exact commuting matched resonances
reduce to the known polynomial gauge. The first polar sourced remainder
transports to one universal primary monomial on both A and B.
FIRST GAP: the inhomogeneous source solution need not decompose into exact
globally commuting matched resonances; its fractional-power tails still have
to be shown nonterminating/incompatible with the other endpoint.
FALSIFIER: a row violating the shifted two-ended filtration, an exact commuting
matched resonance of non-multiple size, or failure of the A/B primitive
cancellation to z.
FORBIDDEN: bare polygon support implies the finite Newton cut; truncated
commutation is exact commutation; a formal fractional power is a polynomial;
the B below-support remainder is itself an actual G coefficient rather than a
tail-cancellation condition.
CHECK: `check_r7_h10_biorder_source_monomial.py`.

## 1. The exact two-ended H10 row filtration

Put u=x*y^2,t=1/y. For a plane polynomial Q write

    Qhat(u,t)=Q(u*t^2,t^-1)=sum_l P_l(u)t^l.              (1)

For h>=0 define `S_h` to be the linear space of plane polynomials Q for
which BOTH

    delta^(3h) Qhat(1+delta,delta^-3 z),
    epsilon^(6h) Qhat(epsilon^-1,epsilon^2 z)             (2)

have no negative powers of delta, respectively epsilon. This is the exact
homogeneous row space underlying R6's size-h marked coefficient space before
fixing its nonzero endpoint values. It is strictly smaller than the bare H5
support polygon: the finite `(u-1)` divisibility is genuine marked/Newton data.

**Lemma 1 (row description).** A plane polynomial Q belongs to S_h iff every
row has the unique form

    P_l(u)=u^q (u-1)^v A_l(u-1),                          (3)
    q=max(0,ceil(l/2)), v=max(0,3l-3h),
    deg A_l <= D=6h+2l-q-v,                              (4)

with a row equal to zero when D<0. Consequently nonzero rows occur only for
-3h<=l<=6h. These are exactly R6's row coordinates.

*Proof.* Plane polynomiality gives the factor `u^q`: a monomial u^i t^l
reconstructs as x^i y^(2i-l), so i>=q is necessary and sufficient. The
coefficient of z^l in the first expression (2) is

    delta^(3h-3l) P_l(1+delta),

so regularity is exactly `ord_(u=1)P_l>=v`. The second coefficient is

    epsilon^(6h+2l)P_l(epsilon^-1),

so regularity is exactly `deg P_l<=6h+2l`. The factors u and u-1 are coprime;
subtracting q+v from the degree cap gives D. If D<0 the only row is zero.
Conversely (3)-(4) make both expressions regular. QED.

The second condition contains the opposite polygon bound; the first is NOT a
consequence of the other polygon bound. For example a single corner monomial
can lie in the polygon but fail the required `(u-1)^v` cancellation. All uses
below are in S_h, never in the bare support polygon.

If, in addition, the first coefficients of the two endpoint series in (2) are
fixed to H^h and K_c^h, respectively, one obtains the corresponding affine
marked size-h space of R6. The homogeneous difference space uses zero endpoint
values instead.

## 2. Extra biorder is literally descent in the marked row filtration

Let Q belong to S_n and define its normalized endpoint series

    q_f=delta^(3n)Qhat(1+delta,delta^-3 z),
    q_i=epsilon^(6n)Qhat(epsilon^-1,epsilon^2 z).         (5)

**Theorem 2 (biorder descent).** For every integer 0<=d<=n,

    delta^(3d) divides q_f  AND epsilon^(6d) divides q_i

if and only if

    Q belongs to S_(n-d).                                (6)

*Proof.* Dividing the two series in (5) by the displayed powers gives exactly

    delta^(3(n-d))Qhat(1+delta,delta^-3 z),
    epsilon^(6(n-d))Qhat(epsilon^-1,epsilon^2 z).

Their regularity is the definition of S_(n-d). QED.

Equivalently, row by row, a size-(n-d) polynomial viewed in the size-n
normalization acquires exactly 3d additional finite order and 6d additional
infinity order. This assertion includes rows which disappear because the
smaller D becomes negative.

If after division the endpoint values are H^(n-d) and K_c^(n-d), then Q is
a member of the corresponding marked size-(n-d) affine space. This is an
exact SAME-polynomial statement, not a gluing of two independently chosen
germs.

## 3. Exact commuting matched resonances are only gauge modes

Let F be a size-m marked polynomial which admits a polynomial Keller mate.
Then F is non-composite. Suppose Q is a nonzero plane polynomial satisfying

    J(F,Q)=0                                                (7)

and Q belongs to S_h by Theorem 2. Assume its endpoint form at either full
outer edge is nonzero of exact size h; equivalently its outer weighted degree
is exactly 6h.

The characteristic-zero centralizer theorem used in the reviewed R7 source-
rank note gives Q=P(F) for P in C[T]. If deg P=j>0, the outer degree is
exactly 6m*j, because the monic corner of F cannot cancel against lower
powers. Therefore

    h=m*j.                                                 (8)

When Q is being viewed inside the size-n G difference space this says

    d=n-m*j.                                               (9)

Conversely F^j has precisely the matched endpoint orders
3(n-mj),6(n-mj) inside that space whenever mj<n. Thus every EXACT globally
commuting matched resonance is one of the already known target-gauge modes.
There is no hidden rank-drop resonance after the polynomial gauge.

This theorem does NOT say a first locally commuting coefficient of a truncated
source solution already satisfies (7). That is precisely the remaining
inhomogeneous gluing problem.

## 4. The polar source primitive transports to z^(3m+1)

Use the two-ended differential-Laurent note. At the high-Y end let

    b=e0^3 A0^3,        A0=H^3/(z R^3),
    r=-9m-2.                                               (10)

The first noncommuting formal remainder is c(z)Y^r and Q=b^m c solves

    9 Q_s+2(b_s/b)Q=constant.                             (11)

The rational solutions previously proved are

 A: Q_A=z(z-gamma)^2/(z-1)^6, gamma=(5-a)/3;
 B: Q_B=z q2^2/(z-1)^8, q2=z^2-7z/3+14/9.                (12)

The actual coefficient lattice in the primary variable delta=1/T obeys

    g_r(z)Y^r = A_r(z) delta^r,
    A_r=(R/H)^r g_r.                                     (13)

For the sourced remainder c=Q/b^m, substitution of (10) gives

    A_r = constant * z^(3m) * Q * H^2/R^2.               (14)

But the two corrected primitives satisfy the exact identities

    Q_A H_A^2/R_A^2=z,
    Q_B H_B^2/R_B^2=z.                                   (15)

Hence in BOTH surviving families

    A_r = nonzero constant * z^(3m+1).                   (16)

This cancellation is uniform in m and retains both A conjugates. It explains
why the first high-Y source equation is compatible with the coefficient
geometry rather than excluded by a pole.

For family A, n=4m-1, the corresponding order in the normalized finite G is

    r+3n=3m-5 >=1.                                       (17)

For family B, 2n=5m-1,

    r+3n=-(3m+7)/2 <0.                                   (18)

Thus on B the sourced high-Y remainder lies strictly BELOW the actual finite
G normalization. It cannot be an actual G coefficient. Instead it must be
cancelled exactly by the below-support tails of the commuting fractional
powers used in the high-Y formal reduction. Equation (16) turns that abstract
requirement into a concrete F-only tail-coefficient condition with target
monomial z^(3m+1). A timeout or a local regularity check cannot decide it.

On A the remainder lies inside the allowed finite range, so the same shortcut
is unavailable; A needs either a later termination coefficient or a genuinely
two-ended cokernel argument.

## 5. Next exact targets

Theorem 2 gives a useful induction rule for a two-ended Schur complement:
whenever a correction acquires matched endpoint orders (3d,6d), factor those
orders globally and work in S_(n-d). If the corrected piece then has zero
complete bracket, Theorem 3 removes it by the polynomial gauge. Therefore a
terminal proof need only track the genuinely inhomogeneous unmatched pieces.

For B the first such piece already has the exact below-support target (16).
The immediate computational/theoretical target is

    [delta^(-9m-2)] sum c_j F^(lambda_j)
       = -const*z^(3m+1),                                (19)

where the c_j,lambda_j are the complete high-Y commuting modes determined by
the coefficients of the SAME marked G above its lower cutoff. Prove (19)
impossible under the finite H^m face, or identify its next necessary tail and
iterate. For A start one sourced layer later, because (17) remains inside the
band.

## First gap

Turn the formal commuting subtraction in (19) into an intrinsic finite
coefficient identity and exclude it. The existing all-order primitive-tower
theorem supplies such identities, but no uniform A/B nonvanishing theorem for
the resulting tail coefficient has yet been proved.

## Controls

The full-marked sourced-contact lifts remain valid because their bracket is not
zero in the omitted homogeneous windows. Zero-source powers F^j realize every
allowed exact resonance in Theorem 3. Formal algebraic source germs may have
infinite below-support tails and are not contradicted. Bare polygon monomials
which fail the finite Newton cut are outside S_h and are not falsely included.
No fractional power is called a polynomial merely because its endpoint leading
coefficient is rational.
