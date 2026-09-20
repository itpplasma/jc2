# D0-08: nonmonic full normal forms and finite-boundary multiplicities

2026-09-20. AUTHOR-PROOF; fresh independent Luna review required.
Author: GPT-6 Astra Pro, D0 frontier continuation.
Novelty: NOVELTY-UNRESOLVED. No historical-priority claim.
No polynomial Keller counterexample or unrestricted JC2 proof.

Pre-write main: 91662c538a062a749747aa0a548cb24d7e459967.
The comparison from 45599b0bd01e7a7c440d14d69092974f8aa6ea78 through
c5ae7ee234081691982b232fa9fae36a1237cb63 includes D0/07, B0/E packets,
and a PLAN/ledger update about A0's differential-hull residue. PLAN was
read; none of those other-lane mathematical statements is used here.
The last comparison changes only B0/07. Only the D0 write scope is changed.

Dependency: D0/07-parameter-onset-and-all-degree-monic-obstruction.md,
author commit d5a7c2025ce352f6c821dca47cccdfea2b12b47d. Its parameter-onset
argument is extended and restated below, not treated as independently reviewed.
D0/04 supplies the literal native decoder; its bracket/trace adapter is
retained with its AUTHOR-PROOF status.

## Contract and changed mechanism

CLAIM: exclude a full, arbitrary-support NONMONIC family in R_n by bounding
the poles of its canonical time form at every source and missing place.
The top r-coefficient may depend on BOTH u and q. There are no bounds on
coefficient degrees or on the rational mate. Only explicitly stated
multiplicity and nonvanishing hypotheses remain.

SOURCE:

    R_n=C[u,q,r]/(q^n-u-u^2r), n>=2,
    {u,q}=u^2, {u,r}=n q^(n-1), {q,r}=1+2ur.

Let M>=1 and use the literal unique normal form

    F=sum_(j=0)^M sum_(i=0)^(n-1) b_(j,i)(u) q^i r^j,
    b_(j,i) in C[u].                                    (1)

Let A(u,q)=sum_i b_(M,i)(u)q^i be the nonzero top r-coefficient. Set

    e=deg_q A,  a(u)=b_(M,e)(u),
    N=nM+e,  m=2M,  d=deg_u a.                         (2)

The degrees in (2) are exact degrees of this supplied polynomial, not
coordinate-invariant quantities and not inferred from an RNS reduction.

CONSUMER: D0_PSEUDOPLANE_BRACKET_ONE is narrowed from the monic-r family to
the nonmonic family in Theorem NM below. No arbitrary-source monic-key or
normal-form-existence bridge is supplied. No A0/B0/C0/E red parent is closed.

## 1. Parameter onset at infinity with variable leading coefficient

Let H_0(u,z) in C[u,z] have degree N>=1 in z, leading coefficient a(u)!=0,
and let p be transcendental over C. At a branch over u=infinity of

    H_0(u,z)=p u^m,                                     (3)

write E_infty for the leading u-exponent of H_(0,z). Then

    E_infty >= m-(m-deg a)/N.                          (4)

Proof. Work over k=algebraic closure of C(p). Choose a uniformizer t with
u=t^(-ell). In the Laurent expansion of z, let lambda be the greatest
u-exponent whose coefficient c is not in C. It exists because (3) has the
transcendental parameter on its right side. Its earlier terms form a finite
Laurent polynomial beta with coefficients in C. The coefficient c is
transcendental over C, since C is algebraically closed.

Expand the finite polynomial H_0(u,beta+u^lambda Z). If L is its greatest
u-exponent and P_L(Z) its nonzero leading polynomial, the coefficient of
Z^N gives L>=deg(a)+N lambda. Substitution of the actual branch shows L=m:
L>m would give P_L(c)=0, impossible; L<m could not give p u^m. Moreover
P_m(c)=p and P_m'(c)!=0. Thus H_(0,z) has leading exponent m-lambda, and
lambda<=(m-deg a)/N proves (4). No leading-root simplicity is assumed.

