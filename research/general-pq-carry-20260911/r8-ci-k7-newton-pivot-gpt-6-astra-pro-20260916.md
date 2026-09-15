# R8 CI: the uniform nonresonant `k=7` pivot by exact Newton interpolation

**Hypotheses and scope.** Characteristic zero; exact corrected R5 descending
presentation; BOTH leading roots and every coefficient-zero stratum. Let
`d>=4` and let `r` lie in the canonical seventh-response band

    6r <= 2d < 7r.

Put

    A=2d-6r,   B=7r-2d,

so

    r=A+B,   2d=7A+6B,   A,B>=0.                          (1)

This note proves the one-mode pivot on the nonresonant integer cone `A>=2`.
`A=1` is precisely the source resonance `6r=2d-1`; `A=0` is the divisible
boundary. All new statements are **AUTHOR PROOF**, unreviewed. Unlike the
preceding `k=4,5,6` proofs, the load-bearing positivity certificate is not a
huge expanded symbolic rational function: an exact denominator theorem gives
a degree bound, after which a finite Newton table is a proof of the complete
all-parameter polynomial identity. This is exact interpolation, not
finite-degree extrapolation. Full mixed-fiber `CI_d` is not claimed.

Branch: `worker/r8-maximal-rank-gpt-6-astra-pro-20260916`.
Checker: `check_r8_ci_k7_axis.py`, **72 PASS, 0 FAIL** in about 0.6 seconds.

    TERMINAL CLAIM: recursive normalized-fiber unit generation.
    CHECKPOINT: the k=7 pure response is a scalar unit for every A>=2,B>=0,
      both leading roots; a general denominator/degree lemma replaces
      expression swell and is reusable at arbitrary fixed response order.
    FIRST GAP: mixed-fiber cancellation and an all-k positivity theorem.
    FALSIFIER: failure of the denominator lemma, one negative Newton
      coefficient, a bad root divisor, or mismatch with actual R_(7r).
    FORBIDDEN: treating interpolation without a degree bound as proof;
      axis nonvanishing => mixed-support exclusion; dropping A=0 or A=1.

## 1. One-mode recurrence and canonical denominator

Put

    theta^2=d/3,   lambda=1/(4(1-2theta)),   k0=6-8d,
    Q(t)=1+u*t^r,
    L=lambda+sum_(n>=1) l_n u^n t^(nr).                   (2)

The exact one-mode coefficient recurrence is

    l_n=-H_n/D_(nr),
    D_(nr)=(2k0+4nr)lambda-3,                              (3)

    H_n=k0*sum_(i=1)^(n-1)l_i*l_(n-i)
       +4r*sum_(i=1)^(n-1)i*l_i*l_(n-i)
       -3(2l_(n-1)+l_(n-2))
       +(3/8) binom(4,n),                                  (4)

with absent indices zero. This is coefficient extraction from the corrected
central R5 equation; the last term is zero for `n>4`.

Define

    P=4d-6theta,
    F_j=jr-P=jr-4d+6theta.                                 (5)

A direct simplification of the R5 divisor gives the exact identity

    D_(jr)=F_j/(1-2theta).                                 (6)

For `n>=1` put

    E_n=prod_(j=1)^n F_j^floor(n/j),
    S_n=sum_(j=1)^n floor(n/j).                            (7)

The exponents in (7) are not guessed from computed denominators: they follow
from the elementary floor inequality

    floor(i/j)+floor((n-i)/j) <= floor(n/j).              (8)

## 2. Polynomial-denominator lemma for every response order

**Lemma 1 (AUTHOR PROOF, all n).** In

    R=Q[d,r,theta]/(3theta^2-d),

the element

    C_n=E_n l_n                                             (9)

is a polynomial. Give the quotient ring the filtration

    deg d=deg r=1,   deg theta=1/2.

Then

    deg C_n <= S_n-1/2.                                    (10)

Consequently

    G_n(d,r)=-Norm(C_n)                                    (11)

is a polynomial in `Q[d,r]` of ordinary degree at most

    deg G_n <= 2S_n-1.                                     (12)

**Proof.** For `n=1`, direct recurrence gives

    l_1=3theta/F_1,

so `C_1=3theta`, of degree `1/2=S_1-1/2`. For `n=2`, direct reduction gives

    C_2=(3/2)(16d^2 theta-16d^2-8dr theta+4dr
              +12d theta+3r^2 theta-r^2),                 (13)

whose filtered degree is `5/2=S_2-1/2`.

For `n>=3`, symmetrize the quadratic convolution in (4):

    sum_i 4ri l_i l_(n-i)
      =2nr sum_i l_i l_(n-i).

Using (6), multiply the recurrence by `E_n`. Before the final factor
`(1-2theta)/F_n`, every denominator of a product `l_i l_(n-i)` divides
`E_n/F_n` by (8); the denominators of `l_(n-1)` and `l_(n-2)` divide it as
well. Thus `C_n` is polynomial.

For the degree estimate, a product contribution has degree at most

    (S_n-1-S_i-S_(n-i)) + 1
      +(S_i-1/2)+(S_(n-i)-1/2)+1/2
    = S_n-1/2.                                             (14)

