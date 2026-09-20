# Luna Max review: abelian complement forces degree one

Reviewer: Luna Max, 20 September 2026. Frozen base:
8ed1199e9719493d36b9e85c75a04d5b6306745d.
Reviewed packet SHA-256:
6d1e8c7d38938f82257b33b12c5657402b59b50873b06794664377a1cc88284d.
The two Opus reports and their finite trefoil controls were treated as prior
evidence, not as an independent review.

## Verdict

**PASS WITH SCOPE.** The new statement is the packet's Corollary F1.2:

> If F:A^2_C -> A^2_C is a polynomial Keller map and
> pi_1(A^2_C minus S_F) is abelian, then the generic field degree
> mu=[C(x,y):C(P,Q)] is one.

The proof is source-specific and uses the finite etale complement cover,
transfer on first homology, the local analytic isomorphism at retained
points, and normal generation by target meridians. It does not require the
quasi-homogeneous hypothesis, the compact link-exterior argument, or a
ramification-index assumption. It therefore genuinely strengthens the two
repository controls named in the packet, but it is only a case theorem for an
abelian target-complement group and is not a uniform monodromy theorem.

The packet's Theorem F1 and Corollary F1.1 remain an independent rederivation
or a literature-subsummed special case, not new JC2 evidence. I do not promote
those claims here.

## Independent proof reconstruction

Let S_F=union_i h_i be the complete nonproper set and put

    U=A^2 minus F^{-1}(S_F),     V=A^2 minus S_F.

Properness over V, together with the Keller condition, makes
p=F|_U:U -> V a connected finite etale cover of degree mu. Let
rho:pi_1(V) -> S_mu be its transitive monodromy representation.

For every component h_i, choose a generic smooth point and a small normal
meridian m_i. Alexander duality (or the standard affine-plane meridian
presentation) gives

    H_1(V,Z) = direct_sum_i Z [m_i].

Likewise H_1(U,Z) is free on the irreducible components of
Sigma=F^{-1}(S_F). A source meridian over h_i maps under p_* to plus or minus
[m_i]: this is a normal-coordinate statement and uses that F is a local
analytic isomorphism at every affine point. Hence the image of p_* is the
subgroup spanned by precisely those target meridians whose component has at
least one source component over it.

For a finite covering, transfer satisfies

    p_* tr = mu id on H_1(V,Z).

Thus mu[m_i] belongs to im(p_*) for every i. Since mu is nonzero in Z and the
[m_i] are a basis, every h_i has an affine source component over it. In
particular every meridian permutation rho(m_i) has a fixed sheet: a small
meridian through a retained affine point lifts to a closed local meridian
because F is etale.

Now assume G=pi_1(V) is abelian. Its transitive image A=rho(G) is an abelian
transitive permutation group. If a in A fixes one sheet s, then for every
sheet t=b(s), commutativity gives

    a(t)=a b(s)=b a(s)=b(s)=t.

Therefore a=1. Each rho(m_i) has a fixed sheet, so each is the identity.
Target meridians normally generate G: attaching the meridian discs back to
A^2 kills their normal closure, and pi_1(A^2)=1. Consequently rho is trivial.
A trivial transitive action has one sheet, so mu=1. The repository's established
Keller degree-one interface then promotes this to a polynomial automorphism.

No step uses the unreviewed quasi-homogeneous product-neighbourhood repair.
The proof also handles multiple target components and missing unramified sheets:
it only needs one retained affine component over each h_i.

## Controls and failure checks

The packet's independent exact controls were replayed from the frozen base:

    python3 research/unblock-round-20260920/check_trefoil_covers_referee.py
    python3 research/unblock-round-20260920/check_trefoil_covers_replication.py

Both exited zero. The checks reproduce the finite trefoil-cover Betti and
retained-orbit inequalities through degree six, including the stated positive
control and the mutated-relator negative control. They are consistency checks
for the surrounding link calculation, not a proof of the abelian theorem; the
proof above is independent of the finite enumeration.

The packet's non-Keller and localized controls correctly identify why the
argument cannot be widened automatically: without an affine etale source,
retained meridians need not be fixed, and without the polynomial plane the
first-homology/transfer source record is not available in this form.

## Boundary and downstream use

The result applies only when the actual complete nonproper set has abelian
complement group. It does not show that admissible nonproper sets have
abelian complements, does not cover nonabelian monodromy, and does not establish
the finite necessary conditions C1--C5 uniformly. A finite permutation survivor
is still not a polynomial candidate. The global MONO target and unrestricted
JC2 remain open.

The first unsupported bridge after this result is unchanged: classify or
exclude the nonabelian complement groups arising from actual Keller
nonproper sets, with complete infinity and filling data.

Promotion: INDEPENDENT-PASS-WITH-SCOPE for
UNBLOCK_20260920_ABELIAN_COMPLEMENT_AUTOMORPHISM only.
