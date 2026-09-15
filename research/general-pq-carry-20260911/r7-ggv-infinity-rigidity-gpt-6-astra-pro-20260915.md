# R7 continuation: infinity rigidity and a root-free global obstruction

15 September 2026. GPT-6 Astra Pro. **AUTHOR PROOF, unreviewed.**
New scope: T-only reconstruction, coefficient-field descent and an exact
root-free finite presentation in BOTH m strata. Arbitrary c=0,b!=0 sector
emptiness is **NOT proved**. No B16 or unrestricted JC2 promotion follows.
Here c means [y^2]A, NOT the miner's variable c=m.

```text
TERMINAL CLAIM: exclude every normalized polynomial scalar GGV solution
  with c=0,b!=0,d>=3, arbitrary complex coefficients and multiplicities.
ESTABLISHED: corrected square E, normalized infinity data, R6 exact syzygy.
NEW CHECKPOINT: a half-connection jet determines q AND m from T alone;
  one rational scalar beta_T determines b and its differential detects
  the remaining residual; polynomiality of A then follows automatically.
FIRST GAP: no proof that u_1=0 and d(beta_T)=0 force beta_T=0 for every T.
FALSIFIER: a failed identity, a full normalized lift different from the
  canonical reconstruction, or a rational pole in the converse's A.
FORBIDDEN: real-root assumptions; homogeneous uniqueness => emptiness;
  interpreting an independently assembled T as reconstructed without E;
  modular nonzero coefficients => universal ideal emptiness; dropping m=0.
CHECK: check_r7_ggv_infinity_rigidity.py; 114 PASS, 0 FAIL, 9.870 seconds.
```

## 0. Repository provenance and review boundary

Read current controller main through
4a7add6104d021c2f2f3b0e903f66d15096b56c9, AGENTS.md, PLAN.md,
docs/target.md, packets/preamble.md, the C1--C5 rational-T chain, R5
 two-location and R6 three-location exclusions, the R6 full-residual
notes/review and CRT controls, and the R7 origin and corrected-contract
work. Current R7 worker activity was re-inspected before this checkpoint.
The controller has since closed all 97 three-location profiles through
d<=7 after restoring q(0)=m and q'(0)=0; its own boundary explicitly
leaves the reviewed >=4-location CRT counterfamilies and the arbitrary
noncyclic large-degree sector. No other lane's unproved assertion is needed
by the new proofs.

Work continues on
`worker/r7-ggv-global-divisor-connection-gpt-6-astra-pro-20260915`.
The branch was reconciled with controller main at merge commit
8b03b4404e8042bda0e54dc4db09cfaa9d6c8539 before this checkpoint,
preserving the earlier all-m infinity-descent theorem and checker. The
new corrected-system, cyclic mixed-origin, finite-colength and fixed-profile
additions were inspected; none supplies the T-only both-strata exact
residual theorem proved here. The earlier connection note on main proves
T-only descent for m=0, explicitly leaving m!=0; the preceding worker
checkpoint extends descent to both strata. This continuation strengthens
that result to an exact root-free scalar residual criterion.

No main/max edit, repository-wide gate, or independent referee run is
claimed. This worker checkpoint is AUTHOR PROOF only.

Paths in the references below are relative to this research directory.
[R6] r6-mixed-moment-gpt-6-astra-pro-20260915.md, section 1, and
r6-mixed-moment-full-bounds-gpt-6-astra-pro-20260915.md, section 3;
review: controller-uniform/reviews/r6-mixed-moment-astra-opus.md.
[C2] r3-resj-uniform-astra-c2-20260914.md, section 1.
[C1] r3-resj-uniform-astra-c1-20260914.md, sections 3--4.
[G7] r7-ggv-global-divisor-connection-gpt-6-astra-pro-20260915.md,
sections 1--3, on the intended branch above; AUTHOR PROOF, unreviewed.
The proofs below use the scalar equation directly. Their application to
B16 retains the upstream corrected-system/dictionary hypotheses.

## 1. Scalar input and the meromorphic half-connection

Let K be a subfield of C. Fix an integer d>=3 and theta in K with

    theta^2=d/3, r=1-2theta, a=1/(4r).

Both theta signs are retained; theta*r is nonzero. Let T in K(y) satisfy

    T=theta/y+O(y^-2) at infinity, T=O(y^2) at zero.       (1)

Put R=1-2yT, L_T=partial_y-6yT^2, and J_T=2yT'+T+2yT^2.
In particular J_T=theta(2theta-1)/y+O(y^-2), so J_T is NOT zero.

