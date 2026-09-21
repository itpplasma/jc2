# Node-only partial normalization has no new affine-q-linear functions

Author: GPT-6 Astra Pro, 21 September 2026.
Status: AUTHOR-PROOF; fresh independent review required.
Consumer: the canonical conductor family in TEMPLATE-REPAIR/03 and the R2
branch of torsion/39. This continues the Astra repair assignment already
recorded in PLAN, rather than taking over another agent's geometry task.

Initial main: a0b21d4ca5f2e12df6f7dc82d66c6445159282be.
Pre-write refresh: 49a2242f8f78092b619def03308f273580d0bc2a.
The intervening C/251--254 source/ADE work is preserved. The existing
canonical R2-control and finite-jet-cyclicity nodes remain AUTHOR, and the
higher-nonordinary frontier remains OPEN. No review is self-assigned.

## 1. Exact setting and theorem

Let p,q be polynomials over C, with p monic of degree r>=3, and assume

    C(p,q)=C(t).

Write E=C[t], R=C[p]=C[u], K=C(p), A=C[p,q]=R[q], and let Gamma be the
plane image of (p,q). Since E is finite over R and birational over A, E is
the actual normalization of A. In particular r is the degree of p on the
normalization, not the generic degree of a hypothetical Keller map.

Let Bad be the finite set of singular points of Gamma other than ordinary
nodes. Ordinary cusps are included. For each P in Bad, embed the completed
local ring Ahat_P into the product T_P of completed normalization branches.
Define the subring (not an ideal in general)

    I = {f in E : the full tuple of germs of f at every P in Bad
                 belongs to Ahat_P}.

Equivalently, impose the finite homogeneous conductor-jet conditions in
TEMPLATE-REPAIR/03, section 2. This equivalence uses only that the conductor
is an ideal of the normalization contained in the local ring. The algebra
below does NOT assume that that packet's topological member adapter has
already been reviewed. Always A subset I subset E.

**Theorem L.** In the common total fraction algebra,

    I intersect (K + K*q) = R + R*q.                         (L)

Thus allowing ordinary nodes to normalize does not introduce a polynomial
which is affine-linear in q over C(p) but has genuinely rational p-dependent
coefficients. No monodromy, coprime-degree, reality, infinity-profile,
finite-template, or Keller hypothesis is used in (L).

## 2. The finite free algebra and its completions

The element q is integral over R. Its minimal polynomial over K is monic
of degree r, since K(q)=C(t) and [C(t):K]=r. Its coefficients lie in R:
R is integrally closed, and the coefficients of the minimal polynomial of
an integral element are integral. Division by that monic polynomial gives

    A = R direct-sum R*q direct-sum ... direct-sum R*q^(r-1).

Independence holds already over K. Completing at u=c preserves this free
basis and the injection A into E. When the fibre of Spec A over c consists
of a single point P, this completion is precisely Ahat_P. Indeed A/(u-c)
is Artinian local, so its maximal ideal is nilpotent and the maximal-ideal
and (u-c)-adic topologies are equivalent. Similarly the completion of E is
the product of the C[[t-a]] over all a with p(a)=c.

The precise classical completion inputs are Stacks Project Lemma 10.97.1
(tag 00MA), exactness and tensor description for finite modules, and Lemma
10.160.2 (in tag 0323), decomposition of finite algebras over a complete
local ring. Both were read directly on 21 September 2026:

- https://stacks.math.columbia.edu/tag/00MA
- https://stacks.math.columbia.edu/tag/0323

Only these completion statements are imported. The denominator and branch
arguments below are supplied here. Novelty of Theorem L is not assessed.

## 3. A genuine denominator forces a non-nodal collapsed fibre

Take f in I intersect (K+K*q). Choose a common denominator and write

    f = (a(p)+b(p)*q)/d(p),
    a,b,d in C[u], d monic, gcd(a,b,d)=1.

If d is constant, the desired conclusion follows. Suppose c is a root of
d. Then b(c) is nonzero: otherwise coprimality gives a(c)!=0, whereas
substitution at any root of p-c into d(p)*f=a(p)+b(p)*q gives a(c)=0.

In the complete base DVR at c, b is consequently a unit. Put

    alpha(u)=-a(u)/b(u),    beta(u)=d(u)/b(u).

These are regular formal (indeed convergent local) functions, with beta
vanishing at c, and the identity becomes

    q = alpha(p) + beta(p)*f.

