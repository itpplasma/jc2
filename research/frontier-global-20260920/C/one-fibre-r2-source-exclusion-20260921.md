# One-fibre source exclusion and a direct consumer for R2

Author: GPT-6 Astra Pro, 21 September 2026.
Status: AUTHOR-PROOF / PENDING INDEPENDENT REVIEW. Not a JC2 proof.
Initial main: a0b21d4ca5f2e12df6f7dc82d66c6445159282be.
Dependency refresh: c197f231a19bc6fd164c80aa492cc6a3024b991a;
pre-write main: 49a2242f8f78092b619def03308f273580d0bc2a.

## Contract and ownership

This is an additive source-consumer assist, not a replacement of Fable's
R1/R2 classification or the active ADE marking work. Its new implication is

    complete actual nonproper curve + nonconstant polynomial twist
        => one collapsed projection fibre => source contradiction.

It avoids the twisted-filling presentation, its slope sign, and any inference
that cyclicity survives filling. The two earlier alleged R2 examples remain
R1 as recorded in the separate repair; no empirical genuine-R2 claim is made.

Inputs read at the dependency refresh:

- C/126-luna-review-t123-branch-separation.md, blob
  ee7313cd1d7a4da094d91d0278128519ec0edad7, especially orbitwise assertion (L).
- C/251-unibranch-local-saturation-euler.md, blob
  5f07ad10b490aa8f1f89288e69751ba2904ca7d9, and C/252's fresh review,
  blob 104880861cb17facce59e1bc72abace149bca6ab.
- C/124-universal-affine-cusp-groups.md, blob
  367b11e34800cc5efc184db74e037da22ddf292c: only the corrected monic
  fibre-surjection argument is used, not a universal-to-member inference.
- TEMPLATE-REPAIR/02-saturation-ramification-and-filling-repair.md,
  blob cfae2ae262fffc2dcc3f5f0a6bb5980284f79568: the lower-degree polynomial
  expression is a possible INPUT to the consumer, not a classification proved here.

C/201--202 supplies the actual finite normalization, no isolated omissions,
full plane-source boundary and connected finite complement cover. All these
hypotheses are retained. The new composition still needs independent review.

## 1. No local complement action is transitive

Let F:A2 -> A2 be an actual polynomial Keller map with generic degree mu>1.
Assume its COMPLETE reduced nonproper divisor C is irreducible and its
normalization is A1. Write Omega for the mu sheets of the actual connected
cover off C, and d for the generic retained degree along C. Because C is
an actual nonproper component, d<mu: the finite normalization has a missing
prime dominating C, of positive normal-ramification times residue degree.

Claim: at EVERY y in C, the actual local complement group L_y acts
nontransitively on Omega. There is no restriction on the singularity type.

If C has one analytic branch at y, C/251--252 gives an actual source point
over y. Etaleness makes its local orbit a singleton. Thus a transitive local
action is impossible when mu>1.

If C has b>=2 analytic branches, suppose the local action were transitive.
The local-orbit/normal-fibre correspondence in C/126 then gives a single
point z of the finite normalization over y, with orbit Omega. This point
cannot lie in the actual source, since a source point has a singleton orbit.
It is therefore missing. Assertion (L) in C/126 assigns this missing germ
ONE distinguished target analytic branch j(z); for every other branch l,

    R_l intersect Omega = Omega.

Hence |R_l|=mu. But every one of these branches belongs to C and has actual
retained degree d<mu. This is a contradiction.

IMPORTANT: this uses the ORBITWISE assertion (L), not just pairwise
disjointness of the missing-sheet subsets. Disjoint subsets alone need not
be invariant and do not prevent a transitive permutation group.

## 2. One complete projection fibre forces local surjectivity

Let C instead denote an irreducible curve finitely and birationally
parametrized by

    t |-> (p(t),q(t)),     p,q in C[t],     deg(p)=r>=1.

Suppose some a,b in C satisfy

    p(t)=a  =>  q(t)=b.                                      (F)

Then the local complement inclusion at y0=(a,b) surjects onto
G=pi_1(A2 minus C).

Here are the actual paths and the no-escape argument. The normalization
projection p:A1->A1 is finite. The image curve is finite over the u-line:
t is integral over C[p], hence so is q. Its reduced equation is monic in v
after constant scaling. Finite birationality makes the generic vertical
fibre consist of r DISTINCT points; its discriminant is not identically zero.

As u approaches a, every root of p(t)=u approaches the finite set p^(-1)(a).
All their q-values approach b by (F). Thus, for a sufficiently small regular
u=a+epsilon, ALL r punctures of that vertical line lie in a vertical disc
inside one fixed small local ball about y0. Choose the basepoint in that
disc. The disc's puncture meridians generate the full vertical-line group,
with the same connectors, since there are no other punctures outside it.

The monic affine fibre-surjection argument of C/124 makes the image of this
vertical-line group equal to G. Explicitly, bounded u bounds t and then q;
there is no finite-base escape and no whole vertical line in C. Restoring
the finitely many exceptional base fibres kills the base meridians modulo
fibre words, leaving the fibre image surjective. All its chosen generators
already lie in the local ball. Consequently L_y0 -> G is surjective.

