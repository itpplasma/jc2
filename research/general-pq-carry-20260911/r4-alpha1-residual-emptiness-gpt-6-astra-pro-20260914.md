# R4-6: all-depth collapsed endgame and the two-sided descent budget

14 September 2026. **AUTHOR PROOF, unreviewed.** Throughout, b >= 3,
2 <= m < n, gcd(m,n)=1, b <= m+n, and F,G in C[r,w] satisfy (H0)-(H3)
of `alpha1-r-collapse-weighted-lattice-20260914.md`, including the ENTIRE
Jacobian -kappa(r+w)^(b-2), kappa != 0. This is the single-source-face,
polynomial alpha=1 submachine, not the other faces or the Laurent atlas.
Base: main c09e592c695a7884689443c74babedc086824bd0. Controller integration,
independent review and repository-wide gate are not claimed.

## Working packet

TERMINAL CLAIM: extend the collapsed endgame to every b, identify its exact
leading-order residual data, and state the remaining full-source completion
obligation without asserting its emptiness.
ESTABLISHED: the r-collapse review `controller-uniform/reviews/alpha1-r-collapse-
sol-opus.md` (PASS, no first gap); H3 `h3-uniform-corner-residual-opus-
20260914.md`, Lemma 1 and Theorems A-D; H2(ii) `h2ii-general-m-endgame-opus-
20260914.md`, sections 4-6, for comparison only.
FIRST GAP on entry: the general-b valuation/cascade after H3 Theorem D.
FALSIFIER: a full polynomial solution outside the derived residual data;
a source-dominated low mode at b>m evading the central coefficient budget.
FORBIDDEN: discard b>m coefficient ODEs, identify distinct root covers,
promote finitely many b, or conclude full-source emptiness from a face.
CHECK: `check_r4_alpha1_residual_emptiness.py`; exact predictions precede
computations; independent direct Jacobians and coefficient expansions.

## 1. Reviewed inputs and the normal form, with both regimes retained

R-collapse gives deg_r F=m. H3 Lemma 1 gives deg_r G=n and
F_m=M^m, G_n=M^n, deg M=b (the top forms fix the same leading scalar).
H3 Theorem A, with Res meaning the coefficient of r^-1, gives

    A_j=Res_r(G F_r F^(-j/m)),
    A_j'=-kappa Res_r(F^(-j/m)(r+w)^(b-2)),
    A_(b-1)'=-kappa/M^(b-1),       A_j'=0 (j>=b).

The rational-primitive theorem H3 C therefore gives M=epsilon*(w-alpha)^b.
This is an order-b root of the leading COEFFICIENT, not a source-face root.
Write v=w-alpha, B=b(b-1), C=B-1, eta=-kappa*epsilon^(-(b-1)).
With s=Mr+T0, T0=F_(m-1)/(m M^(m-1)), the reviewed normal form is

    F=s^m+sum_(i=0)^(m-2) D_i s^i,
    J_(s,v)(F,G)=eta*v^(-B)*(s+Mw-T0)^(b-2).

For b<=m, G=sum_(k=0)^n c_k [F^(k/m)]_+ and all m-1 moment rows remain.
For b>m, retain G=sum_(k=b-m)^n c_k [F^(k/m)]_+ + G_low,
deg_s G_low<=b-m-1; its b-m coefficient ODEs AND the m-1 moment rows
remain. This is H3 Theorem B, not a homogeneous-high-row assertion at b>m.
All constants and zero strata are retained. The proof below works directly
with F and G, so it also covers those extra unknowns without guessing bounds
on them. No w-root projection is assumed polynomial in r.

## 2. An undepressed coordinate keeps both polynomiality budgets

Put t=Mr, and write hats for substitution r=t/M:

    Fhat=t^m+sum_(i<m) h_i(v)t^i,
    Ghat=t^n+sum_(i<n) k_i(v)t^i,
    h_i=F_i/M^i,  k_i=G_i/M^i.

Every coefficient is in C[v,v^-1]. Define pole order p(0)=-infinity.
Crucially, for EVERY coefficient, including those of G,

    p(h_i)<=b*i,    p(k_i)<=b*i.                              (2.1)

This is literal polynomiality of F_i and G_i at v=0; no generic coefficient
is assumed nonzero. The chain rule gives the COMPLETE identity

    J_(t,v)(Fhat,Ghat)=eta*v^(-B)*(t+M(v+alpha))^(b-2).          (2.2)

