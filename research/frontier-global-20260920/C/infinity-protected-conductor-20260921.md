# Infinity-protected conductor families without a coprime-degree assumption

21 September 2026. Author: GPT-6 Astra Pro. AUTHOR-PROOF; fresh independent
review required. Unrestricted JC2 remains OPEN.

## Contract and current source

Continuation of the canonical-conductor work, with a bounded source-profile
repair for the special-infinity interface. This does not replace the queued
all-coprime parallel-slice review or take over same-tube generation,
root-unity ZvK, Fable's deepest-level classification, or T123. Owned files
have the prefix `infinity-protected-` or `check_infinity_protected_` in C/.

Initial main: 8b2bfa2622a6eb764111f2e788cfda0893f66e2f. Refreshed through
7dc0f8f74583ba8546a7d24943648028a72df9b1 to
997aac4b435751bc03eb197dd362a5effc660a9c. C/287--289 and the retention-
separation work are preserved. Relevant unchanged inputs are C/122 section 1
(blob 1b68d4abd6fbe0f9695fd0862ff766668c1bc395), C/265--266, and
canonical-parallel-slice-rigidity-20260921.md
(blob 53009b0cbf32a5a79da94e5458900adfbde2b914).

Delta: an EXPLICIT linear condition at the original infinity germ makes
EVERY parameter in a full affine deformation space birational and preserves
that germ. No positive-Puiseux-level condition or generic-birationality
shortcut is substituted. The condition can remove all useful directions;
existence of a non-shear direction is a separate, testable obligation.

## 1. Original curve and the protected direction space

Let p,q in C[t] be monic, with

    1 <= n=deg p < s=deg q,     C(p,q)=C(t).

There is no condition on gcd(n,s). The finite map t -> (p(t),q(t)) is the
actual normalization of its affine image Gamma. Its projective closure has
one point over infinity, degree s, and normalization P1. Put w=1/t and

    X(w)=p(1/w)/q(1/w),    Z(w)=1/q(1/w),
    A_inf=C[[X(w),Z(w)]] subset T_inf=C[[w]].

This is the ORIGINAL embedded completed local ring at infinity. Its
normalization is T_inf, and delta_inf=dim_C(T_inf/A_inf) is finite. Let
c_inf be its conductor exponent, so w^c_inf T_inf subset A_inf.

Let Bad be all finite singular points of Gamma other than ordinary nodes.
At P in Bad write A_P subset T_P for the original embedded completed local
ring in its product of normalized branches. Define the finite-dimensional
complex vector space

    W = {m in C[t], deg m < s:
          germs_P(m) in A_P for every P in Bad,
          m(1/w)/q(1/w) in A_inf}.

The infinity quotient has positive w-order automatically, so it is in the
maximal ideal of A_inf. This is a linear finite-jet condition: reduce that
quotient modulo w^c_inf and require membership in A_inf/(w^c_inf). At finite
points use the analogous original conductor quotients, as in C/265. The
ring quotient notation at infinity means the image in T_inf/(w^c_inf).
When c_inf=0 the infinity condition is empty.

In particular 1 and p belong to W: their infinity quotients are Z and X,
and both belong to every finite local algebra. Higher p-shears need NOT
belong to W. W is not asserted to be a C[p]-module. Define the full affine
parameter space L=q+W, not an exact-type open part of it.

## 2. Radial infinity theorem: equality for EVERY parameter

Choose a basis m_1,...,m_d of W and any lambda in C^d. Put

    q_lambda=q+sum_j lambda_j m_j,
    f_j(w)=m_j(1/w)/q(1/w).

Choose F_j(X,Z) in (X,Z) C[[X,Z]] representing f_j in A_inf. For this fixed
lambda let F_lambda=sum lambda_j F_j, and consider the formal plane map

    Phi_lambda(X,Z)=(X/(1+F_lambda), Z/(1+F_lambda)).       (1)

Its linear part is the identity. Successively solving each homogeneous
degree gives a unique inverse formal map: at each new degree the unknown
coefficients enter with identity linear coefficient. Thus (1) is a formal
automorphism for EVERY finite lambda, not just for generic/small lambda.

Substitution into the original parametrized germ gives exactly

    Phi_lambda(X(w),Z(w))
       =(p(1/w)/q_lambda(1/w), 1/q_lambda(1/w)).           (2)

Composing the surjection C[[X,Z]] -> A_inf with an automorphism does not
change its image. Consequently

    C[[p/q_lambda,1/q_lambda]]=A_inf inside C[[w]]         (3)

for every lambda. This proves equality of embedded completed local rings,
not only equality of delta or a selected finite Puiseux prefix. The
polynomial degree of q_lambda stays s because every direction has degree<s.
The local coordinate map (1) is NOT a global polynomial target automorphism,
and no Keller source is transported by (1).

## 3. Every parameter is birational; infinity and genus stay fixed

Equation (3) has fraction field C((w)), since the original germ is primitive
and T_inf is its normalization. Suppose a new parametrization had global
normalization degree e>1. Factor its map P1_t -> Gamma_lambda through the
normalization of Gamma_lambda. There is only one t-point over its point at
infinity: the polynomial parametrization has no finite pole and has one
projective limit [0:1:0]. The first finite map therefore has local degree e
there. Its completed image fraction field has degree e in C((w)). This
contradicts (3). Hence e=1 for every lambda.

The map is finite on the affine chart, since t is integral over C[p]. Thus
C[t] is the actual affine normalization of every member. Its projective
degree is s, and its infinity delta equals delta_inf by (3). The plane
genus formula now gives, for EVERY parameter,

    sum_(finite y) delta_y(Gamma_lambda)
       =(s-1)(s-2)/2-delta_inf =: Delta_fin.              (4)