This is exactly where monicity can be weakened: it is the degree of the
actual leading coefficient, not division by that coefficient, that enters.
No new poles are hidden by making a nonconstant a into a unit.

## 2. Parameter onset at a nonzero finite base value

Fix alpha in C*, put v=u-alpha, and let sigma=ord_alpha a. On any branch
of (3) over u=alpha, let E_alpha denote the v-valuation of H_(0,z), with
rational valuations normalized by v(v)=1. Then

    E_alpha <= sigma/N.                               (5)

Proof. Write z as a Laurent series in v^(1/ell). Let lambda be the LEAST
exponent with coefficient c not in C, and beta the finite earlier prefix.
The coefficient c is again transcendental over C. The least exponent L of
H_0(alpha+v,beta+v^lambda Z) must be zero, because the right side of (3)
has leading coefficient p alpha^m. A negative L would require the nonzero
polynomial P_L(c) to vanish; a positive L misses that leading coefficient.
Thus P_0(c)=p alpha^m and P_0'(c)!=0.

The coefficient of Z^N has valuation sigma+N lambda, so
0=L<=sigma+N lambda. The derivative H_(0,z) has valuation -lambda.
Therefore E_alpha=-lambda<=sigma/N, as claimed. The argument includes
branches on which z has a genuine pole and arbitrarily repeated clusters.

For the canonical time form with {u,z}=u^2,

    eta=u^(m-2) du/H_(0,z),                            (6)

this gives at a point with v=t^ell

    ord_t eta >= ell(1-sigma/N)-1.                    (7)

In particular sigma<=N implies at most a simple pole, and sigma<N implies
regularity. Finite points cannot be silently dropped: (7) checks even the
ones absent from the affine source.

## 3. A more precise bound at u=0 and a nonzero limiting root

Suppose z tends to rho in C* on a branch over u=0, and rho is a root of
H_0(0,z) of exact multiplicity tau. Then

    ord_t eta >= ell(m/tau-1)-1.                      (8)

Proof. The least parameter-dependent exponent lambda is now positive; the
constant term rho and every preceding coefficient lie in C. In the finite
expansion H_0(u,beta+u^lambda Z), the least exponent L must be m, by the
same transcendence argument applied to p u^m. The coefficient of Z^tau has
valuation exactly tau lambda: the tau-th z-derivative of H_0 evaluated at
u=0,z=rho is nonzero, and beta tends to rho. Hence m=L<=tau lambda.
Differentiation gives v_u(H_(0,z))=m-lambda. Formula (6) consequently has
order ell(lambda-1)-1, which yields (8).

Thus tau<=m gives at most a simple pole at this extra finite-u place. This
uses the ACTUAL finite-root multiplicity, not total polynomial degree.

## 4. The quantified nonmonic theorem

THEOREM NM. In the full normal form (1), assume

    (H1) a(0)!=0 and A(0,0)!=0;
    (H2) every root alpha of a(u) has multiplicity <=N;
    (H3) every root rho of A(0,q) has multiplicity <=2M.

Then there is no G in Frac(R_n) satisfying {F,G}=kappa in C*.
The original polynomial P=F(phi_n)/n has no rational Jacobian mate in
C(x,y), and in particular no polynomial mate of any degree.

All coefficients b_(j,i) are arbitrary subject only to (H1)--(H3). Their
u-degrees, the number of their monomials, M and n are unbounded. Because of
(H1), roots in (H2) and (H3) are nonzero. Constant polynomials have no roots,
so the corresponding multiplicity condition is vacuous.

### 4a. Derive the exact cleared generic-fiber equation

On u!=0 substitute r=(q^n-u)/u^2 and form

    H_0(u,q)=sum_(j,i) b_(j,i)(u)
                        u^(2(M-j)) q^i(q^n-u)^j.      (9)