H2(ii) bounded the depressed F coefficients and its moment tails. Keeping
(2.1) for G as well will remove the three extra b=3 numerical families.

## 3. Uniform valuation theorem, including b>m

**Theorem 3.1.** Some h_i has a pole, and

    lambda=max_(i<m) p(h_i)/(m-i) > 0,
    mu=max_(i<=n) {p(k_i)+i*lambda}=n*lambda,
    lambda=C/(m+n-b+1).                                      (3.1)

Here k_n=1. At the leading scale t=v^(-lambda)z, let f,g be the resulting
leading polynomials of Fhat,Ghat. They are monic of degrees m,n, f is not
z^m, and

    lambda*(m*f*g'-n*f'*g)=eta*z^(b-2).                       (3.2)

*Proof, regular stratum.* Suppose every h_i is regular. If every k_i were
regular, (2.2) would be impossible. Let mu>0 be the largest pole order of
the k_i, let f(t)=Fhat(t,0) (monic degree m), and let g be the coefficient
of v^-mu in Ghat. The coefficient at order mu+1 in its bracket is
-mu*f'*g, nonzero: the term Fhat_v*Ghat_t has order at most mu. Thus
mu=B-1=C and -mu*f'*g=eta*t^(b-2). In particular deg g=d=b-m-1>=0.
But its highest coefficient has pole mu and (2.1) gives mu<=bd, whereas
C-b(b-m-1)=bm-1>0. Contradiction. This disposes of every regular stratum,
also when the source lies among the high rows.

*Leading scale.* Now lambda>0. It is rational and is attained. After
clearing its denominator by v=u^q, ordinary Laurent coefficient extraction
gives Fhat=v^(-m*lambda)(f(z)+lower weight),
Ghat=v^-mu(g(z)+lower weight), z=t*v^lambda. Here deg f=m, f(0)=0,
f!=z^m, mu>=n*lambda, and deg g=d<=n; d<n if mu>n*lambda.
The leading possible bracket is

    v^(-((m-1)*lambda+mu+1)) W(z),
    W=m*lambda*f*g'-mu*f'*g.                                (3.3)

If mu>n*lambda, its highest coefficient is m*(lambda*d-mu)*lc(g),
nonzero. If mu=n*lambda and W=0, then g^m/f^n is constant; coprimality
forces f=(z-a0)^m. Since f(0)=0 this is z^m, a contradiction. Thus W!=0
in BOTH cases. Lower-weight terms cannot contribute at this weight.
The source's leading polynomial is eta*z^(b-2), because M(v+alpha)
is regular and t has positive pole weight. Comparing gives

    mu+(m-b+1)*lambda=C,    W=eta*z^(b-2).                   (3.4)

*Two-sided budget excludes source domination.* Set a=ord_(z=0)f,
c=ord_(z=0)g. By (2.1), a,c>=1 and

    (b+lambda)*a-m*lambda>=0,
    (b+lambda)*c-mu>=0.

Adding and using (3.4) gives

    a+c >= b-1-1/(b+lambda),  hence a+c>=b-1.                (3.5)

If mu>n*lambda, the noncancelling highest term of W gives
m+d-1=b-2, d=b-m-1. But f!=z^m gives a<=m-1, so
 a+c<=m-1+d=b-2, contradicting (3.5). Therefore mu=n*lambda,
and (3.4) proves (3.1)-(3.2). QED.

This replaces the depressed Key Lemma with its full-pair version. Its only
perfect-power inference visibly uses coprimality, the nonzero source, and
the leading monic forms. It never supposes that a particular moment has a
nonzero leading coefficient.

## 4. The central orders sum to one

**Theorem 4.1.** In Theorem 3.1,

    1<=a<m,  1<=c<n,  a+c=b-1,
    e=b*a-(m-a)*lambda in {0,1},
    b*c-(n-c)*lambda=1-e.                                  (4.1)

*Proof.* W is divisible by z^(a+c-1), so (3.2) and (3.5) imply
a+c=b-1. Its coefficient there is lambda*(mc-na)*f_a*g_c,
which is nonzero. The two expressions in (4.1) are precisely the orders
at v=0 of the POLYNOMIAL coefficients F_a and G_c which contribute to
the leading scale. They are nonnegative integers, and their sum is
b(b-1)-(m+n-b+1)*lambda=B-C=1. Hence they are (0,1) or (1,0).
We already know a<m; c=n would give the second expression bn>1.
Thus c<n too. No zero stratum has been divided away. QED.

