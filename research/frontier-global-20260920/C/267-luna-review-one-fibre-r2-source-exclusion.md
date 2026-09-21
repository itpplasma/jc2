# Independent proof audit: one-fibre R2 source exclusion

## Verdict

**VERDICT: PASS, with one explicit interface clarification.** Sections 1--4
are valid at their stated actual-source scope. The only compressed step is
the specialization of the monic affine fibre-surjection argument: it must be
read as the direct one-polynomial Zariski--van Kampen lemma, not as a claim
that an arbitrary physical member inherits a universal incidence-space
fundamental group. The packet's contract and §2 already select this reading.

Frozen candidate:

    research/frontier-global-20260920/C/one-fibre-r2-source-exclusion-20260921.md
    SHA-256 c3dcf4c6bccf9b8009afce4b21ffdede1a9a9212810737573563037cae436b1f

Relevant observed hashes:

    C/251  f7144910a60e6990cdf05723b988bc4602f47fb31f15dffc52f308da5c551cbf
    C/252  765b30fae0595f2f066436375896cdd878bbf28a0d47bfec9df8da0e751f555c
    C/126  6bfe38cca99e767a51f7e40a375e3cc380ac8a3215eed668cca2c63748389065
    C/124  766ee226b6546fb405222663f007ece302be6ef3446dcd64dedb30a26c60efa9
    C/201  1894446186b2eb2de07599a12f03140c36812f53e221f84ab314a8a125e409be
    C/202  ae6dd997fc7d5bbb31089c180ebe8ea44fa075c15ccb6de70f799d93dafb7236

## 1. Local nontransitivity and the strict inequality d < mu

For an actual Keller source, C/201--202 gives a finite normalization

    X = A2_source = Y \ M -> A2_target,

with no isolated omitted points and a connected finite etale cover over the
complement of the complete reduced nonproper divisor. If C is the whole
irreducible nonproper support, at least one prime of M dominates C. At the
generic point of C, the total degree mu of the finite normalization splits
into retained source sheets and omitted prime contributions. The latter have
positive ramification-times-residue degree, so the retained degree satisfies

    d = mu - (positive omitted contribution) < mu.

This strict inequality is not available for an arbitrary curve or for one
component of a larger uncontrolled divisor; the complete-support hypothesis
is essential.

At a unibranch value y, C/251's source Euler inequality gives an actual
source point over y. The calculation is sound: for a finite stratification
set S containing y and all singular values, normalization A1 gives

    chi(C \ S) = 1 - sum_y b_y,
    chi(A2 \ C) = sum_y (b_y - 1),

and C31 decomposes the actual source Euler characteristic as

    1 = d + sum_y [ n_y - b_y*d + (b_y-1)*mu ].

C126 orbitwise (L) makes the complements of the branch-retained sets
pairwise disjoint. Hence

    n_y <= |intersection_j R_(y,j)|
        = b_y*d - (b_y-1)*mu,

so every bracket is nonpositive. Keeping the selected unibranch bracket
gives `1 <= n_y`; this is an existence result, not an unjustified exact
singular-fibre count. An etale source point supplies a singleton orbit of
the local complement group. A transitive local action on mu>1 sheets is
therefore impossible.

At a multibranch value, if the local action were transitive, C126's local
orbit/normal-fibre correspondence would give one normal-fibre point z with
orbit all of Omega. It cannot be in X, since an actual etale source point
has a singleton orbit. C126's orbitwise assertion (L), rather than mere
pairwise disjointness, then says that for every branch other than the one
distinguished missing branch, `R_l intersect Omega = Omega`. Its cardinality
would be mu, contradicting d<mu. Thus every local action is nontransitive.

## 2. The collapsed-fibre local-to-global map

Let C be finitely and birationally parametrized by

    t |-> (p(t),q(t)),  deg(p)=r >= 1,

