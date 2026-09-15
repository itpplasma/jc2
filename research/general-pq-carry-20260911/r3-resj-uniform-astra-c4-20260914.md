Route (B), continuation C4: the mixed-contact modulus and its exact limit.

14 September 2026. GPT-6 Astra Pro. **AUTHOR PROOF, unreviewed**, of the
necessary modulus and bounds below. Full (Res_j)/(C_d): **OPEN**.
This continues C3 without setting its new residual factor to a constant.

```
TERMINAL CLAIM: b=0 for all corrected normalized polynomial solutions,
  d>=3, both leading roots. Here m=c=0, b!=0, and contact roots are simple;
  the noncontact roots and their multiplicities are unrestricted.
ESTABLISHED: C3 sections 1--3: original E, exact contact orders, origin
  recurrence, rational T and degree bounds. No pure-contact conclusion
  is applied to a mixed profile.
FIRST GAP: the nonconstant residual S in (2) is not excluded by (8);
  multiple-contact mixed profiles and bc!=0 remain separately open.
FALSIFIER: a full solution violating (6) or (8). The explicit profile
  control below is not a full solution and does not refute C_d.
FORBIDDEN INFERENCES: lambda'=0 when lambda=S/K^2; forgetting K';
  small noncontact degree => full exclusion; a necessary modulus => E=0.
CHECK: check_r3_resj_uniform_astra_c4.py, original square and independent
  derivative oracles; all new equations symbolic in N; no Groebner.
```

## 1. An exact polynomial residual survives the C3 saturation

Assume a full solution with m=c=0,b!=0. Write

    q=y^k H K, k>=2, H,K monic, H(0)K(0)!=0,
    gcd(H,K)=1, H squarefree, deg H=n>=1, deg K=t.

H contains exactly the contact roots. The roots of K are noncontacts,
including both regular A-values and simple A-roots. The hypothesis that
contacts are simple as roots of q is explicit; it is not asserted for
all mixed systems. Put N=2k-1 and d=k+n+t. C3's delta and Z give

    Z=(A-3q^2/4)/y=H^3 U,
    deg U=N-n+2t, U(0)=b/H(0)^3!=0.                      (1)

The degree is exact: the leading coefficient of A cannot be 3/4 by the
original leading equation. The origin and contact orders imply

    Z'=y^(N-1) H^2 S,
    3H'U+HU'=y^(N-1)S,
    deg S=2t, gcd(H,S)=gcd(H,U)=1.                       (2)

Unlike C3, S is a polynomial and need not be constant.

The first nonzero origin row determines S(0). Write F=A/y,
F=b+f_N y^N+..., g=q^2/y=g_N y^N+..., g_N=H(0)^2 K(0)^2.
The original equation E/y^2 is

    2F^2-4yFF'-2bF-3gF+3g^2/8+3bg/2=0.

Its degree-N row is (2-4N)b f_N-(3/2)b g_N=0. Hence

    S(0)/K(0)^2 = N(f_N/g_N-3/4)
                 = -3N^2/[2(2N-1)] !=0.                 (3)

No division by an unknown coefficient stratum occurs: b, H(0), K(0)
are nonzero hypotheses, and 2N-1!=0 for N>=3.

## 2. The differentiated modulus, with every derivative retained

Use the rational abbreviations

    z=y^N K^2, nu=N+2yK'/K, lambda=S/K^2.

Thus z'=nu z/y, but nu and lambda are generally NOT constants.
Put V=3z/4+HU, so A=yH^2V. The same direct square substitution as C3 gives
E=y^2 H^3 F0, where

    F0=H(2V^2-4yVV'-3zV+3z^2/8)-8yH'V^2-2bU.

Using (2), 4UF0=0 gives the expression (11) of C3 with N replaced by nu
and lambda retained as the rational function above. This manipulation is
an identity in C(y), and all evaluations below are at roots of H where
K, S, U and y are units. No root of K is evaluated through a denominator.

At a root alpha of H the residual equation gives

    4b U(alpha)^2+3lambda(alpha) z(alpha)^3=0.            (4)

Differentiate the residual polynomial identity BEFORE evaluating at alpha.
The derivative of its constant term -6lambda z^3 contributes
-6lambda' z^3 in addition to the C3 expression. Consequently

 42yU'-(63nu+20lambda+3+18y lambda'/lambda)U =0 mod H.

