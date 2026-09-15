# R8-3 continuation: infinity reconstruction in both m strata

**Hypotheses.** Work over C in characteristic zero with the FULL corrected
normalized scalar GGV equation, c=0, b!=0, q monic of integer degree d>=4,
deg A=2d, q(0)=m, q'(0)=0, A(0)=-m^2/4, A'(0)=b, [y^2]A=0.
Both leading roots, both m strata, q_2=0, all other coefficient-zero strata,
and all contact multiplicities are retained. Reconstruction candidates are
NOT assumed to solve the full equation. The infinity theorems also hold
at d>=2 with b=0, as explicitly stated below. All new proofs are
**AUTHOR PROOF**, unreviewed. The arbitrary mixed-sector exclusion is OPEN.

```
TERMINAL CLAIM: exclude every full c=0, b!=0 mixed profile, all d>=4.
ESTABLISHED: reviewed full residual/reconstruction and contact congruence.
NEW: T determines q,m,b,A, including m!=0; explicit finite decoder and
     coefficient-field descent; contact square-class test in both strata.
FIRST GAP: exclude the decoded candidate for every admissible rational T.
FALSIFIER: two monic full lifts with the same T, failure of the decoder,
          or a lost zero-jet/leading-root stratum.
FORBIDDEN: uniqueness => nonexistence; formal series => polynomial lift;
           a nonzero row => nowhere zero; generic nonsquare => all fibres.
CHECK: check_r8_mixed_infinity_rigidity_astra.py; original-square oracle.
```

## 0. Provenance and inputs

Read main 4a7add6104d021c2f2f3b0e903f66d15096b56c9, AGENTS.md, current
PLAN's Route B status, packets/preamble.md, current worker branch list,
and the global-connection handoff. Publication branch:
worker/r8-mixed-infinity-residual-astra-20260916, based on
3b80f6043e1b773409d6b051af81a9a51c19f815. This preserves the earlier
publication plus the minimal-pole-mass and h=2 boundary continuations,
including their reconciliation of current main. Their sector exclusions
are not reproved or used as a universal exclusion here. This checkpoint
publishes the previously delivered plaintext infinity continuation.
No existing note, controller dashboard, main, or max is changed.

Paths below are relative to research/general-pq-carry-20260911/.
[R6] r6-mixed-moment-gpt-6-astra-pro-20260915.md, Lemma 1;
[RF] r6-mixed-moment-full-bounds-gpt-6-astra-pro-20260915.md;
[Review] controller-uniform/reviews/r6-mixed-moment-astra-opus.md;
[C1] r3-resj-uniform-astra-c1-20260914.md, Theorem 3.1 and (4)-(9);
[C2] r3-resj-uniform-astra-c2-20260914.md, section 1;
[GC] r7-ggv-global-divisor-connection-gpt-6-astra-pro-20260915.md;
[Parallel] r8-mixed-full-residual-gpt-6-astra-pro-20260916.md, sections 1-3,
read on worker/r8-mixed-full-residual-gpt-6-astra-pro-20260916.

[GC] already proves T-only field descent for m=0 by rational-connection
uniqueness; its First gap explicitly leaves m!=0 descent unproved. We cite
that result and supply a different, infinity-based argument covering both
strata. Its connection and m=0 norm proofs are not repeated. The delayed
CRT controls and [Parallel]'s stopping bound remain valid and are not
reproved or mistaken for an arbitrary-profile exclusion.

Use the ORIGINAL square residual

    B0=mq/4-by/6,
    E=6(A-q^2/4+B0)^2-4yAA'-6B0^2+byq^2,
    C=q^2-2mq+4by, R=1-2yT, A=C/(4R),
    L_T(V)=V'-6yT^2 V,
    F=L_T(A)-b(1+3yT)+(3/2)mqT.                         (1)

[R6] gives E=-4AyF on reconstruction. [C2] gives

    T=theta/y+O(y^-2), 3theta^2=d,
    r=1-2theta !=0, a=lc(A)=1/(4r).                     (2)