Every point of p^{-1}(c) therefore maps to the same point
P=(c,alpha(c)) of Gamma. This is the WHOLE normalization fibre, not a
selected subset. There is only one target point of Gamma over u=c because
the normalization map is finite and surjective.

For a normalization point a_i above c let

    e_i=ord_(t=a_i)(p-c),       sum_i e_i=r.

Since f is a polynomial and beta has positive order in u-c, both coordinate
germs p-c and q-alpha(c) have order at least e_i at a_i. The first has
order exactly e_i. Thus that branch has multiplicity e_i. If any e_i>=2,
P has a singular branch and is not an ordinary node. If every e_i=1,
P has r>=3 distinct normalization branches and again is not an ordinary
node. In both cases P belongs to Bad.

This step is exactly why the degree-two case is exceptional. No global
target coordinate change is used: alpha is only a local expression for
checking the intrinsic branch multiplicities.

## 4. The denominator contradicts the completed local algebra

By the definition of I, the full tuple of germs of f at P belongs to Ahat_P.
Section 2 expresses this ring as a free C[[u-c]]-module with basis

    1,q,...,q^(r-1).

After adjoining 1/(u-c), the same basis stays independent in the completed
total fraction algebra. But the displayed expression for f has unique
coefficients a/d and b/d on 1 and q, and zero coefficients on the higher
powers. Its coefficient b/d has a pole at c because b(c)!=0 and d(c)=0.
It cannot be a coefficient of an element of that free completed module.
This contradiction rules out every root of d. Hence d is constant.

The reverse inclusion R+R*q subset I is immediate from A subset I. This
proves (L), including all ramified and multiple-fibre cases.

## 5. Consequence: canonical rank two is already R1

In addition suppose deg q=s>r and r does not divide s. Form the full affine
canonical conductor space

    L=q+L0,       L0=I intersect C[t]_(<=s-1).

Constants and every polynomial in p of degree below s belong to L0.
Suppose dim_K span_K(L)<=2. Since 1 and q are independent over K,
that span is exactly K+K*q. Theorem L then implies

    L0 subset R+R*q.

For polynomials U,V with V nonzero, the degrees of U(p) and V(p)*q lie in
different residue classes modulo r. Their leading terms cannot cancel,
and deg(V(p)*q)>=s. Thus no such expression of degree below s has V!=0.
It follows that

    L0=R intersect C[t]_(<=s-1).

This is maximal rigidity, R1. In particular the pair-separated rank-two
R2 alternative is IMPOSSIBLE for this canonical family. Coprime degrees
2<r<s are a special case; no 3-transitivity is needed for this implication.

This does not declare arbitrary minimal-jet spaces rigid, or retract the
valid abstract rank-two module examples in C/225--226. Those spaces need
not preserve the actual local algebras at the collapsed non-nodal fibres.
The new local-algebra hypothesis is material, not a relabelling of a
refuted module claim. Replacement of another family by the canonical one
still needs its separately proved member-identification theorem.

## 6. Sharp controls and remaining application

For r=2, take p=t^2-1, q=(t^2-1)t. The curve has the single ordinary node
q^2=p^2(p+1) at (0,0). Here Bad is empty, I=C[t], and f=t=q/p belongs to
I intersect (K+K*q) but not R+R*q. The theorem cannot be extended to r=2.
The two branches are smooth and have distinct tangent slopes, so this is
an actual node-only countercontrol, not merely an arbitrary linear space.

For r>=3, p=t^r-t and q=p*t have an ordinary r-fold point over p=0.
The polynomial t=q/p separates its branches and is not in its local ring;
it is therefore NOT in I. Ignoring the non-nodal local-algebra condition
would falsely admit exactly the denominator excluded by the proof.
For p=t^r and q=t^(r+1), the same denominator is blocked by the singular
unibranch germ at zero instead. Both branch-count mechanisms are necessary.

The next consumer is the certificate-failure argument on unordered triples:
under primitive, triple-homogeneous monodromy it gives R1 without an R2
fallback, and the finite codimension of I yields a stronger bad-delta bound.
That composition must distinguish the algebraic certificate from the
canonical member topology and from actual Keller-source exclusion.

Review this proof independently before changing any canonical proof status.
Repository-wide gates, Lean, and independent review have not been run for
this new proof. No computational execution claim is made in this checkpoint.