Substitute the definitions, including
lambda'/lambda=S'/S-2K'/K, and clear the units K^2 S. The result is

    H | L,
    L=42yK^2 S U'
       -[(63N+3)K^2 S+90yKK'S+18yK^2 S'+20S^2]U.        (5)

H is squarefree by hypothesis in this checkpoint, so vanishing at all
its roots is exactly this polynomial divisibility, not just radical
containment for an arbitrary multiple-root factor.

The coefficients 90 and 18 are important. Dropping lambda' would instead
leave the wrong coefficient 126 on yK'/K and omit S'/S completely.
The independent checker differentiates with lambda, nu and their jets
free, and only then makes these substitutions.

## 3. A nonzero low-degree obstruction, but not universal emptiness

Equation (3) makes L visibly nonzero. At zero,

 L(0)=-K(0)^2 S(0) U(0)
        *[63N+3+20S(0)/K(0)^2],
 63N+3+20S(0)/K(0)^2=3(32N^2-19N-1)/(2N-1) !=0.         (6)

For N>=3, the quadratic numerator is
230+173(N-3)+32(N-3)^2>0. All other factors are nonzero by (1)--(3).
On the other hand,

    deg L <= deg U+4t=N-n+6t.

Together with H|L this proves the uniform necessary inequality

    2n <= N+6t.                                        (7)

Let s be the number of nonzero roots of K at which A has a simple root
(each counted once, even when its multiplicity in q is larger). C2's pole
classification gives T's denominator degree 2n+s. Its nonzero theta/y
term at infinity and its zero of order at least N-1 at zero imply

    N-s <= 2n <= N+6t,             0<=s<=t.              (8)

At t=0, s=0 and N odd, (8) is impossible. Thh independently recovers
the last stage of C3 for simple contacts using the origin row instead
of its final leading coefficient test. With t>=1 the interval is not empty;
its nonemptiness is not evidence of a full solution either.
For example, when t=1 it leaves only
n in {k-1,k,k+1,k+2}; the k-1 case requires s=1. These are possible degree
labels, not constructed solutions or newly decided degres.

For multiple contact roots, C3's separate count
2 n_c-s_c<=deg(q/y^k) still holds. It does not by itself reduce them to
the simple-contact setting of this checkpoint.

## 4. A control against replacing S by a scalar

Take k=2, H=y^2+1, K=y-2, and

    U=1-3y^2+u y^3,
    q=y^2 H K, A=3q^2/4+yH^3U, b=1,
    S=3u-24y+9u y^2.

Here (1)--(2) and the normalized origin data m=c=0,A'(0)=1 hold
identically, and S is not constant. Choosing u=a-3/4 with either root a
of f_5 gives the correct leading coefficient as well. The H-roots are
contacts while the K-root is not. But E is NOT zero: this is an exact
structural non-solution, not a counterexample to C_d or to (5).
It demonstrates why the derivative factorization, contact orders and
leading equation alone cannot delete S or replace all rows by C3.
The checker evaluates the actual square residual, not just the displayed
factorization, and verifies both leading roots separately.

## 5. Predictions and checking scope

Predictions were the extra 18y lambda'/lambda term, its cleared form (5),
the origin value (3), and nonzero constant term (6). All symbolic
predictions matched. The standalone checker returned 29 PASS, 0 FAIL in
0.314 seconds. The mixed-profile control was predicted NOT to solve
E and does not. No fixed-degree search, Groebner basis, independent review,
repository-wide gate, or status promotion is claimed.

## First gap

The divisibility H|L with L nonzero excludes only the degree range
2n>N+6t; it leaves (8). Proving emptiness of the complete residual equations
on that remaining range is unsupported. In particular, the nonconstant S
is not eliminated by (5), and no valid argument here treats bc!=0.
Full (Res_j)/(C_d) remains OPEN; no genuine solution with b!=0 is claimed.

## Controls

Both leading roots are retained; no y translation or division by m is used.
The b=0 families and the degree-zero arbitrary-b family keep their original
scopes. The generic derivative calculation retains S', K' and every zero
stratum not explicitly excluded by (1)--(3). The C3 derivative-only controls
and the new mixed control fail E and are not promoted. No new perfect-power
or literal-chart transfer is used; the original Abhyankar, zero-Jacobian,
completion, finite-row, near-Keller and extreme-row controls retain the
upstream conditions recorded in the original note and C3.