The integrality assertion refers to actual Laurent coefficients, not to
rounded rational weight bounds. A monomial supported on tied indices has
an integral v exponent; a purported fractional leading coefficient is zero.
This is the integrality bridge in undepressed coordinates.

## First gap

Theorems 3.1 and 4.1 are complete author proofs. The next step is to turn
(4.1) and the complete leading polynomial identity into explicit affine
families and their finite profile equations; then retain the lower-source
completion problem. Full-source residual emptiness is not proved here.

## Controls

The checker computes both b=3,j=2 roots from their binomial expansion and
builds polynomial faces with J=eta*r. They FAIL the complete source
eta*(r+v) by -eta*v: (3.2) is necessary, never sufficient for the full pair.
The Abhyankar C=r^2 v(v+1)^3,D=r v(v+1) has J=C, not (2.2); the checker
recomputes it. Composition controls have zero Jacobian; automorphisms
P=r+v^3,Q=v+P^2 have constant Jacobian; both are recomputed and outside
(2.2). Completion f+alpha*w fails literal polynomial descent, so (2.1)
may not be applied to it. The finite-row, extreme-row, and (32,48) controls
fail respectively the supplied top-form bound or the COMPLETE bracket
(rows 2 and J_11 in the latter two); no truncated system is used here.
These last archived controls are hypothesis audits, not executable replays
of their full stored coefficient lists. No all-b claim relies on testing.

## 5. Checkpoint 2: finite affine labels at every depth

This section supersedes the checkpoint-1 next-step line in `First gap`.
Write lambda=P/Q in lowest terms, P,Q positive. A tied F coefficient at
index i has integer pole (m-i)P/Q; hence Q divides m-i. The analogous
statement holds for G. In particular m-a=KQ, n-c=LQ, K,L>=1.
Equation (4.1) is equivalent to

    a+c=b-1, e in {0,1},
    P | gcd(b*a-e, b*c-1+e),
    K=(b*a-e)/P, L=(b*c-1+e)/P,
    (m,n)=(KQ+a,LQ+c), gcd(P,Q)=1, gcd(m,n)=1.               (5.1)

**Theorem 5.1 (exact arithmetic envelope).** Every solution has exactly
such a label, with a,c>=1, n>m, and P dividing C=b(b-1)-1. Conversely every
label (5.1) has positive lambda=P/Q, satisfies (4.1) and the valuation
balance, and gives nonnegative integral orders for every lattice index
between a,m or c,n. The label count at a FIXED b is finite apart from Q:
there are at most 2(b-2)*tau(C) label types, and K+L=C/P<=C.

*Proof.* Substitution in (4.1) gives PK=ba-e, PL=bc-1+e; addition gives
P(K+L)=C. Conversely, m+n-b+1=(K+L)Q, so (3.1) and (4.1) follow.
At i=a+hQ, the original F-coefficient order is e+h(bQ+P), a nonnegative
integer; for G it is 1-e+h(bQ+P). This proves the converse exactly at the
arithmetic/central-order level, not existence of a profile or full pair.
There are b-2 choices of a, two of e, and divisors P of C. Q is free subject
to the two stated gcd conditions. No limiting or generic argument occurs.
Furthermore n>m iff c>a or (c=a,e=1), since
P(L-K)=b(c-a)+2e-1. All zero middle coefficients remain available. QED.

Numerical envelopes (q denotes Q, all q>=1):

| b | (m,n) | restrictions beyond q>=1 |
|---|---|---|
| 3 | (2q+1,3q+1) | none |
| 4 | (4q+1,7q+2) | none |
| 4 | (3q+1,8q+2) | q even |
| 5 | (5q+1,14q+3) | none |
| 5 | (4q+1,15q+3) | q not congruent to 2 mod 3 |
| 5 | (9q+2,10q+2) | q odd |

These are proved directly from (5.1): C=5,11,19 respectively. For b=3,
a=c=1; e=0 reverses n>m, while e=1 gives P=1,K=2,L=3. Thus, WITHOUT
using the separate GGV family theorem, the two-sided polynomiality budget
eliminates H2(ii)'s S1,S2,D2 and leaves exactly its D1 family (including
(3,4) at q=1). This does not eliminate either root of its local profile.
For larger b the divisors P must not be discarded: at b=8 the label
a=2,c=5,e=1,P=5 gives K=3,L=8 and (m,n)=(3q+2,8q+5), 5 not dividing q.
Its q=1 member (5,13) has b>m, so the extra-row regime is genuinely retained.

