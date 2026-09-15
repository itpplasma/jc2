# R8-3: generalized-Laguerre collapse of the next one-contact band

**Status:** AUTHOR PROOF, not independently reviewed. Full R8-3 remains OPEN.

This continues `r8-mixed-next-pole-band-gpt-5-6-sol-20260916.md` and `r8-mixed-v3-local-congruences-gpt-5-6-sol-20260916.md`. Retain the FULL corrected normalized scalar GGV hypotheses there: `m=c=0`, `b!=0`, one simple nonzero contact scaled to `1`, `k=ord_0(q)>=2`, `h=1`, and

    s=deg S=2k-2.

Write

    H=y-1,
    N=y^s(gamma+theta y),
    H^2 S'+[(theta-s)H+delta]S=N,                      (1)

with `S` monic squarefree of degree `s` and the previously proved units

    gamma != 0, delta != 0, gamma+theta != 0, S(0)S(1) != 0. (2)

The four full-residual degree families are `v=deg V=0,1,2,3`, with

    theta^2=k+(v-1)/3.                                 (3)

The point of this note is that (1), despite its growing degree, has an exact classical-polynomial solution. Therefore the coefficients of S are no longer independent unknowns.

```text
TERMINAL: exclude all c=0,b!=0 mixed profiles.
INPUT: cubic-defect theorem and contact/full-residual formulas of the two
       preceding R8 notes; reviewed origin coefficient from R5/C2.
NEW:   exact Laguerre parametrization; v=0 and v=3 become one-variable
       polynomial compatibility systems over Q(theta).
FIRST GAP: prove those compatibility pairs have no common root for all k,
           then derive/exclude the v=1,2 analogues.
CHECK: check_r8_mixed_laguerre_collapse_gpt_5_6_sol.py, 54 PASS.
```

## 1. Exact finite solution of the divisor equation

Put

    alpha=theta-s-1,
    A(delta)=L_s^(alpha)(delta),
    B(delta)=L_s^(alpha+1)(delta),                       (4)

where the generalized Laguerre polynomials are defined here algebraically by the standard finite recurrence

    (n+1)L_(n+1)^a(x)
      =(2n+a+1-x)L_n^a(x)-(n+a)L_(n-1)^a(x),            (5)

with `L_0^a=1`, `L_1^a=a+1-x`. No analytic orthogonality or reality theorem is used.

Write `S=sum_(n=0)^s c_n y^n`. Since the right side of (1) starts at degree s, coefficient comparison below degree s gives

    (n+1)c_(n+1)+(s-theta+delta-2n)c_n
      +(n-1+theta-s)c_(n-1)=0,  0<=n<s,                (6)

with `c_(-1)=0`. Comparing (6) with (5) gives

    c_n=c_0 L_n^(theta-s-1)(delta).                     (7)

Monicity `c_s=1` therefore forces

    A(delta) != 0,
    S(y)=A(delta)^(-1) sum_(n=0)^s
          L_n^(theta-s-1)(delta)y^n,
    S(0)=A(delta)^(-1).                                 (8)

The coefficient of `y^s` in (1) is

    gamma=delta-s-theta+(theta-1)c_(s-1).               (9)

The finite recurrence (5), or equivalently the elementary contiguous identity

    L_s^(a+1)=L_s^a+L_(s-1)^(a+1),                     (10)

reduces (9) to

    gamma=delta B/A-theta,
    gamma+theta=delta B/A.                              (11)

Thus (1) has **no remaining S-coefficient freedom**: once `(theta,delta)` is known, S and gamma are given by (8),(11). The unit conditions imply

    delta A B (delta B-theta A) != 0.                  (12)

A second useful recurrence consequence is

    delta B'=theta A-(theta-s)B.                        (13)

All formulas are polynomial/rational identities over `Q(theta,delta)`; no reality of theta or delta is assumed.

## 2. The v=0 family is two explicit one-variable equations

Set `v=0`. Then

    theta^2=k-1/3,   V=1,   g=V'(1)/V(1)=0.             (14)

The exact contact equation from the cubic-defect note was

    2delta(3k-2+theta/(gamma+theta)+g)=theta-2k.        (15)

Using (11) gives the polynomial equation

    C0(delta):=
      [2delta(3k-2)+2k-theta] B+2theta A=0.             (16)