Then F=H_0/u^m with m=2M. Every term with j<M has q-degree at most nM-1;
the top r-level has degree nM+e. Thus (9) has EXACT q-degree N from (2),
with leading coefficient a(u), and

    H_0(0,q)=q^(nM) A(0,q).                           (10)

The actual generic fiber in its original function field is H_0-pu^m=0.
The genuine source remains the smooth surface X_n and polynomial (1).
Neither denominator clearing nor the possibly singular plane model (9)
is called a new polynomial source or a polynomial coordinate change.

### 4b. Infinity is controlled on EVERY branch

By (4), with the actual leading degree d>=0,

    E_infty-(m-2) >= 2-(m-d)/N >=1,                   (11)

since N=nM+e>=2M=m. The time form (6) therefore has at most simple poles
on all branches over u=infinity. Usually the inequality is strict and it
is regular. This conclusion uses no finite-place hypothesis and covers all
leading-root clusters of (9).

### 4c. Every nonzero finite u-value is controlled

If a(alpha)!=0, the generic fiber is locally finite in q over u there;
r=(q^n-u)/u^2 is also regular. The point belongs to the actual affine
source fiber, which is smooth at a transcendental generic value. Its
unit-time form is regular.

If a(alpha)=0, a branch can be missing because q and r acquire poles.
Hypothesis (H2) and (7) nevertheless give at most simple poles of eta on
EVERY branch. No assertion that such a branch lies in X_n is needed.
Alternatively (7) with sigma=0 also handles all the former non-root points.

### 4d. All branches over u=0 are retained

Because a(0)!=0, q is integral over the local u-ring by (9); it has a finite
limit. By (10) that limit is either 0 or a root rho of A(0,q).

If q tends to 0, (H1) makes A(u,q) a unit in the corresponding valuation
ring. In the actual equation (1)-p, a pole of r would make its M-th power
strictly dominate every lower r-power, a contradiction. Thus r is regular
too. This point belongs to the actual affine generic source fiber, where
the unit-time form is regular. This uses the polynomial source equation,
not illegal substitution into r=(q^n-u)/u^2 at u=0.

If q tends to rho!=0, then r generally has a pole. Formula (10) says rho
has the same multiplicity in H_0(0,q) as in A(0,q). Hypothesis (H3) and (8)
give at most a simple pole of eta there. These extra finite places are
explicitly included; they are not identified with the q=0 source branch.

### 4e. Exactness cannot occur

The bracket on X_n is everywhere nondegenerate, so the canonical time form
of the generic F-fiber is a nonzero rational differential. On u!=0 it is
(6). If {F,G}=kappa, direct relative differentiation gives dG=-kappa eta.
Sections 4b--4d show that eta has at most simple poles on the COMPLETE
smooth projective normalization of every geometric generic-fiber component.
An exact differential of a nonconstant rational function has a pole of
order at least two wherever that function has a pole. Hence a rational
primitive here could have no poles at all and would be constant on the
complete curve. This contradicts eta!=0. It proves the surface statement.

For the native statement use L=C(x,y), K=phi_n^*Frac(R_n), [L:K]=n. The
derivation J(F(phi_n)/n,-) restricts to X_F. A rational native mate would
therefore give a rational surface mate via (1/n)Tr_(L/K). Finite separable
field trace commutes with derivations by uniqueness of algebraic derivation
extension and the sum-over-embeddings formula. No trace-regularity premise
is imposed. This proves the asserted arbitrary-native-mate exclusion.

## 5. Explicit large subfamilies and a construction boundary

COROLLARY S. If the top coefficient is A(u) alone, A(0)!=0, and every root
of A has multiplicity <=nM, then

    F=A(u)r^M+sum_(j<M,i<n) b_(j,i)(u)q^i r^j

has no rational mate, with arbitrary lower coefficients and degrees.
Here e=0 and (H3) is vacuous. This strictly extends the monic-r theorem:
no division by A and no omission of its zeros occurs.

