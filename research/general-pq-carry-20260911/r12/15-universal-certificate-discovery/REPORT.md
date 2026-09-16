# R12-15: universal source-response certificates and an exact source-free defect curve

**Status: AUTHOR PROOF; independent mathematical review pending.**
**Unrestricted JC2, H9 and H10 remain OPEN.**

Base main: `4e547206fa4cb54efb3dbe521851959da1bd8575`.
Worker: `worker/r12-15-universal-certificate-discovery-20260916`.
Date: 16 September 2026.

This packet gives two universal algebraic results and one all-order calibration.
The first result is an explicit cyclic cokernel/Fitting certificate, not a rank
observation. The second is an exact all-depth source-equation elimination. The
calibration proves a literal all-order source ideal and shows why finite defect
support does not replace finite pair support or marked descent.

**Important distinction:** the matrix below is the response of the canonical
source to a change in one defect row. It is NOT the complete raw marked H10
matrix T. Its columns may change both members of the pair. No claim that its
separator annihilates T is made without an additional exact adapter.

## 0. Sources and novelty boundary

Read at the pinned base:

- `PLAN.md`, `AGENTS.md`, `docs/proof-graph.yaml`, and
  `docs/r11-integration-20260916.md`;
- `r10/01-h9-global-defect/001-source-defect-obstruction.md`,
  `003-canonical-source-of-global-defect.md`,
  `004-finite-marked-defect-consumer.md`, and
  `005-base-change-and-nilpotent-source-audit.md`;
- `r10/04-h10-universal-rees/01-exact-raw-module-and-orbit-filtrations.md`,
  `03-canonical-source-block-over-the-coefficient-ring.md`, and
  `05-universal-kernel-rank-and-marked-minor-cover.md`;
- `r10/09-h10-universal-adjoint/02-finite-cofactor-adjoint-atlas.md`;
- `r11/gordian-knot-universal-core/02-key-polynomial-differential-system.md`.

Here and below the short research paths are relative to
`research/general-pq-carry-20260911/`.

R10 already provides the canonical source, prescribed-unit Bezout inverse,
nonresonant division, degree-adapted row bounds, cofactor atlas, and the line
calibration with source ideal `(lambda^2)`. These are NOT claimed as new.
This packet adds an explicit Toeplitz conjugation of the source RESPONSE,
its cyclic quotient-valued separator and unit cofactor identity, an exact
all-depth elimination using it, and the three-parameter source ideal extending
that calibration. There is no claim of literature-wide novelty.

## 1. Universal coefficient-ring response theorem

Let A be any commutative Q-algebra, including zero divisors and nilpotents.
Let B in A[z] have degree d>=2 and leading coefficient b_d a **specified unit**.
Let theta be any element of A. Set n=d-1 and define

    H_theta(U) = U' - (theta/d)*quo(B'U,B),
    H_theta : A[z]_(<d)/A -> A[z]_(<d-1).

The quotient is ordinary polynomial division by B. Adding a constant to U
changes neither term. Use the bases z,...,z^n and 1,...,z^(n-1).
Write

    B/b_d = z^d C(1/z),
    C(X) = 1+c_1 X+...+c_d X^d.

Only finite coefficients of formal powers of this UNIT series will be used.
For a rational-polynomial exponent a, define A_0(a)=1 and

    r A_r(a) = sum_(i=1)^min(r,d) (((a+1)i-r)c_i A_(r-i)(a)).       (1)

Then A_r(a)=[X^r]C(X)^a. This follows by comparing coefficients in
C(C^a)'=a C' C^a. All denominators in (1) are nonzero integers.
Let P and W be the n by n upper triangular Toeplitz matrices

    P_(i,k) = A_(k-i)(theta/d),
    W_(i,k) = A_(k-i)(-theta/d)             (i<=k),                  (2)

with zero entries below the diagonal, indices 1<=i,k<=n.

