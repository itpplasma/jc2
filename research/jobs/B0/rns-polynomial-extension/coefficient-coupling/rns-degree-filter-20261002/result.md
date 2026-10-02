# Literal RNS source-degree filter: the g=1,2 families are already inverse cases

2 October 2026. Controller source-adapter audit of an already imported theorem.
Fresh independent review of THIS RNS adapter is pending. No JC2 promotion.
Base: e7cde72619ab46534ba422e694151ab2255100ea.
Owner: B0/rns-polynomial-extension/coefficient-coupling.
Consumer: B0_NEW_GLOBAL_INPUT; application to RNS_SCOPE_ASSEMBLY.

## 1. Exact conclusion and the missed connection

Let S=C[x,y], R=C[P,Q], K=Frac(R), L=Frac(S), and let
J(P,Q)=kappa in C*. Suppose the complete polynomial supports lie in

    supp P subset [0,rgp] x [0,rgq],
    supp Q subset [0,sgp] x [0,sgq],

with nonzero coefficients at their respective northeast corners. Assume
p,q,g are positive integers, gcd(p,q)=1, 1<r<s and gcd(r,s)=1.
Then the already imported Moskowicz Theorem 2.6 implies

    g in {1,2}  =>  (P,Q) is a polynomial automorphism.          (1)

Consequently an actual noninverse literal RNS source must have g>=3.
No bound on p,q,r,s or any lower coefficient degree is imposed. Closed
rectangles suffice: lower terms on either edge need not vanish. In
particular q=1 is included; q here is an exponent, NOT a W16 cover index.
No common Laurent gap, chosen missing prime, primitive Hamiltonian,
minimum-degree assumption, or generic target center is required for (1).

This closes the entire alleged counterexample endpoint r=2,s=3,g=1
before the W,A,B,Z3,Z5 remainder constructions. It also closes g=2 in
all reduced degree ratios. This is an application of known mathematics,
not a new Jacobian conjecture theorem or a new literature-priority claim.

## 2. Primary source, exact version and read depth

Vered Moskowicz, A variation on Magnus' theorem and its generalizations,
arXiv:1810.08202v2, 24 October 2018:

    https://arxiv.org/pdf/1810.08202v2

Read Notation 1.3 (printed page 2), the proof preceding Theorem 2.6 and
Theorems 2.6-2.7 (printed page 5), and Proposition 4.1 (printed page 8).
The PDF page images for printed pages 2 and 5 were inspected as well as
parsed text. Proposition 4.1 explicitly records the same exclusion for
the classical rectangular counterexample form, in different notation.
The author proof uses the degree-gcd inverse criteria and Dirichlet's
theorem; those imported results have not been reproved here.

Before external retrieval, the repository's review was read:

    research/jobs/W16/moskowicz-w16-filter/review-independent-luna-low/review.md
    Git blob f3180021b40a0e47ea86a5ff49a2fb84d4301e6c at the pinned base.

That review already states Theorems 2.6-2.7 with precisely the relevant
hypotheses and applies the common-leading-coefficient gcd filter to W16.
Its reported primary-PDF SHA256 is
4790578517ab09c7b36ce408271489c21fd8b1a6b2a64ee0dd5cb643236227e9.
This hash is inherited provenance, NOT a new byte-level verification.
The named PDF path was unavailable through contents reads at the current
base and the old cited source base. The public exact-version PDF was
therefore read through the browser. A local download failed; no new PDF
bytes, checksum, independent reviewer or local literature copy are claimed.

## 3. Direct same-source application of Theorem 2.6

To avoid collisions with the source remainders A,B, write A_M,C_M for
Moskowicz's two gcd parameters. As polynomials in y, the ACTUAL outputs
have

    n_P=deg_y P=rgq,  u_P=deg_x(lc_y P)=rgp,
    n_Q=deg_y Q=sgq,  u_Q=deg_x(lc_y Q)=sgp.

The leading-coefficient degrees follow from the nonzero corner and the
closed rectangles, even if lc_y P and lc_y Q have lower x terms.
Since gcd(p,q)=1,

    A_M=gcd(n_P,u_P)=rg,
    C_M=gcd(n_Q,u_Q)=sg,
    gcd(A_M,C_M)=g.                                         (2)

All positivity and reduced-ratio hypotheses are satisfied:

    u_P*u_Q != 0,
    u_P/A_M=u_Q/C_M=p,
    n_P/A_M=n_Q/C_M=q.                                     (3)

Theorem 2.6 applies when gcd(A_M,C_M) is 1 or 2. Equations (2)-(3)
prove (1). This is a direct application on S, not a W16-chart transfer.

For the repeatedly studied r=2,s=3,g=1 endpoint, A_M=2 and C_M=3.
Theorem 2.7 independently gives an inverse because either parameter is
prime. Thus no low-p bound, mixed-branch analysis or cofactor remainder
is needed to dispose of a NONINVERSE source in that endpoint.

In the notation of rectangle-source.md, u=gp and v=gq, so

    g=gcd(u,v).