COROLLARY Q. If A(u,q)=A(q), A(0)!=0, and every root of A has multiplicity
<=2M, with deg A<n, the same conclusion holds for arbitrary lower levels.
The top coefficient genuinely depends on q; this is not an affine-r
constant-leading hypothesis disguised by a rational transformation.

For n=2 or n=3, the degree bound deg_q A<n already makes (H3) automatic
for M>=1. With (H1), only excessively repeated roots of the highest-q
coefficient a(u) can escape the displayed criterion in those dimensions.
This is a statement about the supplied R_n family, not about JC2 generally.

In the scalar-leading class with A(0)!=0, any surviving rational-time
construction must therefore have a root of A of multiplicity >nM. The next
D0 construction should address that high-multiplicity sector rather than
raise a dense support cap in the already excluded family.

## 6. Controls and limitations

1. Strict versus weak inequalities matter. The n=2, M=1 monic control
   F=r has simple nonzero infinity residues, as computed in D0/07. It is
   excluded because exact differentials have no simple poles, not because
   all differentials in this theorem are holomorphic.

2. The finite multiplicity threshold has a sharp local meaning. In the
   local equation v^sigma z^N=p with p transcendental, take sigma=N+1 and
   v=t^N. Then

       dv/(N v^sigma z^(N-1))=p^(-(N-1)/N) t^(-2)dt,

   a second-order exact differential. With sigma=N the form is a nonzero
   scalar times dv/v, a simple-pole differential. This is a local control,
   NOT a global polynomial Keller pair and NOT an existence claim for the
   high-multiplicity R_n sector.

3. (H1) is not generic bookkeeping that may be dropped. If a(0)=0, q can
   have a pole at u=0; if A(0,0)=0, the zero-q branch can have a pole in r.
   The present finite-place proof then fails exactly at section 4d. D0/07's
   rational control F=q^2-1/u illustrates a genuine missing finite place,
   although it is not regular in R_n.

4. Generic smoothness is used ONLY for the actual affine generic F-fiber.
   On a smooth characteristic-zero surface, a curve contained in the
   critical locus has constant F-value; there are finitely many critical
   components and isolated critical points. A transcendental value avoids
   them. No claim of smoothness of every special fiber or every cleared
   plane model is made.

5. The theorem does not cover r-degree zero, arbitrary zeros at u=0,
   excessively repeated nonzero leading roots, or an unspecified source
   transformation purporting to force (H1)--(H3). Such a transformation
   would be an additional theorem, not a consequence of this packet.

## 7. Finite independent Luna obligations

- Rebuild the largest/least parameter-dependent coefficient arguments at
  infinity, finite nonzero alpha, and u=0. Check both inequality directions,
  especially sigma+N lambda>=0 and m<=tau lambda.
- Reconstruct (9)--(10) from the unreduced original normal form (1), including
  all q residue classes and arbitrary lower coefficient degrees.
- Audit all branches over u=0 separately. The q=0 branch uses A(0,0), whereas
  each nonzero rho branch uses its actual multiplicity; neither substitutes
  for the other. Check the local integrality of q from a(0)!=0.
- Check the canonical form's signs and valuations, exactness on the complete
  curve, and the trace adapter to arbitrary native mates.
- Replay the simple/second-order local controls and a q-dependent example
  such as n=3, M=1, A(q)=(q-1)^2. A replay is calibration only, not proof of
  the universal quantifiers or a global constructor.

Execution: live GitHub reads/comparisons, reading the updated PLAN, and the
written proofs above. No CAS, gate, Lean build, or independent review ran.
A targeted public-source search returned irrelevant material and did not
establish priority; no result from that search is imported. This remains
AUTHOR-PROOF with unresolved novelty. Shared graph/bibliography changes are
proposals for integration, not edits outside the assigned write scope.