### Theorem 1 (literal-ring diagonalization)

    PW=WP=I,
    H_theta P = P diag(1-theta,...,n-theta).                        (3)

In particular,

    det H_theta = product_(k=1)^n(k-theta).                         (4)

There is NO division by any k-theta, discriminant, root difference, interior
coefficient, or generic minor. The identities commute with arbitrary base
change, including theta=k+epsilon with epsilon^2=0.

**Proof.** The inverse identity is truncated multiplication of C^(theta/d)
and C^(-theta/d). Put g(z)=C(1/z)^(theta/d). The k-th column of P corresponds
to the strictly positive polynomial part U_k=[z^k g(z)]_(>0). Since

    g'/g = (theta/d)(B'/B-d/z),

and B'/B has order z^-1 at infinity,

    H_theta(U_k)
      = [U_k'-(theta/d)(B'/B)U_k]_(>=0)
      = (k-theta)[z^(k-1)g(z)]_(>=0).

Discarded nonpositive terms of z^k g contribute no nonnegative term after
this operation. The last expression is exactly the k-th column of the
right side of (3). Polynomial division agrees with taking the polynomial
part of B'U/B because b_d is a unit. This proves (3), hence (4). These
arguments are identities in finite coefficients of formal series, not an
assertion of rationality or global polynomial descent. QED.

For example, for B=z^3+c_1 z^2+c_2 z+c_3,

    H_theta = [[1-theta, c_1*theta/3], [0,2-theta]],
    P       = [[1, c_1*theta/3], [0,1]].

This small display is a calibration of the all-d proof, not its evidence.

## 2. A cyclic cokernel and an explicit quotient-valued separator

Set

    p(theta)=product_(k=1)^n(theta-k),
    q_k=product_(l!=k)(k-l) in Q*,
    E_k(theta)=product_(l!=k)(theta-l)/q_k,
    eta=(E_1,...,E_n)W,
    zeta=-(1/q_1,...,1/q_n)W,
    v=P*(1,...,1)^transpose.

Every expression is polynomial over the stated coefficient algebra.

### Theorem 2 (complete source-response certificate)

The following are exact identities and an exact cokernel description:

    eta H_theta = p(theta) zeta,
    eta v = 1,
    coker H_theta --[r] |-> [eta r]--> A/(p(theta)) is an isomorphism. (5)

Consequently

    r in image H_theta  <=>  eta r in p(theta)A,
    Fitt_0(coker H_theta)=Ann(coker H_theta)=(p(theta)),
    Fitt_1(coker H_theta)=A.                                        (6)

These are literal ideal and module statements, NOT statements about reduced
points. A scalar functional into A need not detect this torsion cokernel;
the quotient-valued target in (5) is essential.

**Proof.** Equation (3) reduces the cokernel to the direct sum of
A/(theta-k). The ideals (theta-k) are pairwise comaximal because their
differences are nonzero rational integers, hence units. Chinese remainder
identifies that direct sum with A/(p), through the displayed E_k. Explicitly,
E_k(k-theta)=-p/q_k and sum E_k=1, giving both identities in (5). If eta r
belongs to (p), reduction modulo each (theta-k) forces (Wr)_k to belong to
(theta-k). Choose a_k with (k-theta)a_k=(Wr)_k and reconstruct r=H_theta Pa.
Conversely (5) kills every image vector modulo p. Surjectivity follows from
eta v=1. This proves the precise kernel and quotient description even over
nonreduced A. Formula (6) follows from the cyclic presentation. QED.

There is also a printed unit-ideal certificate in actual cofactors. With

    K=P diag(1/q_k) W,

one has

    trace(K adj(H_theta)) = (-1)^(n-1).                             (7)

Indeed conjugating the adjugate reduces (7) to the Lagrange identity
sum E_k=1. Thus the (n-1)-minors generate the unit ideal by an explicit
combination, rather than by testing field-valued ranks.

