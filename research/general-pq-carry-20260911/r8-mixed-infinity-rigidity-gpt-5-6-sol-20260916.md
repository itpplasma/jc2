# R8-3 continuation: infinity reconstruction in both m strata

**Hypotheses.** Work over C in characteristic zero with the FULL corrected normalized scalar GGV equation, c=0, b!=0, q monic of integer degree d>=4, deg A=2d, q(0)=m, q'(0)=0, A(0)=-m^2/4, A'(0)=b, [y^2]A=0. Both leading roots, both m strata, q_2=0, all other coefficient-zero strata, and all contact multiplicities are retained. Reconstruction candidates are NOT assumed to solve the full equation. The infinity theorems below also hold at d>=2 with b=0. Status: **AUTHOR PROOF**, unreviewed. Arbitrary mixed-sector exclusion remains OPEN.

```text
TERMINAL CLAIM: exclude every full c=0, b!=0 mixed profile, all d>=4.
ESTABLISHED: reviewed full residual/reconstruction and contact congruence.
NEW: T determines q,m,b,A, including m!=0; explicit finite decoder and
     coefficient-field descent; contact square-class test in both strata.
FIRST GAP: exclude the decoded candidate for every admissible rational T.
FALSIFIER: two monic full lifts with the same T, decoder failure, or a lost
          zero-jet/leading-root stratum.
FORBIDDEN: uniqueness => nonexistence; formal series => polynomial lift;
           a nonzero row => nowhere zero; generic nonsquare => all fibres.
CHECK: check_r8_mixed_infinity_rigidity_astra.py; original-square oracle.
```

## 0. Inputs

Read current `main` (4a7add6104d021c2f2f3b0e903f66d15096b56c9), `AGENTS.md`, current `PLAN.md`, packets preamble, worker branches, and the R7 global-connection handoff. This continuation is delivered on `worker/r8-mixed-full-residual-gpt-5-6-sol-20260916` and does not edit another lane's files.

Paths below are relative to `research/general-pq-carry-20260911/`: [R6] `r6-mixed-moment-gpt-6-astra-pro-20260915.md`, Lemma 1; [RF] `r6-mixed-moment-full-bounds-gpt-6-astra-pro-20260915.md`; [C1] `r3-resj-uniform-astra-c1-20260914.md`, Theorem 3.1; [C2] `r3-resj-uniform-astra-c2-20260914.md`, section 1; [GC] `r7-ggv-global-divisor-connection-gpt-6-astra-pro-20260915.md`; [Parallel] `r8-mixed-full-residual-gpt-6-astra-pro-20260916.md`.

Use the ORIGINAL square residual

    B0=mq/4-by/6,
    E=6(A-q^2/4+B0)^2-4yAA'-6B0^2+byq^2,
    C=q^2-2mq+4by, R=1-2yT, A=C/(4R),
    L_T(V)=V'-6yT^2 V,
    F=L_T(A)-b(1+3yT)+(3/2)mqT.                         (1)

[R6] gives `E=-4AyF` on reconstruction. [C2] gives

    T=theta/y+O(y^-2), 3theta^2=d,
    r=1-2theta !=0, a=lc(A)=1/(4r).                    (2)

Thus theta and r are nonzero at BOTH leading roots.

## 1. Rigidity for fixed T, including m!=0

**Theorem 1.** Fix rational T as in (2), d>=2. There is at most one triple `(q,m,b)`, q monic degree d and m=q(0), for which reconstructed A in (1) satisfies F=0. Rational A and b=0 are allowed. No assumption on q_2 is used.

**Proof.** Suppose two triples exist. Put `z_i=q_i-m_i`. If `z_1-z_2` has degree `j`, `1<=j<d`, leading coefficient e, then

    A_1-A_2=(z_1^2-z_2^2-(m_1^2-m_2^2)+4(b_1-b_2)y)/(4R)

has leading term `e y^(d+j)/(2r)`. Since `6yT^2=2d/y+O(y^-2)`, `L_T(A_1-A_2)` has nonzero leading term `(j-d)e y^(d+j-1)/(2r)`. But subtraction of `F_1=F_2=0` expresses it as

    (b_1-b_2)(1+3yT)-(3/2)T(m_1q_1-m_2q_2),

whose infinity degree is at most d-1, contradiction. Hence `z_1=z_2`.

Now `A_1-A_2` has infinity degree at most 1. If `m_1!=m_2`, the same right side has nonzero term `-(3/2)theta(m_1-m_2)y^(d-1)`, impossible for d>=2. Thus m and q agree. Finally `A_1-A_2=(b_1-b_2)y/R`. A nonzero b difference would require `L_T(y/R)=1+3yT`, but their constant coefficients at infinity differ by

    (1-2d)/r-(1+3theta)=-theta/r !=0.                  (3)

So b also agrees. No root, m, b, or lower q jet was divided out. Monicity is load-bearing: the scalar scaling `(q,m,A,b)->(lambda q,lambda m,lambda^2 A,lambda^2 b)` preserves T and scales E by lambda^4. QED.

## 2. Explicit decoder and coefficient-field descent

Let K be the coefficient field of reduced rational T. Put t=1/y and

    tau(t)=T(1/t)/t, R_t=1-2tau(t), tau(0)=theta.

Define `u(t)` by

    t u'=(2d-6tau^2)u, u(0)=1,
    u_n=-(6/n) sum_(i=1)^n [t^i](tau^2) u_(n-i).       (4)

Define `w(t)`, w(0)=1, by

    w(t)^2=(R_t/r)u(t),
    W(y)=y^d w(1/y), w(t)=sum_(n>=0) w_n t^n.         (5)

The square-root recursion divides only by 2. Let `W_+` be the strictly positive polynomial part of W.