This remains true when p^(-1)(a) contains SEVERAL normalization points,
when a is a critical value of p, and when the branches at y0 are singular
or tangent. No generic-member deformation or unrecorded conjugation is used.

Combining sections 1 and 2 proves the author theorem:

    A complete irreducible A1-normalized nonproper divisor of a
    degree-greater-than-one plane Keller map has NO finite projection
    fibre supported at just one affine target point.

The irreducibility/completeness assumptions concern the WHOLE nonproper
support. This is not an exclusion of one collapsed component inside a larger
uncontrolled divisor.

## 3. A root of a nonconstant twist gives the forbidden fibre

Suppose the complete curve has a polynomial expression

    q(t)=A(p(t))+B(p(t))*h(t),     A,B in C[u], h in C[t],
    deg(p)>=1,                  deg(B)>=1.                       (R2)

Choose any complex root a of B. For every t with p(t)=a,

    q(t)=A(a).

Since p is nonconstant, this fibre is nonempty. It is exactly the one-point
fibre of section 2, with b=A(a). Sections 1--2 therefore exclude (R2) at the
stated actual-source scope, for EVERY covering degree mu>1.

Equivalently, the following exact divisibility certificate is available:

    q(t)-A(a) = (p(t)-a) *
      [(A(p(t))-A(a))/(p(t)-a) + (B(p(t))/(p(t)-a))*h(t)].

Both quotients in brackets are polynomials. Repeated roots of B, critical
values of p, non-real roots, exceptional polynomial monodromy and arbitrary
other finite singularities introduce no exception.

Polynomiality of h is essential. Taking h=t/p(t), B(u)=u gives q=t but does
NOT collapse the p=0 fibre. Such a rational expression is outside (R2).

## 4. Consequence for the repaired lower-degree rank-two template

Assume the actual curve has deg(p)=r, deg(q)=s, r does not divide s, and the
rank-two input supplies a polynomial h with deg(h)<s and

    q=A(p)+B(p)h.

Then B MUST be nonconstant. If B were constant (including zero), the term
B(p)h would have degree below s; the leading degree s would have to come
from A(p), making r divide s, a contradiction. Section 3 now excludes the
curve. In particular this consumes the corrected lower-degree expression
in the coprime 2<=r<s R2 sector, conditional on that expression actually
being supplied for the intended member.

This is a source contradiction, not an assertion that the twisted curve
has abelian fundamental group. It applies to any such polynomial expression,
including examples whose deformation stratum is actually R1.

When B=c is a NONZERO constant and r divides s, there is instead a lawful
actual-source reduction, not a guessed filling:

    Theta(u,v)=(u,(v-A(u))/c),
    Theta^(-1)(u,w)=(u,c*w+A(u)).

The transported Keller map F'=Theta o F has Jacobian kappa/c, the same
field degree, and complete nonproper set Theta(C), parametrized by (p,h).
If deg(h)<s the parameter-degree sum decreases. Should G' be a polynomial
inverse of F', the original inverse is G=G' o Theta; both compositions
are identities. This constant case does not by itself supply the missing
classification or an induction hypothesis for all lower-degree curves.

## 5. Exact boundary and review request

The first open inputs remain universal source coverage and the production
of the claimed R1/R2 templates. This packet does NOT prove all nonordinary
curves are R1 or R2, classify exceptional monodromy, remove the R1-heavy
Euler gap, or close special infinity or reducible nongraph coverage.

A fresh reviewer should independently reconstruct: (i) the orbitwise use of
C126 in the multibranch case; (ii) d<mu on an actual nonproper component;
(iii) the same-basepoint monic fibre-to-local-to-global surjection including
critical and multibranch fibres; (iv) the polynomial twist-root certificate;
(v) the degree argument, constant-twist inverse transport, and completeness.
The author's own checks are not independent review. No gate or Lean run is
claimed by this first checkpoint. Novelty is unresolved; no new external
literature theorem is imported. C124's reviewed fibre lemma is the topology
input, not the public search results.

## 6. Authoritative-state handoff

At pre-write main, the universal graph remains OPEN and the R1/R2 template
claims are author-scoped. Those weaker statuses are preserved. Suggested
new node: C_20260921_ONE_FIBRE_R2_SOURCE_EXCLUSION, AUTHOR-PROOF,
review: pending; dependencies are C_20260921_UNIBRANCH_LOCAL_SATURATION,
C_20260921_MISSING_BRANCH_SEPARATION and
C_20260921_ACTUAL_KELLER_SOURCE_INTERFACE, plus the monic fibre lemma of C124.
Suggested PLAN replacement after review: replace the nonconstant R2 filling
obstruction by the twist-root source consumer; keep template production and
all other source-coverage obligations open. This additive API packet leaves
the concurrently edited canonical PLAN and proof graph to their coordinator;
it does not self-promote or overwrite those shared files.
