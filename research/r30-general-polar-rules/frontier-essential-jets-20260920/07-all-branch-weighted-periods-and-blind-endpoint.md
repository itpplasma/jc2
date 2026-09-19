# All-branch weighted periods: a signed-face obstruction and an endpoint-blind control

**20 September 2026 — AUTHOR-PROOF CANDIDATE; independent review required.**

Repository context: `itpplasma/jc2`. Initial snapshot read:
`a11e09b89656a7c20618d36bcd59c54a87e0d917`. Concurrent changes were checked
through `380a92c457190a6b08a0f36ccf1ef3c839847c0f` before integration.

This note does not claim unrestricted JC2, independent review, historical
novelty, a Lean proof, or a repository gate pass. It is not a modification of
the repository's canonical graph. Its finite checks are in
`check_all_branch_periods.py` and `all-branch-period-verification.json`.

## 1. The change of object

Do not insist that the particular retained/missing endpoint currently under
inspection must itself carry a nonzero obstruction. Use all normalized
branches of the **same actual fibre**, and a single polynomial primitive.

The results below are independent of the unreviewed normalizer/disjointness
claims in Essential-jets/02. They use original polynomials, elementary
polynomial primitives, and Newton–Puiseux branches of an actual plane curve.
They do not identify a formal coordinate substitution with a polynomial
source automorphism.

The main positive result is an all-support signed-face exclusion. A separate
explicit control shows that every mixed polynomial moment can vanish at one
endpoint, even while a companion endpoint of the same source has a fixed
nonzero period. This persists through coherent, arbitrarily deep polynomial
approximations to the constant-Jacobian equation.

## 2. Exact weighted-period identity

Let P,Q belong to C[x,y] and J(P,Q)=kappa, with kappa nonzero. For integers
i,j >= 0, put

    F_ij = P^i Q^j,
    H_ij(x,y) = integral from 0 to y of F_ij(x,s) ds.

Both are polynomials. The polynomial one-form

    alpha_ij = P^(i+1) Q^j dQ / (kappa (i+1))

satisfies

    d alpha_ij = F_ij dx wedge dy = d(-H_ij dx).

Consequently alpha_ij + H_ij dx is a closed polynomial one-form and is
polynomially exact. Restrict to any normalized branch gamma of the ACTUAL
curve P=0. The first term vanishes, so

    Res_gamma(H_ij dx) = 0.                              (2.1)

No regularity of Q at the branch is needed: Q is meromorphic on the
normalized curve, and the identity is an identity of meromorphic forms.
No irreducibility of P, genericity of its fibre, or assumption on mate degree
is used.

For comparison with the existing endpoint chart

    x=z^(-m), y=phi(z)+z^M w,

define, for a source polynomial F,

    Lambda_phi(F) = m [z^m] integral_0^(phi(z)) F(z^(-m),s) ds.  (2.2)

If P,Q become polynomials in z,w in this chart, then the same exact-form
argument, now restricted to w=0, gives

    Lambda_phi(P^i Q^j) = 0 for every i,j >= 0.            (2.3)

Indeed alpha_ij is regular in z there, and an exact Laurent derivative has
zero residue. For arbitrary polynomial P,Q regular in the chart, the
unconditional identity is instead

    Lambda_phi(J(P,Q) P^i Q^j) = 0.                      (2.4)

Dropping the Jacobian factor in (2.4) is precisely a Keller-specific step.
For F=1, (2.2) reduces to m*c_m, the ordinary Liouville residue.

## 3. Main theorem: a single-component signed-face obstruction

Fix coprime positive integers a,b with b>a. Give x weight a and y weight
-b. For a nonzero polynomial P let

    d = max{a*i-b*j : [x^i y^j]P != 0}.

Assume d>0 and that its highest-weight part P_d has at least two monomials.

**Theorem A.** If d divides b-a, P has no polynomial Jacobian mate.

All terms strictly below weight d are unrestricted. In particular, this is
not a statement only about a canonical jet kernel, a sparse family, or a
bounded mate rectangle.

### Proof

Write the highest-weight part as

    P_d = x^alpha y^beta f(t), t=x^b y^a,

where alpha,beta are nonnegative integers, f(0) != 0, and deg f >= 1.
This follows by choosing the lowest-exponent monomial on the face; the
primitive lattice direction along it is (b,a). Let

    k=(b-a)/d >= 1.