Checkpoint-2 check: an independent integer enumeration of (4.1), b=3..16,
2<=m<n<=100, agrees exactly with (5.1). This is a finite regression, not
the proof of the labels. The next obligation is the full finite profile
identity inside each numerical envelope; numerical membership alone is
not asserted to be sufficient.

## 6. Checkpoint 3: exact finite profile system, uniformly in b and Q

Fix a label (5.1), put N=K+L=C/P, nu=n/m, and introduce ALL coefficients
x_1,...,x_K, with x_K!=0. Define, by formal expansion at u=0,

    A(u)=1+sum_(h=1)^K x_h*u^h,
    beta_h=[u^h] A(u)^nu,   B0(u)=sum_(h=0)^L beta_h*u^h.

The exact leading-order residual set R_b is the union over (5.1) of

    beta_(L+1)=...=beta_(N-1)=0,
    x_K*beta_L*beta_N != 0,    eta=m*C*beta_N.                (6.1)

All intermediate x_h and beta_h can vanish. The number of equations is
K-1 and their ordinary degrees are <=N<=b(b-1)-1, INDEPENDENT of Q.
Numerical envelopes alone are not called R_b: the profile equations and
nonvanishing conditions are part of its exact definition.

**Theorem 6.1 (necessary and sufficient at leading order).** Every full
pair in the stated scope determines data in R_b. Conversely every datum
in R_b gives polynomial leading faces with the supplied tops, transverse
bounds and Jacobian -kappa*r^(b-2). Thus (6.1) is exact at leading order;
it is not the full-source completion assertion.

*Proof.* The integrality bridge gives
f(z)=z^m A(z^-Q), g(z)=z^n B(z^-Q), deg A=K, deg B=L,
A(0)=B(0)=1. Differentiating (3.2), with u=z^-Q, gives exactly

    n*A'*B-m*A*B'=(eta/P)*u^(N-1).                           (6.2)

At u=0 the unit A makes this a triangular ODE for B. Since A^nu solves
the homogeneous ODE, B must agree with A^nu through degree N-1.
As B is a polynomial of degree L, this says B=B0 and precisely the
vanishings in (6.1). More explicitly, at coefficient u^h the leading
unknown beta_(h+1) has multiplier m(h+1), never zero; lower coefficients
are already determined. No resonance or zero coefficient is divided out.
Writing T=A^nu-B0, the left side of (6.2) is m*A*T'-n*A'*T.
Its coefficient at u^(N-1) is m*N*beta_N. Its degree is at most N-1,
so this also proves sufficiency and eta=P*m*N*beta_N=m*C*beta_N.
At its highest degree that coefficient is (nK-mL)*x_K*beta_L;
nK-mL=(a-e(b-1))/P is nonzero. Hence the explicit endpoint conditions
are consistent and preserve every allowed stratum.

For the polynomial converse set x_0=beta_0=1 and form

    Fface=sum_(h=0)^K x_h*epsilon^(m-hQ)*r^(m-hQ)*v^(b(m-hQ)-hP),
    Gface=sum_(h=0)^L beta_h*epsilon^(n-hQ)*r^(n-hQ)*v^(b(n-hQ)-hP).

The lowest v orders are e and 1-e; each move upward along a face adds
bQ+P. All exponents are nonnegative integers. Every h>0 lowers ordinary
degree by h*((b+1)Q+P), and the highest transverse rows stay fixed.
The chain rule and (6.2) give J_(r,v)=-kappa*r^(b-2) exactly. QED.
This converse supplies neither the omitted lower source powers nor any
additional literal-descent marks. Those remain in the completion problem.

## 7. Both b=3 roots, not just the family labels

At b=3, K=2,L=3,P=1,Q=j, nu=(3j+1)/(2j+1). Equation (6.1) is beta_4=0,
beta_5!=0. If x_1=0 then beta_4=binom(nu,2)*x_2^2!=0, impossible.
Thus set x=x_2/x_1^2; this does not remove an admissible zero stratum.
Both roots are retained:

    x^2+(nu-2)*x+(nu-2)*(nu-3)/12=0,
    x_±=((j+1) ± sqrt((j+1)/3))/(2*(2j+1)).                  (7.1)

They are distinct and nonzero for every integer j>=1. At either root,
beta_5 is nonzero: independent expansion gives the resultant, with x_1=1,

    Res_x(beta_4,beta_5)=
    j^4*(j+1)^2*(3j+1)^4*(3j+2)*(4j+1)/(43200*(2j+1)^14),