Thus theta and r are nonzero at BOTH leading roots. These are reviewed
inputs, not new obstructions. Throughout, [y^j]_infty denotes a Laurent
coefficient AT INFINITY, never a Taylor coefficient at the origin.

## 1. Rigidity for fixed T, now including m!=0

**Theorem 1.** Fix rational T as in (2), with d>=2. There is at most one
triple (q,m,b), with q monic of degree d and m=q(0), for which reconstructed
A in (1) satisfies F=0. This assertion even allows rational A and b=0.
It does not assert existence. In particular it applies to every full
polynomial lift in either m stratum, with no assumption on q_2.

Proof. Suppose there are two such triples, indexed 1,2, and put
z_i=q_i-m_i. These are monic degree-d polynomials with constant term zero.
If z_1-z_2 is nonzero, let its degree be j, 1<=j<d, and leading
coefficient e!=0. The exact reconstruction difference is

 A_1-A_2=(z_1^2-z_2^2-(m_1^2-m_2^2)+4(b_1-b_2)y)/(4R).

Its leading term is e*y^(d+j)/(2r). Since 6yT^2=2d/y+O(y^-2),
L_T(A_1-A_2) has leading term (j-d)e*y^(d+j-1)/(2r), nonzero.
But subtracting F_1=F_2=0 expresses it as

 (b_1-b_2)(1+3yT)-(3/2)T(m_1q_1-m_2q_2),

whose degree at infinity is at most d-1. Since d+j-1>=d, this is
impossible. Hence z_1=z_2=z.

Now A_1-A_2 has degree at infinity at most 1, so its L_T-image has
degree at most zero. If m_1!=m_2, the right side just displayed has
the nonzero term -(3/2)theta(m_1-m_2)y^(d-1); this is impossible for
d>=2. Thus m_1=m_2 and q_1=q_2.

Finally A_1-A_2=(b_1-b_2)y/R. A difference in b would require

    L_T(y/R)=1+3yT.

Their constant coefficients at infinity differ by

    (1-2d)/r-(1+3theta)=-theta/r !=0.                  (3)

Therefore b_1=b_2, proving uniqueness. No root of q, lower coefficient,
m, or b was divided out. Monicity is essential: the scalar scaling
(q,m,A,b)->(lambda q,lambda m,lambda^2 A,lambda^2 b) preserves T and
scales E by lambda^4, but destroys monicity unless lambda=1. QED.

## 2. Explicit decoder and coefficient-field descent

Let K be the coefficient field of reduced rational T, containing Q.
Then theta,r,a belong to K. Put t=1/y and

    tau(t)=T(1/t)/t, R_t=1-2tau(t), tau(0)=theta.

Define u(t) in K[[t]], u(0)=1, by

    t u'=(2d-6tau^2)u,
    u_n=-(6/n) sum_(i=1)^n [t^i](tau^2) u_(n-i).        (4)

There is no constant obstruction because 6theta^2=2d. All denominators
n are nonzero in characteristic zero. Define w(t), w(0)=1, by

    w(t)^2=(R_t/r)u(t),
    W(y)=y^d w(1/y), w(t)=sum_(n>=0) w_n t^n.          (5)

The square-root recursion divides only by 2, not by a lower jet.
Let W_+=sum_(n=0)^(d-1) w_n y^(d-n) be the STRICTLY positive part.

**Theorem 2.** Every full lift in Theorem 1 has

    m_T=-(theta/r)w_d, q_T=W_+ + m_T.                  (6)

Set Aflat=(q_T^2-2m_T q_T)/(4R). Its source coefficient is

    b_T=(r/theta)[y^0]_infty
                    (L_T(Aflat)+(3/2)m_T q_T T).       (7)

Consequently q,m,b lie in K and A lies in K(y). If A is polynomial,
then A belongs to K[y]. This is T-only descent for BOTH m strata,
including q_2=0. Formulae (4)-(7) require at most coefficients through
 t^(2d-1) of tau, hence give a finite exact procedure for a fixed T.

Proof. Define Omega=a*y^(2d)u(1/y). Equation (4) says exactly
L_T(Omega)=0; (5) says W^2=4R Omega. The normalized leading coefficient
of A equals that of Omega. The full equation gives

 L_T(A-Omega)=b(1+3yT)-(3/2)m qT,