From d=a*alpha-b*beta we obtain

    a(alpha*k+1)=b(beta*k+1).

Coprimality implies that

    ell=(beta*k+1)/a=(alpha*k+1)/b

is a positive integer. Define ONE polynomial

    B(t)=integral_0^t s^(ell-1) f(s)^k ds.                (3.1)

The highest-weight part of H_k=integral_0^y P(x,s)^k ds is

    (H_k)_(-a) = x^(-1) B(x^b y^a)/a.                  (3.2)

The displayed expression is a polynomial: beta*k+1=a*ell and
alpha*k+1=b*ell identify its monomials with those obtained by integrating
P_d^k. Every other term of H_k has strictly smaller weight than -a.

Let c be any root of f, and choose lambda with lambda^a=c. Newton–Puiseux
factorization of P=0 gives at least one actual branch

    x=z^(-a*N), y=lambda*z^(b*N)+higher powers, N>=1.     (3.3)

Here is the exact existence interface. The polynomial

    Pi(xi,W)=xi^d P(xi^(-a),xi^b W)

belongs to C[xi,W], and Pi(0,W)=W^beta f(W^a). Every nonzero root lambda
of this polynomial has a Puiseux root of Pi=0 with constant term lambda.
After xi=z^N this is (3.3). Repeated roots cause ramification, not loss of
branches. No source-coordinate operation is being asserted.

In (3.2), t tends to c. Lower-weight terms and higher terms of (3.3) cannot
change the leading coefficient at z^(a*N). Hence

    Res_gamma(H_k dx) = -N B(c).                        (3.4)

Were Q a polynomial mate, (2.1), with i=k and j=0, would force

    B(c)=0 for EVERY root c of f.                        (3.5)

But B(0)=0 and B'(t)=t^(ell-1) f(t)^k. Thus every critical point of B
would have critical value zero.

An elementary polynomial lemma now gives a contradiction. If a nonconstant
polynomial B has all its critical points in B^(-1)(0), it has only one
distinct zero. To see this, write its distinct zeros with multiplicities
m_1,...,m_s. The derivative has multiplicity exactly m_i-1 at each zero.
If there are no other derivative zeros, comparison of degrees gives

    deg B - 1 = sum_i(m_i-1) = deg B - s,

so s=1. Since B(0)=0, B is a monomial. Its derivative is then a monomial,
contradicting f(0)!=0 and deg f>=1 in (3.1). QED.

### What this excludes in an explicit example

Take weights (1,-3) and

    P=(x^4 y-x)^2+x+R,

where every monomial of R has weight strictly less than 2. The weight-two
part is x^2(t-1)^2 with t=x^3 y. Thus d=2=b-a, k=1, ell=1, and

    B(t)=t^3/3-t^2+t, B(1)=1/3.

Every such P has no polynomial mate. This is an unrestricted lower-support
statement, not just the displayed sparse example. The sparse member R=0
is itself a submersion: P_y=2(x^4 y-x)x^4, and either factor's zero makes
P_x=1. Thus the argument is not merely finding an affine critical point.

## 4. Mixed-moment extension: a numerical-semigroup obstruction

**Theorem B.** Suppose a,b are coprime positive integers with b>a, and a
hypothetical Keller pair has positive signed degrees

    d=deg_(a,-b) P, e=deg_(a,-b) Q.

Suppose its common highest face is nonmonomial. Necessarily

    b-a NOT IN {i*d+j*e : i,j are nonnegative integers}. (4.1)

### Proof

The weight of J(P_d,Q_e) would be d+e+b-a>0, so it is zero. Contracting
this identity with the weighted Euler vector field gives

    e Q_e dP_d = d P_d dQ_e.

Unique factorization therefore yields

    P_d=A H^r, Q_e=C H^s,
    D=gcd(d,e), r=d/D, s=e/D,

with A,C nonzero constants and H a polynomial of weight D. Write

    H=x^alpha y^beta f(t), t=x^b y^a,

where f(0)!=0 and f is nonconstant.

If b-a=i*d+j*e, set n=i*r+j*s>0. The highest part of P^i Q^j is a
nonzero constant times H^n. Exactly as in Theorem A,

    ell=(beta*n+1)/a=(alpha*n+1)/b