The reviewed first nonzero origin coefficient of T supplies an independent full-system condition. Here

    q=y^k H S,
    eta=[y^k]q=-S(0)=-1/A,
    [y^s]T=gamma/S(0)=gamma A.                         (17)

The origin formula

    [y^(2k-2)]T=-k eta^2/[2b(4k-3)]                    (18)

and the contact square relation

    b=-3(gamma+theta)^2/(2delta)                        (19)

therefore give

    O0(delta):=
      3(4k-3)delta B^2(delta B-theta A)-k=0.           (20)

So every hypothetical full `v=0` solution gives a common zero of `C0,O0` in the quadratic field `Q(theta)` satisfying (12).

For later use, eliminating `theta A` from (20) with (16) yields the equivalent value equation at such a common zero

    3(4k-3)delta B^3
       [2delta(3k-1)+2k-theta]=2k.                     (21)

Using (13), (16) can also be written as one first-order condition on B:

    2delta B'+[2delta(3k-2)-2k+theta+4]B=0.            (22)

Equations (21)-(22) are exact at a common root; they are not differentiated as identities in delta.

## 3. The saturated v=3 family is also one-variable

Now set `v=3`. The cubic-defect theorem gives

    theta^2=k+2/3,
    V=K/[theta(2theta-1)],                              (23)

and the saturated contact equation already reduced to

    delta=(gamma+theta)(2k-theta)
      /[2(gamma(3k-1)+theta(3k+1))].                   (24)

Substituting (11) and clearing only the proved units yields

    C3(delta):=
      [2delta(3k-1)-(2k-theta)]B+4theta A=0.            (25)

The contact square relation in this family is

    b=-6delta(gamma+theta)^4/[theta^2(2theta-1)^2]^2.  (26)

The reviewed first origin coefficient, now with

    eta=[y^k]q
      =-S(0)V(0)
      =-gamma(4k-3)/[A theta(2theta-1)],                (27)

gives after substitution

    O3(delta):=
      k(4k-3)(delta B-theta A)-12delta^5 B^4=0.        (28)

Hence every full saturated `v=3` solution gives a common zero of `C3,O3` satisfying (12).

At `C3=0`,

    4(delta B-theta A)
       =B[2delta(3k+1)-(2k-theta)].                    (29)

Thus (28) is equivalently

    48delta^5 B^3
      =k(4k-3)[2delta(3k+1)-(2k-theta)].               (30)

Using (13), the contact polynomial itself becomes

    4delta B'
      +[2delta(3k-1)-10k+5theta+8]B=0.                (31)

Again, (30)-(31) hold at a hypothetical common root. One may use the Laguerre differential equation to eliminate higher derivatives in a Bezout computation, but one may NOT differentiate (30) merely because it holds at one point.

## 4. Exact regression evidence and what is still unproved

The standalone checker proves the algebraic reductions independently of the cubic note and replays the Laguerre derivative/contiguous/three-term identities. It reconstructs (1) symbolically for `s=2,4,6` with free `theta,delta`.

As a falsification search only, it then computes exact gcds over the relevant quadratic fields for `k=2,...,8`:

    gcd(C0,O0)=1,
    gcd(C3,O3)=1

at every tested k and the chosen positive embedding of theta. Galois conjugation gives the same gcd degree for the opposite embedding. These are exact computations, not floating point, but they are **not** an all-k proof and no finite scan is promoted to one.

Repaired checker commit: `0846c9ba55780b8930ef4d1e1cd0fefdd4f271e3`.
Replay: **54 PASS, 0 FAIL in 37.6 s**.

## 5. First gap and proof route

The top two degree families have now been reduced from growing polynomial coefficient systems to the following sharply stated theorem candidates:

> For every integer `k>=2`, with `theta^2=k-1/3`, the polynomials `C0,O0` of (16),(20) are coprime over `Q(theta)`.
>
> For every integer `k>=2`, with `theta^2=k+2/3`, the polynomials `C3,O3` of (25),(28) are coprime over `Q(theta)`.

A uniform proof should use the Laguerre recurrence/differential equation to construct a Bezout remainder or a norm/sign obstruction. The lower `v=1,2` families still require their V-root data to be folded into the same representation.

This note proves the reduction, not those two coprimality statements. It therefore does not claim the next pole band, R8-3, B16, or JC2 closed.