with right side of degree at infinity at most d-1. On a Laurent term
v*y^j with j<2d, L_T has leading term (j-2d)v*y^(j-1). Thus all
coefficients of A-Omega above degree d vanish, and its degree-d
coefficient is (3m theta)/(2d). This remains true at m=0.

With z=q-m, reconstruction now gives

 z^2-W^2=4R(A-Omega)+m^2-4by
        =(6r m theta/d)y^d+O(y^(d-1)).

Since z+W=2y^d+O(y^(d-1)), formal division yields

    z-W=3r m theta/d+O(y^-1)=r m/theta+O(y^-1).

The positive coefficients of z therefore equal W_+. Since z(0)=0,
its constant comparison is -w_d=r m/theta, proving (6).

For the source coefficient, A=Aflat+b*y/R, so the full F is

 L_T(Aflat)+(3/2)m qT
             +b{L_T(y/R)-(1+3yT)}.

Taking the constant coefficient at infinity and using (3) proves (7).
The recursions lie in K and prove field descent explicitly; there is
no appeal to algebraic closure, generic specialization, or an unproved
fixed-field statement. Polynomiality of a rational function over K
is decided by division in K[y], proving the last assertion. QED.

These formulae are necessary, NOT sufficient. In general the decoded
candidate still has nonzero F coefficients at degrees d-2,...,1 or at
negative degrees, or fails q_T'(0)=0 or polynomiality. The checker
constructs such failed candidates rather than labeling the decoder an
emptiness certificate. No degree-independent origin prefix is used.

## 3. A complete fixed-T test and the two-stratum contact square class

Write T=N/P in lowest terms with P monic. For a target profile, T=O(y^2)
at zero, P(0)!=0, deg P=ell>=3, deg N=ell-1. Set D=P-2yN.
Then D(0)=P(0), lc(D)=r and gcd(D,yP)=1, directly from gcd(P,N)=1.

**Corollary 3.1 (fixed-T decision).** Decode q_T,m_T,b_T by (4)-(7).
The exact remaining tests for a full target solution are

    b_T!=0, q_T'(0)=0,
    rem_D(q_T^2-2m_T q_T)=-4b_T y,
    E(q_T,(q_T^2-2m_T q_T+4b_T y)P/(4D),m_T,b_T)=0.     (8)

The last line is the WHOLE original polynomial residual. The tests are
equivalent to existence of a normalized scalar lift of this particular T.

Proof. Necessity follows from Theorem 2 and polynomiality: gcd(D,P)=1
forces D|C. As ell>=3, the remainder of 4b_T y is itself, giving the
third test without discarding any zero coefficient. Conversely these
tests make A polynomial of degree 2d with leading coefficient 1/(4r).
Since q_T(0)=m_T, q_T'(0)=0 and R=1+O(y^3), reconstruction gives
A(0)=-m_T^2/4, A'(0)=b_T, [y^2]A=0. The final test is exactly the
full equation. This proves the scalar equivalence, not a new chart
or JC2 dictionary. QED.

This is one deterministic candidate per T, NOT a proof that every T is
rejected. It also shows polynomiality alone, after q_T is known, would
fix b as minus one quarter of the linear remainder coefficient.

**Corollary 3.2 (contact square class in both strata).** Suppose the
decoded candidate is a full solution with b!=0. In the reviewed contact
notation P=H^2 S, H carries full contact multiplicities and S is the
squarefree simple-A factor. Then H,S lie in K[y], and

    -2b_T S/(3N) is a square in (K[y]/(H))^*,
    (-2b_T/3)^h Res(H,S)/Res(H,N) is in K^{*2}, h=deg H. (9)

Proof. Squarefree decomposition of P over K identifies the even pole
multiplicities with H^2 and multiplicity one with S; [C2] guarantees
that there are no other pole types. Thus H,S are over K, including
nonreduced H. Let v=q_T/H, a polynomial over K and a unit modulo H.
The reviewed [C1] congruence, reduced modulo H, gives
3v^2 U=-2b_T, while N=US modulo H. Since N,S are units there,

    v^2=-2b_T S/(3N) mod H.