is a positive integer, and the common primitive is

    B(t)=integral_0^t s^(ell-1) f(s)^n ds.

Use (2.1) on every branch of P=0 above every root of f. It forces B to
vanish at all roots of f. The critical-value argument from Theorem A then
contradicts f being nonconstant. QED.

For b=a, coprimality gives a=b=1, and the ordinary residue (i=j=0) already
excludes a mixed face. This is the classical slope-one case, not a claimed
new theorem.

### Exact remaining arithmetic cases

Theorem B does not dispose of all faces. For example, d=2,e=3 and b-a=1
is a genuine gap in the semigroup. More generally, write d=D*r, e=D*s
with gcd(r,s)=1. A surviving face can have D not dividing b-a, or have
(b-a)/D in a gap of the semigroup generated by r,s.

Do not replace nonnegative exponents i,j by Bezout integers and claim a
proof. Negative powers make the multiplier rational; the polynomial
primitive argument and the extraction of a single highest-face residue no
longer apply unchanged near a root of P. The semigroup gap is real.

An implementation should therefore output either the exact nonnegative
witness (i,j), or NOT APPLICABLE. A failure to find a witness is not an
exclusion, and this note proves no theorem forcing a witness on an arbitrary
minimal Keller source.

## 5. Why one endpoint can be completely blind

The following SAME-SOURCE example explains why the all-branch step matters.
Put

    t=x^2 y,
    b(t)=t(t-1)^2,
    f(t)=b'(t)=(t-1)(3t-1),
    P=x f(t),
    a0=4/27.

The two nonzero roots of f are 1 and 1/3. At either root c use

    x=z^-1, y=c*z^2+z^3*w.

For this chart, the source period of a monomial is

    Lambda_c(x^i y^j) = c^(j+1)/(j+1) if i=2j+1,
                       0 otherwise.

In particular

    Lambda_1(P)=b(1)=0,
    Lambda_(1/3)(P)=b(1/3)=4/27.                        (5.1)

The first endpoint is blind to this test; the second is an exact witness.
These endpoints are branches of the same polynomial, not separately chosen
local models.

## 6. A coherent all-order, all-moment control at the blind endpoint

For every K>=1 define

    C_K=(-1)^(K+1) (2K+1)! / (a0^(2K) (K!)^2),
    H_K(s)=s+C_K integral_0^s [u(u-a0)]^K du.

The beta-integral identity gives H_K(0)=H_K(a0)=0. Consequently

    h_K(t)=H_K(b(t))/(t f(t)^2)

is polynomial. This follows from

    b(t)(b(t)-a0)=t f(t)^2 (t-4/3)/9.

Set Q_K=y h_K(t). Direct differentiation gives the exact identity

    J(P,Q_K)=H_K'(b(t))
            =1+(C_K/9^K) P^(2K) y^K(t-4/3)^K.          (6.1)

Thus the complete original polynomial source satisfies the Jacobian-one
congruence to unbounded normal order along the whole fibre P=0, not just
at a selected point. Nevertheless none of these pairs is Keller.

The approximations are coherent:

    Q_(K+1)-Q_K belongs to (P^(2K)).                     (6.2)

Indeed H_(K+1)-H_K is divisible by [s(s-a0)]^(K+1). Substitution of b and
division by t f^2 give (6.2).

More strongly, at the first endpoint,

    Lambda_1(P^i Q_K^j)=0 for EVERY i,j>=0.              (6.3)

Give x weight 1 and y weight -2. P has weight 1 and Q_K weight -2. The
functional selects weight 1, so only i=2j+1 needs consideration. In that
case

    P^(2j+1) Q_K^j = x f(t) H_K(b(t))^j,

and the period is

    integral_0^1 f(t) H_K(b(t))^j dt.

An antiderivative is a polynomial in b(t), since b'=f; its two endpoint
values agree because b(0)=b(1)=0. This proves (6.3), not just a finite
moment check.

But the second endpoint retains

    Lambda_(1/3)(P)=4/27,

for every K. A genuine polynomial mate would have to satisfy the period
identity there as well. This is exactly the missing global comparison in a
one-endpoint approach.

### First explicit member

    Q_1=(81/8)y(t-4/3)(t(t-1)^2-2/27), t=x^2 y,
    J(P,Q_1)=1+(243/8)P^2 y(t-4/3).