**Theorem 2.** Every full lift has

    m_T=-(theta/r)w_d,   q_T=W_+ + m_T.                (6)

Set `Aflat=(q_T^2-2m_T q_T)/(4R)`. Then

    b_T=(r/theta)[y^0]_infty
           (L_T(Aflat)+(3/2)m_T q_T T).                (7)

Therefore q,m,b belong to K; A belongs to K(y), and if A is polynomial then A lies in K[y]. This is T-only descent for BOTH m strata, including q_2=0. Only finitely many inverse coefficients are required.

**Proof.** Let `Omega=a y^(2d)u(1/y)`. Equation (4) gives `L_T(Omega)=0`; (5) gives `W^2=4R Omega`. The full equation gives

    L_T(A-Omega)=b(1+3yT)-(3/2)m qT,

whose infinity degree is <=d-1. On `v y^j`, j<2d, the leading action of L_T is `(j-2d)v y^(j-1)`. Hence all coefficients of `A-Omega` above d vanish and its degree-d coefficient is `3m theta/(2d)`.

With z=q-m,

    z^2-W^2=4R(A-Omega)+m^2-4by
           =(6r m theta/d)y^d+O(y^(d-1)).

Since `z+W=2y^d+O(y^(d-1))`, formal division gives

    z-W=3r m theta/d+O(y^-1)=r m/theta+O(y^-1).

Thus the positive coefficients of z equal W_+. The constant comparison `z(0)=0` gives `-w_d=r m/theta`, proving (6). Finally `A=Aflat+b y/R`; taking the constant infinity coefficient of F and using (3) gives (7). All recursions lie in K. QED.

The decoder is necessary, not sufficient: the unique candidate can fail q'(0)=0, polynomiality, lower F rows, or the original E.

## 3. Complete fixed-T test and two-stratum contact square class

Write `T=N/P` in lowest terms with P monic, P(0)!=0, deg P=ell>=3, deg N=ell-1. Set `D=P-2yN`; then `D(0)=P(0)`, `lc(D)=r`, and `gcd(D,yP)=1`.

**Corollary 3.1 (fixed-T decision).** Decode q_T,m_T,b_T. The exact remaining tests are

    b_T!=0, q_T'(0)=0,
    rem_D(q_T^2-2m_T q_T)=-4b_T y,
    E(q_T,(q_T^2-2m_T q_T+4b_T y)P/(4D),m_T,b_T)=0.   (8)

They are equivalent to existence of a normalized scalar lift of this particular T. Necessity is immediate from Theorem 2 and polynomiality; conversely they make A polynomial with correct degree, leading coefficient and marked origin jets, while the last line is the WHOLE original residual. QED.

**Corollary 3.2 (contact square class, both strata).** Suppose the decoded candidate is a full solution with b!=0. In the reviewed contact notation `P=H^2 S`, where H carries full contact multiplicities and S is the squarefree simple-A factor. Then H,S lie in K[y] and

    -2b_T S/(3N) is a square in (K[y]/(H))^*,
    (-2b_T/3)^h Res(H,S)/Res(H,N) in K^{*2}, h=deg H. (9)

**Proof.** Squarefree decomposition of P over K identifies the even pole multiplicities with H^2 and multiplicity one with S. Let `v=q_T/H`, a unit modulo H. The reviewed [C1] congruence gives `3v^2 U=-2b_T` mod H, while `N=US` mod H. Thus `v^2=-2b_T S/(3N)` in the possibly nonreduced algebra K[y]/(H). Taking the determinant of multiplication gives the resultant norm identity. Nilpotent directions are retained. QED.

At a contact alpha of multiplicity e, equivalently

    -2b_T/(3 t_(alpha,2e)) = ([ (y-alpha)^e ]q_T)^2

in K(alpha). These tests must be applied in the ACTUAL coefficient field; generic nonsquareness is not an all-specialization theorem.

## 4. Verification and remaining gap

The checker constructs the original square with `A=CP/(4D)` and separately differentiates the reconstructed A. It checks `24D^3E` and `4PD^2F` independently and their exact syzygy. A second decoder solves the high ORIGINAL-square rows by coefficient elimination, followed by the constant F row, and agrees with (4)-(7).

Final replay: **167 PASS, 0 FAIL** under the 55-second cap. Tests retain both leading roots, Q(sqrt(3)) data, Q(i) profiles, repeated contact poles, zero low T jets, finite-field d=11 regressions explicitly labelled as controls, the genuine d=3 m!=0 q_2=0 b=0 family, and homogeneous b=0 survivors. The rational d=48 CRT profiles beta=-1 and beta=1/3 fail the exact q_T'(0)=0 test. They were already excluded by reviewed degree bounds; this is an independent decoder calibration.

The universal continuation stops at (8)-(9): the rational T coefficients remain free, pole mass is unbounded, and neither marked derivative nor contact norm is proved to fail everywhere. Fibre rigidity cannot be substituted for emptiness of the whole T-parameter space.

## First gap

Prove that no admissible rational T with arbitrary mixed divisor passes ALL of (8), or obtain a valid uniform obstruction from the remaining full residual. The m!=0 T-only descent gap in [GC] is discharged at AUTHOR PROOF scope; R8-3, (Res_j), B16 and JC2 remain OPEN.

## Controls

Monicity and scalar scaling are explicit. Both leading roots and all zero-jet/m strata remain present. The b=0 homogeneous and genuine d=3 families survive. CRT controls are rejected only by actual failed equations, never uniqueness or a finite prefix. Abhyankar, triangular, zero-Jacobian, completion, finite-row, (32,48), and extreme-row controls have no new chart-to-scalar map here; no chart transfer or perfect-power inference is made.