Taking the determinant of multiplication in K[y]/(H) gives (9), with
norm(v)=Res(H,v). This argument retains nilpotent directions and does
not replace divisibility by distinct-root vanishing. QED.

At a contact alpha of multiplicity e, the equivalent leading-value test
is -2b_T/(3t_(alpha,2e))=([ (y-alpha)^e ]q_T)^2 in K(alpha), where
t_(alpha,2e) is T's top principal-part coefficient. All these tests are
in the ACTUAL coefficient field. They do not exclude a generic complex
profile simply because a symbolic norm is generically nonsquare.

## 4. Verification, attempted closure, and prediction record

The checker builds the original square with A=CP/(4D), differentiating
that rational reconstruction independently. It verifies 24D^3 E and
4PD^2 F as separate polynomials, then their relation. The explicit
Omega decoder is checked against a second algorithm that solves the
high ORIGINAL-square rows by exact coefficient elimination, followed
by the constant F row. This second algorithm uses no Omega or w.

Publication replay: 167 PASS, 0 FAIL in 14.664 seconds. The earlier
normal replay took 10.910 seconds; optimized Python passed in 11.237 s.
Both roots are tested over Q(sqrt(3)) at d=4 and over Q at d=12,48;
nonreal coefficient profiles use Q(i); repeated contact poles and zero
T jets are retained. The d=11 tests are explicitly over F_101 with
 theta=24,77: finite-field regressions only, NOT characteristic-zero
emptiness certificates. The all-degree assertions rest on the proofs.
The genuine d=3 family q=y^3+m,A=-q^2/4,b=0 is recovered over Q and Q(i),
including its m!=0,q_2=0 stratum; homogeneous b=0 solutions retain both roots.

The two rational CRT profiles T=4y^2/((y-1)^2(y+1)) and
T=4y^2/((y-1)^2(y-1/3)) give q_T'(0)!=0 by exact rational computation,
so (8) rejects every full lift at those fixed profiles, in BOTH m strata.
They were already excluded by [RF]'s degree bounds; these are independent
calibrations of the new test, not newly viable profiles or uniform closure.

Execution deviations: the first checker, with a large Q(sqrt(33))
d=11 regression, exceeded the 45-second tool cap; a 20-second diagnostic
localized the cost. That non-load-bearing regression was replaced by
the explicitly labeled F_101 regression. One intermediate finite-field
parameter was incompatible with 3theta^2=11 and was rejected by the
input guard; the corrected roots were computed exactly, not assumed.
No mathematical identity failed. No rational Groebner basis, heavy CAS,
repository-wide gate or independent referee is claimed.

The attempted universal continuation stops at (8)-(9): the rational T
coefficients remain free, the pole mass is unbounded, and neither the
marked-derivative test nor the contact norm is proved to fail everywhere.
The earlier delayed-origin CRT families still pass arbitrary prefixes;
this theorem does not change that fact. Rigidity of an individual fibre
cannot be substituted for emptiness of the whole parameter space.

## First gap

Prove that no admissible rational T with arbitrary mixed divisor passes
ALL of (8), or obtain a valid uniform obstruction from the remaining
full residual. The m!=0 descent gap identified in [GC] is discharged
by Theorems 1-2 at AUTHOR PROOF scope, but R8-3, (Res_j), and B16 are not.

## Controls

Monicity is used explicitly and its scalar-scaling control is checked.
Both leading roots and every zero-jet/m stratum remain present. The
b=0 homogeneous and genuine d=3 families survive; the arbitrary-b
degree-zero family is outside d>=2. The CRT controls are rejected only
by actual failed equations, never by uniqueness or a finite prefix.
Abhyankar's pair, triangular automorphisms, Jacobian-zero compositions,
the completion f+alpha*w, Max's finite-row family, the (32,48) near-Keller
pair, and the extreme-row control have no new chart-to-scalar map here.
No chart transfer, descent, leading perfect-power, or chart-row claim is
made, so these controls remain outside this scalar theorem, not excluded
by it. The checker does not claim to instantiate those missing maps.
