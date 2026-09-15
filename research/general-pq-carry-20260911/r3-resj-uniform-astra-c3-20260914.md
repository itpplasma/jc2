Route (B), continuation C3: the entire pure-contact sector is empty.

14 September 2026. GPT-6 Astra Pro. **AUTHOR PROOF, unreviewed**, of the
sector theorem below. The unrestricted (Res_j)/(C_d) assertion is **OPEN**.
Parent: `6cb3e20e5b74631b69f4a98fafc7191606dccc38` (C2).

```
TERMINAL CLAIM: b=mu2=0 for every corrected normalized polynomial GGV
  solution, every d>=3, both leading roots. This checkpoint proves that
  b!=0,c=0 cannot have every nonzero root of q of contact type.
ESTABLISHED: the corrected square equation and five initial conditions;
  C2 section 1's rational T, its infinity coefficient and origin bound.
  The contact order and origin recurrence are also derived below.
FIRST GAP: bc!=0; and c=0 with both contact and noncontact nonzero roots.
FALSIFIER: a full normalized pure-contact solution, not a solution of
  the contact jets or of the derivative equation alone.
FORBIDDEN INFERENCES: pure-contact => arbitrary contact; roots => ideal
  divisibility before squarefreeness is proved; dropping either leading
  root; finite degree checks => the uniform theorem; y translations.
CHECK: check_r3_resj_uniform_astra_c3.py. Original square-equation oracle,
  independent differentiation, quotient-ring checks with generic jets,
  exact leading obstruction, surviving and failed-mechanism controls.
```

## 1. System and the new theorem

Use m=mu3, b=mu2, c=[y^2]A, q monic of degree d>=3, deg A=2d, with

    q(0)=m, q'(0)=0, A(0)=-m^2/4, A'(0)=b,
    mu1=-mc/3, mu0=bc/3.

The corrected last initial condition is m A''(0)=-6mu1. Set

    B=mq/4-by/6,
    E=6(A-q^2/4+B)^2-4yAA'-6B^2+byq^2-3mu1 y^2q+6mu0 y^3. (1)

Write a=[y^(2d)]A. Its leading equation is

    f_d(a)=(6-8d)a^2-3a+3/8=0.                            (2)

We assume b!=0,c=0 throughout the theorem; thus mu1=mu0=0.
A **contact** is a nonzero root alpha of q, of multiplicity e, at which
ord_alpha A=2e. Simple roots of A at roots of q are NOT contacts.

**Theorem.** No solution of (1) and all corrected initial conditions has
b!=0,c=0 and every nonzero root of q a contact. This holds for every d,
every multiplicity and coefficient stratum, and both roots of (2).

For m!=0 this is immediate: q^2 divides A, so A=a q^2 and
A'(0)=2a q(0)q'(0)=0, a contradiction. The rest proves the m=0 case.
In particular it does not infer that m=0 merely from b!=0.

Put

    q=y^k H, H(0)!=0, k>=2, n=deg H, d=k+n.

The case H constant is also covered: the rational function below would
have no finite pole and would vanish at infinity, contradicting (3).

## 2. Three exact consequences of the full equation

From C2 section 1, using the polynomial reconstruction of the original
four bracket rows, the rational function

    T=q'/q-2y q0'/q^2 = (1-(q^2+4by)/(4A))/(2y)

has no finite poles except at nonzero roots of q, and

    T=theta/y+O(y^-2), theta=1/2-1/(8a), theta^2=d/3!=0.    (3)

At a contact of multiplicity e it has a pole of exact order 2e:
its leading principal part is that of -2b/(3q^2). These facts use
E=0 and reconstruction, not just the local leading form of q.

For completeness, the origin and contact orders needed below have
short proofs directly from (1). Write A=yF. The equation divided by y^2 is

    2F^2-4yFF'-2bF-3(q^2/y)F+3q^4/(8y^2)+3bq^2/(2y)=0.