Here the four terms are respectively the remaining denominator product,
`k0+2nr`, the two earlier numerators, and `1-2theta`. Linear terms are
strictly smaller, while the binomial forcing has degree
`(S_n-1)+1/2`. This proves (10) inductively.

Write `C_n=a+b theta` with `a,b in Q[d,r]`. From (10),
`deg a,deg b <= S_n-1`. Therefore

    Norm(C_n)=a^2-(d/3)b^2

has degree at most `2S_n-1`, proving (12). QED

This lemma explains the denominator patterns seen at `k=4,5,6` and gives an
exact finite certificate size for every fixed response order.

## 3. Complete k=7 polynomial from a 32 x 32 exact grid

For `n=7`,

    S_7=7+3+2+1+1+1+1=16,
    deg G_7 <=31.                                          (15)

Substitute the Euclidean coordinates (1). Because `d` and `r` are linear in
`A,B`, the polynomial

    H_7(A,B)=G_7((7A+6B)/2,A+B)                            (16)

also has total degree at most 31.

The checker evaluates (16) **exactly** in the quadratic algebra at the grid

    A=2+i, B=j,    0<=i,j<=31.                             (17)

At each point it computes the recurrence with rational pairs `a+b theta`,
then multiplies by the complete norm of (7):

    H_7=-Norm(l_7) prod_(j=1)^7 Norm(F_j)^floor(7/j).      (18)

By Lemma 1 this is evaluation of the polynomial (16), not a rational
function sampled heuristically. Since its degree is at most 31, the grid
(17) uniquely determines it. Taking exact forward differences gives the
Newton expansion

    H_7(2+x,y)=sum_(a,b) c_(a,b) binom(x,a) binom(y,b).    (19)

The complete result has exactly **528 nonzero coefficients**. Every one is a
strictly positive integer; the largest total Newton degree is 31. The ordered
list `(a,b,c_ab)` has SHA256

    cda9c3d675e7bd5ad54e44ddc680bcf4f0b69f6b0e88256b546f0a767335afe7. (20)

Thus for every pair of nonnegative integers `x,y`, every binomial factor in
(19) is nonnegative and the constant coefficient is positive. Therefore

    H_7(A,B)>0   for every integer A>=2, B>=0.             (21)

This is an all-lattice theorem. No assertion about positivity between lattice
points is needed because `(d,r)` and hence `(A,B)` are integers.

## 4. Divisors, source resonance, and the actual row

At the positive leading root, the hardest factor `F_j` is `F_7`; its
negativity is equivalent to

    7A+5B > 6theta.

After squaring and using `theta^2=(7A+6B)/6`, this becomes

    (7A+5B)^2-6(7A+6B)>0.                                 (22)

At `A=2+v`, the left side is

    49v^2+70Bv+154v+25B^2+104B+112,                       (23)

strictly positive. All `F_j`, `j<7`, are more negative; at the negative
root they are smaller still. Hence every R5 divisor used in the recurrence
is nonzero on the claimed cone.

The source location is again exact:

    (2d-1)-6r=A-1.                                        (24)

Thus `A=1` is the unique pure source resonance and is not part of the
source-free claim. For `A>=2`, `7r>2d`, so the constructed `A(y)` contains
no coefficient at formal index `7r`. The actual corrected residual therefore
has

    [q_r^7] R_(7r) = -D_(7r) l_7.                         (25)

Equation (21) says the norm of `l_7` is nonzero; (22)-(23) give the divisor.
Hence the coefficient (25) is a scalar unit at BOTH leading roots.
The row lies in the prefix because `6r<=2d` implies
`7r<=7d/3<=3d-2` whenever this integer cone is nonempty.

The checker independently replays (25) modulo 30071 at both split roots over
`7<=d<=40`; these are regression checks for the identification with the
actual row, not the proof of (21).

## 5. Consequence and continuing gap

The chain `k=3,4,5,6,7` now has uniform scalar nonvanishing proofs at every
nonresonant integer point, while Lemma 1 supplies a scalable exact method for
all further fixed `k`. The Newton method removes the symbolic-expression
barrier that stopped direct `k=7` simplification.

It still does **not** prove that the normalized finite algebra has no zero of
the complete remaining row system. Higher internal coordinates can in
principle cancel an axis scalar. Recursive norm descent shows exactly what is
needed: one coefficient of the finite-algebra norm must remain nonzero after
the normalized specialization. Establishing that mixed-fiber statement, or
proving positivity of the corresponding norm for arbitrary `k`, remains the
load-bearing step to uniform `CI_d`.

## Controls

No free coordinate is inverted. Both leading roots are retained. `A=0,1`
are explicit excluded faces, not silently thrown away. Exact interpolation is
used only after the algebraic degree theorem (12). The finite root replay is
not used as an induction. No chart coverage, perfect-power, or finite-row
shortcut is introduced; all existing completion, near-Keller, extreme-row,
Abhyankar, automorphism, composition and d=3 controls retain their scope.

**First gap.** Prove the mixed normalized-fiber norm coefficient is nonzero
using the `k=3,...,7` pivots, and then prove the corresponding positivity for
arbitrary response order. Full `CI_d`, `(Res_j)`, B16 and JC2 remain OPEN at
this checkpoint; independent review and promotion remain with the controller.
