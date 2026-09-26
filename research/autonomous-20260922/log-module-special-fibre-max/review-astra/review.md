# Independent audit: uniform fibrewise exact-image avoidance

22 September 2026. Fresh Astra Low proof audit.

VERDICT: PASS.

REVIEWED SCOPE: The all-integer-m>=2 plane submersion and selected module,
all stated abstract module properties, injection into every affine fibre's
de Rham cohomology even against rational primitives, and the explicit
failure of full canonical-space realization and rational slice existence.
This is a correctness audit, not a novelty or actual Keller-source claim.

FIRST BAD BRIDGE: none in this scope.

## Frozen inputs

Base and observed HEAD: `bd4c254e5d3f308c486f79cba26493db8985df54`.
Candidate `../proof.md` SHA-256:
`bde5aab39764a1b4aefa18c12da7f3212a070c3ebaf5ac6048b87735ab2d2f8e`.
Candidate patch SHA-256:
`c466d6bde23ca529954203704dbf1697dcf6a2881ff195d458e2fd177eb80b64`.
Both hashes were independently recomputed; applying the patch in an empty
temporary directory reproduced the candidate proof hash. All four frozen
dependency hashes in Section 7 match. The prior source-module and generic
exact-image reviews are reused at their unchanged scopes.

Read the live plan/frontier, the candidate, both prerequisite proofs and
reviews, carrier contract, and dimensional control. No external theorem
beyond elementary curve/function-field facts is required for this control.
The following is an exact symbolic reconstruction for arbitrary m, not a
finite set of CAS tests. Only this review was written.

## Independent reconstruction

Differentiating u=x+x^(m+1)y^(2m) gives the stated partial derivatives.
The equation u_y=0 forces x=0 or y=0, hence u_x=1. Every source fibre is
therefore smooth, though the zero fibre is disconnected. Directly applying
D=u_x partial_y-u_y partial_x to t=xy^2 gives 2xy(1+t^m)=2uy.
Since D is nowhere zero on each fibre, contraction with D trivializes its
cotangent line: a coefficient a represents a alpha, and D(h) represents dh.
Consequently rational residue obstructions apply to the precise coefficient
map claimed, with no ambiguity of Jacobian sign.

For c nonzero, x and 1+t^m are units. Substitution in both directions gives
exactly C[t,y,(1+t^m)^(-1)]/(cy^2-t(1+t^m)); no extra localization at y
is taken. The polynomial t(1+t^m) has simple roots, proving quadratic
irreducibility and geometric integrality. At each deleted point q_i,
y is a uniformizer: differentiating the relation yields
2cy dy=(1+(m+1)t^m)dt, whose right coefficient at t=zeta_i is -m.
Thus alpha=dt/(2cy) is regular there. Also

    a_j alpha = t^(j-1)dt/(2(1+t^m)).

The residue downstairs at zeta_i is zeta_i^(j-m)/(2m).
Since t-zeta_i has order two upstairs, its pullback residue is
zeta_i^(j-m)/m=-zeta_i^j/m. Subtracting alpha in the last column changes
no residue. Multiplying row i by -m/zeta_i converts the matrix to
(zeta_i^(j-1)), with nonzero Vandermonde determinant. This proves
independence against arbitrary rational exact forms for every c nonzero.
The argument is identical over K=C(u); q_i remain rational over K and
the determinant is a nonzero constant. It therefore establishes both
B-freeness of rank m and M_K intersect D(L)=0.

For c=0, (x) and (t-zeta_i) are comaximal because zeta_i is nonzero;
different t-zeta_i are comaximal by their constant difference. The product
factorization of u is squarefree, so the Chinese remainder theorem gives
the entire fibre, with no lost component or embedded part:

    C[y] times product_i C[y,y^(-1)].