This g is neither the source extension degree mu, a root-cover degree,
nor the Hamiltonian leading exponent N. Renaming a different parameter
g does not preserve the calculation.

## 4. A second derivation via an explicit source automorphism

This checks the same conclusion without relying on the notation in
Theorem 2.6. Choose an integer ell>1 such that ell_prime=p+ell*q is
prime. Such integers exist by Dirichlet because gcd(p,q)=1. Set

    sigma(x,y)=(x,y+x^ell), sigma^-1(x,y)=(x,y-x^ell),
    P_sigma=P(x,y+x^ell), Q_sigma=Q(x,y+x^ell).

For each monomial x^i y^j in the P rectangle, its substituted degree is
i+ell*j. The northeast term uniquely maximizes this number. Thus

    deg P_sigma=rg*(p+ell*q),
    deg Q_sigma=sg*(p+ell*q),
    gcd(deg P_sigma,deg Q_sigma)=g*ell_prime.                 (4)

No cancellation at the top is possible; each other support point is
strictly smaller in at least one coordinate. The nonzero Jacobian is
preserved because sigma has determinant one. If g=1 or 2, (4) is prime
or twice a prime. The degree-gcd criterion recalled as Theorem 1.1 in
the same paper implies that (P_sigma,Q_sigma) has a polynomial inverse.
Composing with sigma gives a polynomial inverse for the original pair.

This source shear can raise the degrees. It is used to apply an inverse
criterion, NOT as a supposed minimum-counterexample descent. The map on
R,S,K,L is the same explicit source isomorphism; no field extension,
quotient, local monicity or unproved new polynomial pair is introduced.

## 5. Consequences for the present research route

The reviewed minimum-counterexample source entrance in

    research/jobs/W16_GLOBAL/algebra/global-obstruction-descent/
    global-leading-cofactor-20261001/rectangle-source.md

supplies exactly the closed rectangles needed above. Accordingly its
remaining noninverse range must include the filter g>=3. In d=rg,e=sg
notation this gives d>=6 and e>=9, but does not impose a finite bound.

The recent g=1 primitive 2:3 packets remain valid conditional algebra:
a correct theorem under impossible noninverse hypotheses is not refuted.
Their universal lemmas may also have uses outside that endpoint. However,
further g=1 or g=2 counterexample subcases are not new JC2 frontier work.
Their stated open tails should not be used to justify fresh profile work.
No frozen proof, review, running packet or historical evidence is deleted.

The fifth-remainder normal-projection calculation attempted during this audit
is not needed to close this endpoint and is not counted as progress on an
unexcluded counterexample family.

The canonical proof graph is unchanged: no new independently reviewed
node, global sign, inverse theorem or JC2 status is asserted. The B0
coefficient-coupling capsule is gated on fresh review of this exact adapter
before another g=1/g=2 continuation. Its old x-pole review remains evidence
only for the x-pole theorem, not a review of this packet.

## 6. Residual and hostile tests

This does NOT prove g=1 or g=2 for a general source. For example the
parameter contract

    p=5,q=2,r=2,s=3,g=3

has A_M=6,C_M=9 and gcd(A_M,C_M)=3. The reduced ratios are equal, so
Theorem 2.4's UNEQUAL-ratio hypothesis fails; Theorem 2.6's gcd clause
fails; and neither 6 nor 9 is 1, 4 or prime. This is a test of applicability,
not an actual Keller source or evidence that such a source exists.

In particular, g prime or 2*prime is NOT sufficient here: do not replace
gcd(A_M,C_M) in {1,2} by the larger total-degree set from Theorem 1.1.
The canonical primitive-H condition N=1 is different from g=1. The formal
parameter slot d=6,e=9,Phi(T)=beta*T^9+c*T^-5 has N=d-5=1 but g=3;
no actual realization is asserted. Hence primitive-H g>=3 sources remain.

The surviving mathematical task is a contradiction or lawful reduction
for the complete g>=3 literal RNS source, including canonical N>1 and
primitive-H complements, all q=1/resonant boundary cases and every
required source/target-center adapter. The reviewed positive lower bound
R_fin>=(s-1)(mu-1)>0 still lacks its opposite source-global allocation.
No such upper bound, mixed-extension uniqueness, or unrestricted inverse
is proved by this filter. No numerical success probability is assigned.

## 7. Verification and review boundary

verify.py checks the parameter map in exact arithmetic, strict-corner
shear degrees, whole-edge coefficient controls, actual polynomial source
shear/inverse transport on a Keller control, and deliberately wrong
parameter interpretations. Its finite loops are regression tests, not
proof of the unbounded theorem. The proof is the direct hypothesis check
and the independent source-shear derivation above, with explicit imports.

Fresh independent mathematical review and the repository-wide gate have
NOT been run. The prior W16 review certifies its own scope, not this new
RNS integration. Review should begin with whether the literal rectangle
premise and the identification g=gcd(u,v) are actually present, then
check the equal-ratio branch and preserve the g>=3 residual.