Both P and Q_1 are submersions. For P this follows because f is squarefree
and f(0)=1. For Q_1 the corresponding h_1 is squarefree with h_1(0)=1:
the critical values of b are 0 and 4/27, neither 2/27.

The pair is quasi-finite of generic degree nine. The identity

    P^2 Q_1=H_1(b(t))

makes t satisfy a degree-nine polynomial. For generic P nonzero, x=P/f(t)
and y=t f(t)^2/P^2 reconstruct a unique source point for each generic root.
On exceptional values, f and h_1 are coprime and nonzero at t=0, so no
positive-dimensional fibre is introduced.

Its nonproper set is the union of the two coordinate axes. The two curves
t=1 and t=1/3 give retained branches over P=0 ending at the missing charts
above the target origin. Along the ENTIRE source fibre P=0, J(P,Q_1)=1.
The failure of the Keller condition is elsewhere in the source, not a
Jacobian zero at those retained/missing endpoints.

This is not a Keller counterexample, and it does not satisfy every global
SG constraint: in particular, the two-axis target has no forced finite
identification cycle of the kind required for an actual Keller source.
The purpose is to refute the sufficiency of one-endpoint moments and
arbitrarily deep normal congruences, not to refute all-source constraints.

## 7. Source-family corollary and scope

Theorem A immediately gives an all-degree no-mate theorem for

    P=x f(x^r y)+R(x,y), r>=2,

where f is nonconstant with f(0)!=0 and every monomial of R has signed
weight i-r*j<=0. All lower terms are retained, including arbitrary
polynomials in x^r y and arbitrary polynomials in y. Here d=1 and k=r-1.
The witness polynomial is

    B(t)=integral_0^t f(s)^(r-1) ds.

At least one nonzero root of f has B(c)!=0. The scope is a signed-face
sector, not arbitrary RNS. Some special subfamilies may already be excluded
in the repository by other methods; this note makes no claim otherwise.

The stronger feature of Theorems A and B is that the argument does not
freeze the lower coefficients, assume simple face roots, discard translated
prefixes, or bound the mate degree.

## 8. Relation to existing work and what remains open

The classical exact-form and Newton–Puiseux mechanism is explicit in
Guccione–Guccione–Valqui, *The two-dimensional Jacobian conjecture and the
lower side of the Newton polygon*, arXiv:1605.09430v2, section 1,
especially Proposition 1.4, Theorem 1.5, and Corollary 1.6.
Primary text checked: https://arxiv.org/html/1605.09430v2

The polynomial-primitive proof here is written in full. The weighted
multipliers, all-root critical-value argument, arithmetic semigroup test,
and coherent blind-endpoint family should be audited against prior work;
no historical-priority assertion is made.

The general polynomial moment literature has composition phenomena, but
one must not import a univariate moment classification as a theorem about
an arbitrary two-variable target subalgebra without proving the reduction.

**Not proved:** every surviving actual Keller source has an applicable
signed face, or a target polynomial with the required canonical weight and
controlled highest part. In particular, semigroup gaps, directions outside
the hypotheses, and more general cancelled leading terms remain.

**Concrete next obligation:** apply the signed-face test to the ACTUAL
source faces and record exact surviving semigroup gaps. For a proposed
higher target multiplier, compute its actual leading part after all
cancellations, its polynomial y-primitive, and its values on the COMPLETE
set of corresponding fibre branches. Do not assume those values are
nonzero, and do not infer them from one endpoint.

## 9. Evidence and independent-review handoff

The included script executed 60 exact checks under the versions recorded
in verification.json. It checks the explicit native Jacobian for K=1, the
univariate factorization and coherence for K=1,...,4, selected moment
identities, and arithmetic applicability/nonapplicability controls.

These checks do NOT independently verify the author proof, establish
Newton–Puiseux coverage, prove universality from samples, or run the
repository gate.

The load-bearing fresh review questions are:

1. The exact-form identity on every branch of P=0, including meromorphic Q.
2. Existence of a Puiseux branch above EACH nonzero face root and invariance
   of the residue coefficient under every lower term.
3. Integrality of ell and the all-critical-values-zero polynomial lemma.
4. The common-power argument and nonnegative-semigroup restriction.
5. The all-K divisibility/coherence and all-moment proof of the control.

No graph node should be promoted from this author note alone.