On its affine-line component D=partial_y; on each other component,
x=zeta_i/y^2 and D(y)=-m, hence D=-m partial_y. The differentials of
the generators are -zeta_i^j dy/(my), with the additional +dy/m in
the last column. Their residues at y=0 are precisely the same invertible
matrix as above. The extra affine-line component imposes no needed
condition: the other m components already kill all m coefficients.
A primitive in the total quotient ring is a tuple of rational functions,
each of whose derivatives has zero residue. Thus disconnectedness and
arbitrary independent primitives on different components cause no gap.
Reducibility also proves that u is not a coordinate.

Every regular one-form on a smooth affine curve is closed, and its degree
one algebraic de Rham quotient is regular one-forms modulo differentials
of regular functions. This applies componentwise to the disconnected fibre.
Avoidance of rational exact forms is stronger, so it gives exactly the
claimed de Rham injection. In particular a zero specialized coefficient
is impossible for any nonzero vector of constant coefficients; this proves
specialization injectivity. If (u-c)s=sum b_j(u)e_j, reduction forces every
b_j divisible by u-c. Cancellation in S gives s in M. Iterating over the
linear factors of any nonzero base polynomial proves full saturation.

The source ideal is all of S by t^(m-1)a_1-(a_m-1)=1. Algebraic
independence of u,t follows from Jac(u,t)=2uy nonzero. The generic field
is exactly K(t,y), y^2=t(1+t^m)/u, since x=u/(1+t^m). Its quadratic
involution negates y. Applying this involution to a proposed base-valued
combination P(t)/y-b_m forces P=0; transcendence of t then kills every
b_j. Hence M_K intersect K=0. In particular M has no source-unit element,
because the only units of C[x,y] are nonzero constants. This verifies every
abstract module property listed in the prerequisite proofs.

## Full-space and slice boundary

At every finite branch point alpha=dy/(1+(m+1)t^m) is regular and
nonzero, including t=0. Away from branch points its original expression
is regular. At infinity, work over an algebraic closure of K. For m even,
the polynomial degree m+1 is odd: there is one point with orders of t,y
equal to -2,-(m+1). In characteristic zero ord(dt)=-3, giving
ord(alpha)=m-2. For m odd, the degree is even: there are two points,
with orders -1,-(m+1)/2, and ord(dt)=-2, giving (m-3)/2.
These include the boundary values m=2 and m=3, both with order zero.
Thus alpha is a nonzero holomorphic differential in every allowed case.

Consequently 1 belongs to every full V_D for an effective reduced marking,
and cannot belong to M_K. For the example marking consisting of the q_i
and infinity, the a_j alpha have no other poles: at infinity the downstairs
expression has order m-j-1, at least -1, and pullback of a simple pole
remains simple. Thus M_K really is a proper subspace of a logarithmic
space, not a substitute full canonical space. No rank equality with that
full space is claimed or follows from the abstract rank-m construction.

If D(h)=1 for rational h, then d_(L/K)h=alpha. After extending constants,
a pole of h of positive order n would give a differential pole of order
n+1, impossible for alpha. With no poles, h is constant on the proper
integral curve, so dh=0, again impossible. This proves absence of any
rational slice, and excludes a polynomial Keller mate for this u (a
nonzero constant Jacobian could be rescaled to a slice).

REPLACEMENT ARGUMENT: none required.

CONDITIONAL SUFFIX THAT SURVIVES: A nowhere-vanishing section of the actual
full logarithmic module still gives a constant coefficient and contradicts
the mate's pole order. The unrestricted producer and the actual-source
uniform-injection theorem remain open independently.

UNNECESSARY DEPENDENCIES: No global classification, finite search,
integration algorithm, family compactification, or converse residue
criterion is used. The m specified residue functionals suffice.

NON-CLAIMS: This refutes only the consumer built from the listed abstract
properties plus uniform fibrewise injection. It realizes neither the full
Keller module nor its rational slice, excludes no new actual-source genus
class, and supplies neither inverse identities nor a Keller counterexample.
Curve residues and the proper-curve pole argument imply nothing here about
surface fibres of the three-dimensional control.

REOPENING CONDITION: A changed formula or decisive map, or a concrete defect
in the reconstruction. A new producer must consume additional actual-source
information absent here, such as fullness coupled to the polynomial mate.