which never vanishes for j>=1. At j=2 the roots are 1/5 and 2/5.
For j>=2, lambda=1/j<1 forces T0 regular, so this is literally the tied
profile of H2(ii), not merely an analogous quadratic. Its local f already
has no degree-(m-1) term. The j=1 pole stratum was retained rather than
excluded using the m>=4 argument.
Under the audited LITERAL b=3 inputs, the remaining normal-form/pivot
completion is the repository's (Res_j) for j>=2, as specified in
`docs/b16-proof/b16-proof.md` 1.1 and its cited defining notes. No claim
is made that arbitrary polynomial chart coefficients automatically satisfy
the additional literal-descent ideal or its normalization marks.

## 8. The exact equality-order completion which remains

For each datum in R_b, keep alpha arbitrary and epsilon nonzero, and put
lambda=P/Q. Define l_d(i)=max(0,ceil((b+lambda)*i-d*lambda)). Write

    F=epsilon^m*r^m*v^(bm)
      +sum_(i=0)^(m-1) sum_(h=l_m(i))^(bm-1) f_(i,h)*r^i*v^h,
    G=epsilon^n*r^n*v^(bn)
      +sum_(i=0)^(n-1) sum_(h=l_n(i))^(bn-1) g_(i,h)*r^i*v^h.             (8.1)

At every weight-equality position impose EXACTLY Fface/Gface's coefficient
(including zero tied coefficients). All other displayed coefficients are
free, including zero. Empty index intervals mean zero. Impose EVERY
coefficient equation of

    J_(r,v)(F,G)+kappa*(r+v+alpha)^(b-2)=0,                 (8.2)
    eta=-kappa*epsilon^(-(b-1))=m*C*beta_N, kappa!=0.

For literal charts additionally carry their original descent ideal and
marks unchanged; (8.1) does not replace them. Equations (8.1)-(8.2) are an
exact finite completion system: (2.1), (3.1), and the entire highest
transverse rows give precisely its lower and upper bounds; conversely it
reconstructs a polynomial pair with the required tops, coefficient root,
valuation and full Jacobian. Thus NO coefficient, lower mode, source row,
zero stratum, alpha=0 case, or profile root is silently omitted.
At a fixed label, emptiness of (8.1)-(8.2), intersected with any supplied
marks, is the equality-order obligation. It is stronger than proving
nonexistence of a selected coefficient ansatz. Section 6 has already
proved emptiness outside R_b; it has NOT proved this remaining obligation.

## 9. Concrete computation handoff and final scope

T9's smallest new leading-profile systems are:
(b,m,n,K,L)=(4,5,9,4,7): beta_8=beta_9=beta_10=0;
(4,7,18,3,8): beta_9=beta_10=0; and the b>m control
(8,5,13,3,8): beta_9=beta_10=0. In each case beta_h=[u^h]A(u)^(n/m).
For PROFILE EXISTENCE ONLY, x_K may be scaled to 1 (all K-th roots of
that scaling allowed, eta free); saturate by beta_N, e.g. adjoin
z*beta_N-1=0. This retains every middle zero stratum. Request an exact
emptiness certificate or a characteristic-zero solution/RUR, not a
mod-p verdict; no such heavy computation was run here. These tests
classify profiles, not their full-source completions.

**First gap, final (supersedes checkpoint lines):** none in the all-b
leading-order reduction, arithmetic classification or profile equivalence.
The first unproved implication toward residual emptiness is that every
system (8.1)-(8.2) has no solution, uniformly over R_b and all supplied
marks. At literal b=3 it includes the existing all-j (Res_j), at BOTH
roots; nothing here asserts that statement. The target requested here,
through an exact general-b residual set, is AUTHOR PROOF, unreviewed.

**Controls, final:** the explicit converse faces in section 6 are a
uniform hostile control to stopping early: their defect is exactly
kappa*((r+v+alpha)^(b-2)-r^(b-2)), nonzero for every b>=3. The checker
also retains P>1, b>m and both b=3 roots. All first-checkpoint controls
and their executable-versus-hypothesis-audit distinction remain in force.
No mathematical prediction failed. The first checker run had a SymPy
integer-domain coercion error, repaired by explicit coefficient domains;
it was an implementation error, not a failed mathematical test.

Validation: the completed checker reports 2617 PASS checks in 0.648 s in
this sandbox, with no Groebner bases. It exposes `profile_equations` and
`completion_bounds` for exact downstream inputs. Its oracle uses direct
binomial expansion, direct differentiation and an independent integer
central-order enumeration, not precomputed tables of surviving cases.