A normalized scalar lift means monic q of degree d and polynomial A,
with q(0)=m, q'(0)=0, A(0)=-m^2/4, A'(0)=b, [y^2]A=0, and

 B0=mq/4-by/6,
 E=6(A-q^2/4+B0)^2-4yAA'-6B0^2+byq^2=0,
 4AR=q^2-2mq+4by.                                      (2)

The target has b!=0. For controls, b=0 will be retained explicitly.
[C2] proves that every full target solution supplies a T satisfying (1)
and (2), including all contact, simple-A and regular-noncontact cases.

Consider the meromorphic rank-one connection on P^1

    nabla_half = d - (3yT^2 + R'/(2R)) dy.               (3)

Its coefficient is d/y+O(y^-2) at infinity. Thus it has a unique formal
horizontal section normalized by

 U=y^d+u_(d-1)y^(d-1)+...+u_1 y+u_0+O(y^-1).             (4)

Here U is a FORMAL section, not an asserted rational horizontal section.
It is defined over K. Equivalently, let H=y^(2d)(1+O(y^-1)) be the unique
formal solution H'=6yT^2 H; then U is the monic square root of 4aRH.
No square root of an unknown coefficient or m is chosen.

For explicit computation set t=1/y, tau=T(1/t)/t and Rhat=1-2tau.
Writing U=y^d sum_(n>=0) v_n y^-n gives v_0=1 and

 G(t)=t Rhat'(t)/(2 Rhat(t))+d-3tau(t)^2=sum_(j>=1) g_j t^j,
 n v_n=sum_(j=1)^n g_j v_(n-j).                         (5)

Thus only d steps are needed for (4): u_1=v_(d-1), u_0=v_d.
All divisors in this recurrence are positive integers or the constant r.

## 2. Infinity rigidity in both m strata

**Theorem 1.** Any full normalized lift of T must have

 z_T=[U]_(strictly positive powers of y),
 m_T=-theta*u_0/r, q_T=z_T+m_T.                         (6)

Consequently q'(0)=0 is exactly the explicit T-only condition u_1=0.
The m=0 stratum additionally requires u_0=0. No root factorization or
assumption that m is nonzero occurs.

Proof. Put F=L_T A-b(1+3yT)+(3/2)mqT and K0=q^2-2mq+4by-4AR.
Direct expansion of the ORIGINAL square, independently checked here, gives

 E+4AyF=[(3/8)q^2+(3/2)A(R-2)] K0.                     (7)

Thus F=0 for a lift. Its forcing b(1+3yT)-(3/2)mqT has largest possible
power y^(d-1). The leading coefficient of A is a by (2) at infinity.
Since L_T(y^j)=(j-2d)y^(j-1)+O(y^(j-2)), subtraction of aH gives

 A-aH=kappa y^d+O(y^(d-1)),
 -d*kappa=-(3/2)m theta, so kappa=m/(2theta).            (8)

For precision, any nonzero term of A-aH of degree j with d<j<2d
would have an unmatched coefficient (j-2d) in F. This proves the bound
in (8) without presuming that the displayed coefficient is nonzero.
The same formula therefore includes m=0.

Using U^2=4aRH and z=q-m, equation (2) becomes

 z^2-m^2+4by=U^2+(2rm/theta)y^d+O(y^(d-1)).             (9)

The monic square coefficients in degrees 2d down through d+1 uniquely
determine the positive part of z, so z=z_T (its constant is zero by
q(0)=m). The coefficient of degree d then reads
0=2u_0+2rm/theta: the terms -m^2+4by have degree <=1<d.
This is (6). In particular no division by b, m, q''(0), or any local
contact coefficient was made. QED.

The proof uses only the high infinity rows and the marked constant q(0).
The checker's high-row fixtures are built from the original E, not from
(3) or (6). They verify this stronger scope while deliberately failing
lower rows. Those fixtures are NOT reported as full solutions.

## 3. A rational invariant with an exact converse

Use q=q_T,m=m_T from (6). Define quantities involving T alone:

 Astar=(q^2-2mq)/(4R),
 Psi_T=L_T Astar+(3/2)mqT,
 beta_T=-R^2 Psi_T/(y J_T), omega_T=d(beta_T).            (10)

These are rational functions and a meromorphic differential on P^1,
respectively. The denominator y J_T is not identically zero by (1).

**Theorem 2 (root-free exact test).** A full normalized scalar lift with
b!=0 exists if and only if

       u_1=0, omega_T=0, beta_T!=0.                     (11)

In the last condition omega_T=0 has already made beta_T a constant.
When the test passes the lift is unique and is exactly

 m=m_T, q=q_T, b=beta_T,
 A=(q_T^2-2m_T q_T+4beta_T y)/(4R).                     (12)

In particular (11) needs NO separate polynomial-square test and NO
separate test D|(q^2-2mq+4by) for polynomiality of A.

Proof. Direct differentiation, with T and T' independent, gives

 L_T(y/R)-(1+3yT)=y J_T/R^2.                            (13)

For A=Astar+by/R it follows that

 F=Psi_T+b y J_T/R^2=(b-beta_T)y J_T/R^2.               (14)

For a full lift Theorem 1 and (14) prove necessity and uniqueness of b.
Conversely, suppose (11). In characteristic zero omega_T=0 means
beta_T is a constant in K. Define (12), initially a RATIONAL function A.
Equations (13)--(14) give F=0 identically.

We prove A polynomial; merely asserting this would lose the converse.
At a finite point where T is regular, a pole of A of order s>=1 would
leave the unique pole of order s+1 in A' in F. At a pole alpha of T of
order rho>=1, alpha!=0 by (1). A pole of A of order s>=1 would make
6yT^2 A have order 2rho+s, strictly greater than both s+1 and the forcing
pole order at most rho. Its leading coefficient is nonzero. Both cases
are impossible. Thus A has no finite poles and lies in K[y]. This also
settles possible zeros of R, and multiple poles, without any genericity.

At infinity (12) has degree 2d and leading coefficient a. At zero u_1=0
gives q=m+O(y^2), and R=1+O(y^3) gives
A=-m^2/4+by+O(y^3). These are every required initial condition in (2).
Finally K0=0 and F=0 in (7) give E=0. The rational T in (1) therefore is
exactly the reconstructed T of this full solution, not a merely assembled
principal-part profile. QED.

**Corollary 2.1 (field equality, BOTH m strata).** The field generated by
the coefficients of a normalized full target lift equals the field
generated by the reduced rational function T. Proof: (5),(6),(10),(12)
put q,m,b,A in the latter field; conversely (2) expresses T in the former.
This extends [G7]'s m=0-only descent and uniqueness, rather than assuming
that its linear-forcing proof also applies to m!=0.

## 4. Polynomial form and an exact finite family without root cases

The global cancellations in (11) have an explicit polynomial description.
Write T=N/P in reduced form, P monic of degree ell, P(0)!=0,
N=theta*y^(ell-1)+... with y^2|N. Thus ell>=3. Put

 D=P-2yN, QJ=2y(N'P-NP')+NP+2yN^2, W=q_T^2-2m_T q_T,
 Xi=P[(W'P+WP')D-WPD']-6yN^2WD+6m_T q_T ND^2.           (15)

Direct differentiation of Astar=WP/(4D) gives

 Psi_T=Xi/(4D^2 P), beta_T=-Xi/(4yP QJ).                (16)

Notably, D CANCELS from the denominator of beta_T. Equations (15)--(16)
are polynomial/rational identities, not distinct-root tests; all repeated
roots of P,D,QJ are retained.

There is a uniform degree saving. Equation (6), without any lower residual
assumption, gives Astar-aH=(m_T/(2theta))y^d+O(y^(d-1)). Its highest term
in Psi_T cancels by d=3theta^2. Therefore

 Psi_T=O(y^(d-2)), deg Xi<=3ell+d-2.                    (17)

Also deg QJ=2ell-1, with leading coefficient theta(2theta-1)!=0.
The a priori degree 2d+3ell-1 in (15) thus drops by d+1.

Let b_T=[y^0]_infinity beta_T, obtained by finite Laurent division. Then
omega_T=0 is EXACTLY the polynomial identity

             Xi+4b_T yP QJ=0.                         (18)

This describes every cancellation globally, not just at selected poles.
Equivalently, after reducing beta_T=M/L, its Wronskian M'L-ML' is zero.
No positivity of complex residues is involved.

For fixed (d,ell), take the ell coefficients of P and the ell-3 free
coefficients of N (its top coefficient is theta and its first two are
zero). Thus there are 2ell-3 profile variables over K_d=Q(theta).
Equations (5),(6),(15) eliminate q,m,A,b as independent variables. Both
u_1 and b_T are polynomials in those profile variables over K_d: all
recurrence/leading-division denominators are nonzero constants in K_d.
Impose u_1=0 and every coefficient of (18), and saturate by

                  P(0) Res(P,N) b_T.                  (19)

There is no discriminant saturation: repeated poles are allowed. This
finite coefficient system is equivalent to full normalized target lifts
with denominator degree ell. No contact/simple-A label equations or
independent polynomiality conditions are needed; when (18) holds they
follow from Theorem 2 and the reviewed contact classification. Since a
full solution has T=(4A-C)/(8yA), its reduced denominator degree is at
most 2d+1; the marked cancellation gives at most 2d in BOTH strata
(and at most 2d-1 when m=0). Thus 3<=ell<=2d suffices at fixed d.

This is an exact alternative presentation, not a proof of its finite
colength. It is not claimed to have fewer variables than the miner's
presentation at every ell. Its gain is T-only rigidity in both strata
and removal of a separate nonlinear lift/square-root problem.

## 5. Hostile CRT controls: no full lift in either m stratum

Consider the rational profiles from [R6] and the older R5 control:

 T48=4y^2/[(y-1)^2(y+1)],
 T243=9y^2/[(y-1)^2(y-1/4)].                            (20)

The field in (5) is Q. The exact marked coefficients u_1 have the following
nonzero reductions (computed by TWO independent formal constructions):

                 prime 1009      prime 1013
 d=48, theta=4        92              69
 d=243, theta=9      661              56.                (21)

These are certificates of NONZERO RATIONAL COEFFICIENTS, not numerical
approximations and not modular unit-ideal claims. Both primes exceed d,
are odd, and divide none of r or the profile coefficient denominators;
the only other divisions in (5) are by 1,...,d. Reduction is therefore
valid. A nonzero residue proves u_1!=0 over Q and over C.

**Corollary 3.** Neither profile (20) admits ANY normalized full c=0 lift,
regardless of m,b or the number/multiplicities of regular noncontact roots.
Proof: Theorem 1 would force q'(0)=u_1, contradicting (21).
The degree-48 coefficient was also computed directly over Q as a nonzero
rational number. The source coefficients and local CRT polynomiality do
not alter this obstruction, since q is forced by the full infinity rows.

The R6 degree bounds already remove these specific low-pole/high-degree
profiles from the full system. Thus the newly useful result is the
independent mechanism and both-strata reconstruction, not a claim that
these were previously viable full solutions. [G7]'s rational square-class
test applied only at m=0; (21) rejects even its untested m!=0 lifts.

## 6. Cancellation limits and controls

The assertion "deg div(omega_T)=-2 gives a contradiction" is NOT proved.
For omega_T nonzero the degree is indeed -2, but its allowed poles have
not been bounded tightly enough to force excess zeros. Equations (18)
and (19), rather than an unsupported pole count, are the precise remaining
family. Kernel injectivity of L_T alone is also insufficient: T=-1/[2(y-1)]
and V=y-1 satisfy L_T V=1+3yT outside the marked hypotheses.

A genuine cancellation control is q=y^3+m, A=-q^2/4, b=0, m!=0. It has
T=y^2/(y^3+m), satisfies (1), and our construction gives u_1=0,
m_T=m, q_T=q, beta_T=0 and omega_T=0. Hence the nonzero-b saturation in
(19) is essential; d(beta_T)=0 alone must not be called sector exclusion.
Both homogeneous leading-root solutions also survive at b=0; their
T=theta/y fails the marked-origin hypothesis and is labelled accordingly.
The degree-zero family q=m,A=-m^2/4+by lies outside d>=3 and survives.

The two-location theorem and the reviewed three-location theorem were
inspected, but neither is an assumption here. Their forbidden profiles
are included in (11). No claim is made that their full uniform exclusions
have been re-proved as easy special cases of a divisor-degree argument;
that requested strengthening has not been established in this delivery.

The checker constructs nine high-row fixtures directly from E, covering
both m strata and both leading signs; an unmarked fixture retains q_1=3.
An independent H-horizontal recurrence followed by a formal square root
checks (5). Independent-jet expansion checks (7),(13),(15),(16), and a
normalized non-solution checks E=-4Ay^2 J_T(b-beta_T)/R^2 directly.
Abhyankar, triangular and Jacobian-zero examples are bracket controls
only: no new chart-to-scalar map or perfect-power inference is asserted.
The completion, finite-row, (32,48) and extreme-row controls remain at
their upstream chart scope, not falsely certified by scalar tests.
All recorded exact predictions matched. No Groebner basis was used.

## First gap

Prove, for all d>=3 and all reduced profiles (1), that u_1=0 and (18)
imply b_T=0, or find an actual nonzero-b point of (19). Theorem 2 gives
an exact reconstruction of either outcome. There is no established
nondegeneracy, divisor-degree or positivity argument accomplishing this
last implication for arbitrary complex coefficients. Sector emptiness,
B16, and unrestricted JC2 are not claimed.