The standard general algebra used here agrees with Stacks Project,
Tags 00DT (Chinese remainder) and 07ZA (Fitting ideals and base change),
HTML checked 16 September 2026. The displayed identities themselves give
self-contained proofs in this presentation.

### Resonant specialization

If theta=k is a rational integer in 1,...,d-1, then p=0, the cokernel is A,
and the complete scalar separator is

    L_k(r)=[z^-1] r(z) z^-k C(1/z)^(-k/d).                          (8)

This is row k of W specialized at theta=k. It annihilates every column of
H_k and has coefficient 1 on r_(k-1). The nonconstant polynomial part of
z^k C(1/z)^(k/d) is a normalized right-kernel generator. If theta is a
rational number outside 1,...,d-1, every diagonal factor is a unit and
H_theta is invertible. In particular theta=0 is not a response singularity.

For theta=k+epsilon, epsilon^2=0,

    det H_theta = (-1)^k (k-1)! (n-k)! epsilon,                     (9)

not zero as an element of the dual-number algebra. Replacing this by its
reduced value loses the actual Fitting ideal.

## 3. Exact attachment to the R10 canonical source and all-depth identity

Use the terminal-contact notation, DISTINCT from the H6 source-edge alpha,beta:

    alpha_c=mD, beta_c=nD, S=(m+n)D, M=mnD>S,
    C=beta_c h'k-alpha_c hk' in A*,
    B=k^m-Lambda h^n, d=(mn-m-n)E+1.