Coprimality has been replaced by (1)--(3), not silently dropped from an old
member theorem. Generic birationality alone would not justify (4) globally.

## 4. Original finite profile persists in the full affine space

For P in Bad its marked normalization parameters still map to one point:
elements of A_P have equal residues on its branches. The new marked local
ring is generated by p-p(P) and q_lambda-q_lambda(P), whose tuples belong
to the ORIGINAL A_P. Therefore

    A_(lambda,P) subset A_P subset T_P,
    delta_(lambda,P) >= delta_P.                         (5)

Completion is used in its finite-module sense; full membership, not one
arbitrary jet, gives (5). All marked branches are actual normalization
branches by section 3. Possible extra branches only increase local delta.

Each original ordinary node persists for small lambda by the analytic
implicit-function theorem applied to p(a)-p(b)=q_lambda(a)-q_lambda(b)=0;
the two tangent vectors are transverse. Distinct original image points
remain separated near lambda=0. The retained Bad points and these nodes
already contribute Delta_fin at lambda=0, and by (5) they contribute at
least this for nearby parameters. Equation (4) forces equality everywhere
in this nearby finite contribution. Hence no extra finite singularities or
branches appear, no original node is lost, and A_(lambda,P)=A_P at the
marked points by equality of finite codimensions.

This supplies a neighborhood of the ACTUAL member in the FULL affine L
with fixed finite profile and fixed infinity germ. The source of this
profile is a ring inclusion plus an exact global budget; it is not the
claim that arbitrary equisingularity equations are linear.

## 5. Actual-member isomorphism: check the abstract line lemma afresh

Choose a finite generic eta for the ORIGINAL member and use target
coordinates v'=v-eta*u and l=u. Lines through different singularities,
tangents through singularities, flexes and bitangents give finitely many
exceptional directions. The standard birational-dual calculation is valid
without coprimality: for alpha=q'/p', beta=q-alpha*p one has

    d beta/d alpha=-p,   C(alpha,beta)=C(p,q)=C(t).

It gives only finitely many exceptional tangent lines. After its common
derivative gcd is removed, q'-eta*p' has simple roots for generic eta
(the basepoint-free rational pencil). Let G be the sum of branch
multiplicity minus one over the finite singular parameters. The original
number of distinct bifurcation values is

    N0=#Sing(Gamma)+(s-1)-G.

Section 4 retains the marked branch multiplicities and moving ordinary
nodes nearby. The residual derivative has fixed nonzero leading term,
degree s-1-G, and simple roots; their values and the singular-point values
remain disjoint analytic graphs locally. No extra singularities enter by
(4), and no derivative root escapes with a fixed leading coefficient.

Now use the literal polynomial resultant

    F(lambda,v',l)=(-1)^s Res_t(q_lambda(t)-eta*p(t)-v',
                                p(t)-l).

It is monic of degree s in l. For EVERY lambda, section 3 makes the member
birational, so its generic v'-fibre has s distinct l-values. No entire
v'-line is in the discriminant support. If d(lambda,v') is the reduced
discriminant equation, the local disjoint-graph description gives generic
degree N0 and both

    leading_v'(d)(0)!=0,     disc_v'(d)(0)!=0.

The abstract C/122 section-1 line lemma now applies with these verified
hypotheses and gives the actual inclusion isomorphism

    pi1(A2 minus Gamma) -> pi1(Y_L),
    Y_L={(lambda,u,v):(u,v) notin Gamma_lambda}.          (6)

Only the abstract line lemma is imported. C/123 and C/265--266 are not
relabelled as reviews of this noncoprime extension. The profile and
all-parameter hypotheses needed for (6) have been proved anew above.

## 6. Exact failure excluded by the infinity condition

For p=t^3, q=t^6+t^4, m=t^4, the finite local-algebra condition alone permits
m, yet q-m=p^2 becomes nonbirational. At infinity,

    X=w^3/(1+w^2), Z=w^6/(1+w^2), m/q=w^2/(1+w^2).

Every nonconstant element of C[[X,Z]] has order at least 3, whereas m/q has
order 2. Therefore m is NOT in W. The old constant-parameter triple
concurrence is rejected by the literal new condition, before topology.

## 7. Consumer and scope to preserve

The proved profile is exactly what the no-persistent-triple argument in
canonical-parallel-slice-rigidity-20260921.md uses. Its other essential
hypothesis, birationality at EVERY parameter of a line q+tau*m, follows from
section 3. Therefore that argument and its marked parallel-product /
block-fusion lemma can be applied if W contains m not in C[p]. Its
cyclicity and original-source consequences remain conditional on an
independent review of both this new adapter and that group-theoretic input.
The distinct-slope certificate consumer C/125 is an alternative whenever
an actual certificate is explicitly verified.

This does not guarantee such an m. The protected space can contain only
1 and p. Nor does it establish the old full finite-conductor rigidity
statement outside coprime degrees: W is usually a STRICTER space.
It does not solve same-tube generation, deep infinity with no useful
protected direction, intersecting unions, or unrestricted JC2.

The next companion computes W by finite linear algebra, supplies exact
positive/negative controls, and states the precise conditional cyclicity
consumer. No computation or independent review is claimed in this proof
checkpoint. Classical completion reference: Stacks tags 00MA and 0323;
the radial inverse is proved directly. Novelty remains unassessed.

END OF INFINITY-PROTECTED CONDUCTOR ADAPTER.