If F-b had first order j with 1<=j<2k-1, that row would have nonzero
coefficient (2-4j)b. Consequently

    A=by+O(y^(2k)), T=O(y^(2k-2)).                        (4)

The latter follows also by substituting into the displayed formula for T.

Now set delta=A-3q^2/4. Direct expansion of (1) at m=c=0 is

 E=-2by delta+(3/2)q^3(q-3yq')+6delta^2-4y delta delta'
                 +(6q^2-6yqq')delta-3yq^2delta'.          (5)

At a contact, the order-2e coefficient first forces A/q^2=3/4.
Thus ord delta>2e. Every term involving delta other than -2by delta
then has strictly higher order than delta. The nonzero source in (5)
has order 4e-1, with leading coefficient
-(9/2) alpha e ([z^e]q(alpha+z))^4. Therefore

    ord_alpha delta=4e-1.                               (6)

This is a multiplicity argument for arbitrary e, not a simple-root test.

## 3. Derivative-degree saturation removes all multiple roots

Put Z=delta/y. By (4),

    Z=b+O(y^(2k-1)),       deg Z<=2d-1.

Let the distinct roots of H have multiplicities e_1,...,e_s, so
sum e_i=n. Under the pure-contact hypothesis, (6) says that Z' has
order 4e_i-2 at each of these roots, and order at least 2k-2 at zero.
It is not the zero polynomial: Z(0)=b!=0 whereas Z vanishes at H's roots.
The degree bound for Z' gives

    (2k-2)+sum_i(4e_i-2) <= 2d-2,
    4n-2s <= 2n, so n<=s.

Since s<=n, equality holds: every e_i=1. Thus H is squarefree, all
orders and the degree bound saturate, and for a nonzero scalar lambda,

    Z'=lambda y^(2k-2) H^2.                              (7)

Also H^3 divides Z. Write

    N=2k-1>=3,  Z=H^3 U,  z=y^N,
    3H'U+HU'=lambda y^(N-1),
    deg U=N-n,  U(0)!=0, gcd(H,U)=1.                     (8)

The gcd statement follows from (7) at a root of H, since H(0)!=0.
There is no discarded integration constant: U(0)=b/H(0)^3.

We require one further degree inequality, not a genericity assumption.
The reduced denominator of T is exactly H^2 by its contact pole orders.
By (3) its numerator has degree 2n-1; by (4) it vanishes to order at
least 2k-2 at zero. Therefore 2n-1>=2k-2 and n>=k. In particular

    0<=deg U=N-n<=k-1<n=deg H.                            (9)

## 4. Differentiating the residual equation gives a smaller modulus

Set V=3z/4+HU, so A=yH^2V. Substitute this into the ORIGINAL equation (1).
It gives E=y^2 H^3 F, where

 F=H(2V^2-4yVV'-3zV+3z^2/8)-8yH'V^2-2bU,
 V'=3N z/(4y)+H'U+HU'.                                  (10)

Multiplying by 4U and using (8), F=0 implies

 K=8H^3U^3
  +H^2 z(-12N U^2-16lambda U^2+8yUU')
  +H z^2(-9NU-20lambda U-3U+6yU')
   -8bU^2-6lambda z^3.                                  (11)

This step need not divide by U. The exact polynomial identity is

 K-4UF=2y(2HU+z)(4HU+3z)(3H'U+HU'-lambda z/y).

All appearances of z/y mean y^(N-1), which is polynomial.

Reduce (11) at a root alpha of H. Since U(alpha) and alpha are nonzero,

    4bU(alpha)^2+3lambda alpha^(3N)=0.                   (12)

Differentiate the polynomial identity K=0 and then evaluate at alpha.
Use (8) for H'(alpha), (12) for b, and z'=N z/y. Direct collection gives

 0=lambda alpha^(3N)/(3 alpha U(alpha))
             *[42 alpha U'(alpha)-(63N+20lambda+3)U(alpha)]. (13)

For clarity, before these substitutions K=-2P+H C1+H^2 C2+8H^3U^3,
where P=4bU^2+3lambda z^3 and
C1=z^2[-9NU-20lambda U-3U+6yU']. Thus K' at H=0 is -2P'+H'C1;
this gives (13) without differentiating an identity in a quotient ring.

H is squarefree by section 3, so (13) proves polynomial divisibility:

    H | 42yU'-(63N+20lambda+3)U.

Its right side has degree at most deg U<deg H by (9). It is therefore zero.
At y=0, U(0)!=0 forces 63N+20lambda+3=0. Then U'=0. Write U=u!=0.
From degrees in (8), n=N; its leading coefficient gives lambda=3N u.
Consequently

    u=-(21N+1)/(20N),
    d=(3N+1)/2,  a=3/4+u=-(6N+1)/(20N).                 (14)

But direct substitution in the mandatory leading equation (2) yields

 f_d(a)=-(9N+1)(24N^2-27N-1)/(200N^2) !=0.               (15)

Indeed 24N^2-27N-1=134+117(N-3)+24(N-3)^2>0 for N>=3.
This contradiction proves the theorem. Both leading roots are covered:
no root was selected or divided out before (15).

## 5. What this removes, and what it does not

Combining this theorem with C1's separated-sector exclusion, any remaining
b!=0,c=0 solution must have a MIXTURE of contact and noncontact nonzero
roots of q. No assertion excludes this mixture here. For m=0 the theorem
covers arbitrary H and arbitrary initial multiplicities, not only C2's
binomial H=y^ell+h or a bounded-degree list.

The derivative argument also gives a necessary bound for a mixed system.
If q=y^k H, deg H=n, and contact roots have total multiplicity n_c and
number s_c, the same count in section 3 gives

    2 n_c-s_c <= n.                                     (16)

Equality would force the corresponding derivative factorization; strict
inequality leaves a nonconstant residual factor, so lambda in (7) is no
longer a scalar. The degree comparison in (9)--(13) does NOT then follow.

## 6. Predictions and failed mechanisms

The exact predictions for this checkpoint were the origin/contact orders,
saturation (7), the modulus (13), and nonvanishing (15). The symbolic
computations matched. A first exploration keeping the predecessor's W
term also produced a valid modulus but not a contradiction: its degree
increases with the contact pole mass. It cannot inherit C1's smaller
separated-sector bound. No inference setting W=0 was made.

One exploratory symbolic simplification exceeded a 45-second command cap;
that run yielded no result and was replaced by expansion of the already
computed polynomial. The claimed checker is standalone and capped at 55 s.
The standalone checker returned 52 PASS, 0 FAIL in 0.425 seconds.
No fixed-degree solution search or Groebner computation supports the proof.
No independent review, repository-wide gate, or status promotion is claimed.

## First gap

Exclude bc!=0 on the complete normalized polynomial system, and exclude
c=0 with mixed contact/noncontact roots. In the mixed case, the residual
factor of Z' is not constant, and differentiating (11) acquires additional
terms. Neither those terms nor the bc!=0 equations have been eliminated
in this checkpoint. The full (Res_j)/(C_d) theorem remains OPEN.

## Controls

The b=0 homogeneous solutions at both leading roots and the d=3 GGV family
survive. The arbitrary-b degree-zero family remains outside d>=3. GGV's
mu0=2 equation-only example fails the marked initial value. No y translation
or division by m is used. All multiplicities are retained until the degree
argument PROVES squarefreeness. The derivative identity alone is not treated
as the full equation: the final contradiction uses (10)--(15) from E.
The original two-row contact non-solution remains outside the full system.
Abhyankar's J(C,D)=C and the zero-Jacobian compositions do not satisfy the
normalized input; no perfect-power inference or new chart transfer is used.
The original completion, finite-row, near-Keller/J_11 and extreme-row/row-2
controls retain their upstream exclusions. Integration constants and lower
modes remain those of the reviewed complete dictionary, not removed here.