R10 gives B'I+BJ=1 over the actual contact coefficient algebra, with only
prescribed unit scalars inverted. Thus e -> rem_B(Ie) identifies the entire
low-degree defect space A[z]_(<d) with U in A[z]_(<d).
At row j>=1 the exact new-row equations, with all earlier rows fixed, are

    e_j=B'U_j+MBV_j,
    sigma_j=C(U_j'+(S-j)V_j)+R_j,
    e_j=d_j-T_j.                                                    (10)

Here R_j and T_j contain ALL nonlinear earlier-row products.

Vary the degree-<d defect remainder by

    delta e_j=rem_B(B'u),  deg u<d.

Then the exact changes of the canonical row and source are

    delta U_j=u,
    delta V_j=-quo(B'u,B)/M,
    delta rho_j=C H_(theta_j)(u),
    theta_j=d(S-j)/M.                                               (11)

The last change has degree <d-1; hence it is already a canonical remainder.
Uniqueness of R10's canonical construction identifies it with the actual
source change. This is affine-linear in the CURRENT row variables, not a
linearization that drops their effects on later rows.

### Theorem 3 (all-depth determinant and exact elimination)

For any finite depth N, parameterize the degree-<d part of each defect row
in the basis rem_B(B'z^k), k=0,...,d-1. Keep its higher part, all constant
coordinates k=0, and all other parameters as additional variables. The
map from its nonconstant coordinates a_(j,k) to canonical sources is
polynomial and triangular in j, with exact block diagonal C H_(theta_j).
Therefore its block Jacobian determinant is

    D_N=C^(N(d-1)) product_(j=1)^N product_(k=1)^(d-1)
                                    (k-d(S-j)/M),
    D_0=1,
    D_N=C^(d-1) product_(k=1)^(d-1)(k-d(S-N)/M) D_(N-1).           (12)

This proves the identity at every N, not only the checked depths.
More strongly, perform the invertible change (2) at each row. Every
nonzero diagonal factor is a rational unit. Solve those row coordinates
by polynomial substitution into EVERY later row and mark. At a resonant
row exactly one scalar equation and one extra free coordinate remain.
The k=0 constant coordinate is retained at every row.

With g=gcd(M,d) and q=M/g, the entire list of possible source-response
resonances is

    j=S-rq, k=(d/g)r,
    1<=r<=floor((S-1)/q).                                          (13)

Thus all occur strictly before S. The row j=S is handled with its constant
coordinate retained and has the unit diagonal 1,...,d-1. There are at most
floor((S-1)g/M) residual scalar SOURCE equations before imposing the other
marks, regardless of how far N extends beyond S.

**Proof.** At index j the expressions R_j,T_j depend only on previous
indices, while (11) is the exact current-row dependence. This gives the
triangular map and (12) by the chain rule. For elimination, use (3) as an
invertible polynomial change, not a smoothness inference from a Jacobian.
Each unit diagonal equation solves one variable exactly. Substitute its
polynomial value in all subsequent equations; at the unique zero factor
its equation remains and its variable remains free. This is an isomorphism
of the literal quotient algebras, proved successively by eliminating a
variable with unit coefficient. Integer divisibility M|d(S-j) gives (13).
Since 0<S<M, its listed k are automatically in 1,...,d-1. QED.

### Exact consumer scope

R12-10 and R12-12 can use (11)-(13) to compress the canonical-source layer
of the finite one-defect consumer. R12-01/02 can apply the resulting change
of variables to full H9 incidence ideals before kappa-saturation. The
actual stopping index and full inverse-source/finite-support equations of
R10-01/004 must still be used.

This does NOT declare low-degree defect coefficients free on an actual
marked H9 fibre. Introduce them in the ambient coefficient presentation,
retain their equality to the original coefficient vector, and transform
those equalities together with all marks. Any identifications, deck
characters, zero coefficients, both endpoint marks, source constants,
and nonlinear equations are substituted, not discarded. Higher defect
coefficients are not removed.

R12-03 may consume (5) only AFTER an exact full-system block reduction or
chain map has identified this block in its complete raw T. In general (11)
changes F as well as G; it is not automatically an H10 left syzygy. The
missing source-survival/global-mark theorem remains explicit. No symbolic
alpha,beta,d_T source-edge remainder for unrestricted H9 is claimed here;
the universally treated parameters are d,M,S,j in the actual contact
source-response block.

## 4. An all-order three-parameter source ideal and the double-point slice

This is a DISCOVERY CALIBRATION at (m,n,D,E)=(2,3,1,1), upgraded to an
exact all-order identity, not a statement about all degree pairs.
Set

    h=z^2+1, k=z^3+(3/2)z, C=-3,
    B=-(3/4)z^2-1,
    Delta=t^6 B+lambda t^4+mu t^2+nu.

Let I_source be the ideal in Q[lambda,mu,nu] generated by ALL coefficients
of ALL positive-index canonical source rows.

### Theorem 4 (literal source ideal, not its radical)

    I_source=(mu+lambda^2/3, nu-lambda^3/27).                       (14)

**Proof.** The exact recursion through row 6 gives

    rho_4=-lambda^2/3-mu,
    rho_6=-10lambda^3/27-4lambda*mu/3-2nu.

For g_1=mu+lambda^2/3 and g_2=nu-lambda^3/27,

    g_1=-rho_4,
    g_2=(2lambda/3)rho_4-rho_6/2.                                  (15)

Thus (g_1,g_2) is contained in I_source. For the reverse inclusion, put
 a=lambda/3 and define the EXACT rational completion

    F=t^2-a+z^2 t^6/(t^2-a)^2,
    G=(3/2)z t^3+z^3 t^9/(t^2-a)^3.                               (16)

Direct differentiation and multiplication prove

    J_(z,t)(F,G)=-3t^4,
    G^2-F^3=-(3/4)z^2 t^6-(t^2-a)^3.                              (17)

For an elementary source check, put v=t^2-a and X0=z t^3/v. Then
F=v+X0^2 and G=X0^3+(3/2)X0 v. Their Jacobian in (X0,v) is -(3/2)v,
while J_(z,t)(X0,v)=2t^4/v, proving the first identity. Their binomial
identity is -v^3-(3/4)X0^2 v^2, proving the second.

Expand (16) at infinity. It has the prescribed contact and coefficients
in Q[lambda,z], and its defect is precisely the prescribed Delta modulo
(g_1,g_2). Every lower source is zero by (17). Canonical uniqueness over
the literal quotient algebra therefore makes EVERY canonical rho_j zero
modulo (g_1,g_2). This is an all-order containment, not finite-jet inference.
Together with (15) it proves (14). QED.

Setting mu=nu=0 in the literal ideal gives

    (lambda^2/3,-lambda^3/27)=(lambda^2),                            (18)

exactly the prior R10 nonreduced line calibration. The full three-parameter
source-free scheme in (14) is a reduced smooth curve; this particular line
intersection is nonreduced. Therefore the line calibration alone must not
be used to infer the structure of the entire source-free defect scheme.

For lambda!=0 over a characteristic-zero field, (16) is NOT a Laurent
polynomial pair. In its z^2 coefficient, the remainder of t^6 modulo
 t^2-lambda/3 is lambda^3/27!=0. Since t^2-lambda/3 is relatively prime
to t, localizing t does not remove the denominator. This is an exact
failure of finite pair support; it is not a Keller counterexample or an
actual globally marked H6 pair.

The calibration thus refutes any proposed certificate that uses only a
finite defect, this contact and vanishing canonical source, while dropping
finite pair support/descent. It does NOT refute H9/H10 with their full marks.
It also supplies a later-row control: correcting only mu=-lambda^2/3
kills rho_4 but leaves rho_6=2lambda^3/27 until nu is corrected. A fixed
prefix never substitutes for the complete system.

## 5. Countercontrols and verification

`python3 check.py --json results.json` passes **719 exact assertion groups**.
The assertions reject floating expressions. Independent oracles use actual
polynomial differentiation/division, finite binomial expansion, direct
cofactors, and direct rational source/defect differentiation.

Recorded finite verification ranges:

- generic independent B coefficients and symbolic theta: d=2,...,9;
- every resonant k=1,...,d-1 in that range; direct cofactors d=2,...,6;
- zero/interior-zero, repeated-root and dual-number coefficient controls;
- theta=k+epsilon, epsilon^2=0, for d=2,...,7 and every resonant k;
- symbolic M,S,C with arbitrary earlier-row quadratic couplings at
  d=2,3,4 and N=1,2,3, as regressions of the all-N proof;
- the literal source ideal calibration through its generator rows 4 and 6,
  PLUS exact rational identities (17) proving the all-order containment.

A fixed-coordinate covector fails already at
B=z^3+3z^2+z+1, theta=1; the coefficient-adapted row (8) succeeds.
Repeated-root B controls test Theorems 1-2 ONLY: B' is then not necessarily
invertible modulo B, so these are not smuggled into the unit-source contact
adapter of section 3. A nonunit leading coefficient is outside the explicit
scope. No coefficient fraction field, reduced rank chart, root selector,
fixed raw row template, naive place identity or fixed-V descent is used.

The all-degree statements are proved in sections 1-3. The all-order scheme
statement is proved in section 4. The finite checks are regression evidence,
not a replacement for independent mathematical review.

## 6. Delivery and remaining obligation

Files: this report, `certificates.py`, `check.py`, `results.json`, the frozen
working packet, and `integration.json` with proposed graph/checker metadata.
The standalone exact checker was executed locally. The full repository gate
`python3 scripts/gate.py` was NOT run: the workspace had connected-file reads
and writes, but direct git clone failed because github.com was not resolvable.
No PROVED HERE promotion or main-branch update is requested by this packet.

**Precise remaining obligation:** after the exact transformations above,
prove a surviving resonance/global-mark/source-descent remainder is a unit
multiple of a power of kappa, or produce a full incidence ideal certificate.
Neither the Fitting generator for this response block nor the source-free
curve supplies that missing universal nonvanishing. They provide explicit
certificate generators, a scheme-faithful elimination, and stronger controls
for the universal workers to consume.