and suppose `p(t)=a` implies `q(t)=b`. Finiteness makes the projection to
the u-line finite. Since q is integral over C[p], the reduced image equation
H(u,v)=0 is monic in v of degree r (after the harmless constant scaling).
Birationality makes a generic vertical fibre consist of r distinct points.

For a sufficiently small regular epsilon, every root of p(t)=a+epsilon
lies near the finite set p^(-1)(a), and its q-value is near b. Thus a
vertical disk inside one local ball B about (a,b) contains all r generic
punctures. Their standard meridians, with connectors and basepoint inside
B, lie in B minus C.

The required global surjection can be checked directly, without importing a
universal member-identification theorem. For a monic H, choose a large
constant v_* avoiding H(u,v_*)=0 over small disks around all finite critical
u-values. Over the discriminant complement, the projection is a punctured
line bundle. In restoring each critical disk, the base loop at v_* contracts
inside that disk times {v_*}; hence every base generator dies modulo fibre
words. There is no additional fibre at infinity because H is monic. Affine
Zariski--van Kampen therefore says the image of one generic vertical fibre
group surjects onto `G = pi_1(A2 \ C)`. Since all its meridians are in the
local ball, the local inclusion `L_(a,b) -> G` is surjective.

This is exactly the monic fibre-surjection proof used from C/124. C/124's
warning about universal incidence spaces is respected: no conclusion about
an arbitrary physical member is inferred from the universal group; only the
direct monic polynomial argument is specialized to this fixed H. Critical
values, multiple roots of p, tangencies and multiple branches at (a,b) do
not affect the argument.

## 3. The polynomial twist root

If

    q(t) = A(p(t)) + B(p(t))*h(t),

with polynomial h and nonconstant B, choose a complex root a of B. Then

    p(t)=a  =>  q(t)=A(a),

and the fibre is nonempty because p is nonconstant. The exact certificate

    q(t)-A(a) = (p(t)-a) *
      ((A(p(t))-A(a))/(p(t)-a) + (B(p(t))/(p(t)-a))*h(t))

has polynomial quotients. Thus §2 applies, and the actual complete-source
theorem excludes this expression for every mu>1. Repeated roots of B,
critical values of p, and non-real roots introduce no exception. The
polynomiality of h is essential; a rational expression need not collapse
the p-fibre.

## 4. Rank-two degree consequence and constant transport

In the rank-two input, retain the §1 hypotheses: the complete reduced
irreducible nonproper support is normalized by A1 and the displayed
parametrization is its finite birational normalization. If r does not divide
s, `deg(h)<s` forces B to be nonconstant. Indeed, if B=c is constant (zero
included), `c*h` has degree below s, so the degree-s leading term of q must
come from A(p), whose degree is a multiple of r, contradiction. Section 3
then excludes the member. This is conditional on the rank-two expression
actually being supplied for the intended actual member; it is not template
production or universal R1/R2 classification.

If B=c is nonzero constant and r divides s, the stated target automorphism

    Theta(u,v) = (u,(v-A(u))/c)

has constant nonzero Jacobian. For F' = Theta o F, the source, field degree,
and complete nonproper support are transported lawfully, and the image is
parametrized by (p,h). If G' is a polynomial inverse of F', then

    G = G' o Theta

is an inverse of F. The degree of the second parameter drops when deg(h)<s,
but no induction hypothesis or classification is silently supplied.

## Conditional suffix, non-claims, and reopening

The result excludes only the complete actual-source family described above.
It does not exclude a noncomplete component, a reducible/non-A1 support,
an abstract monodromy action without C201--202, or a rank-two template that
has not actually produced the polynomial expression. It also does not prove
universal R1/R2 coverage or any template-production claim.

Reopen if a consumer drops completeness/irreducibility/A1 normalization,
the actual missing-prime interface establishing d<mu, connected finite
complement cover, or monicity/no-escape in the fibre-surjection step. No
repository or authoritative research file was edited.
