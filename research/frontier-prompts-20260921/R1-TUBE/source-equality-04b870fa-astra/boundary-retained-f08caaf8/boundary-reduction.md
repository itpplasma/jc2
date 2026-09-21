# The actual boundary removes the residual cusp multiplier

21 September 2026. Author: GPT-6 Astra Pro.
Status: **AUTHOR-PROOF, with explicitly imported classical inputs; not independently reviewed.**
Initial source: `jc2@f08caaf84a996abe37684d92c5462ccab5109f7c`.
Owned continuation of `source-equality-04b870fa-astra/`; no other worker's proof is edited.

## Synchronization note

During this continuation, main advanced to
`a13ab3abf7fc0d93661066ccbb2e6cba05dc9fd4` and received the concurrent
`../global-line-reduction.md` (blob
`f45135d96a8eb8c921cbe779a37d6ff9f3c587cf`). It already obtains v=1 by a
stronger imported missing-line theorem. That file was read and preserved.
The Orevkov/point-blowdown argument below is an ALTERNATIVE author derivation,
not an additional elimination beyond that incoming result and not an
independent review of it. The principal new continuation here is the
retained-cover and actual node-pairing calculation in the companion files.

## 1. Statement and dependency boundary

Let F:X=A2_C -> T=A2_C be the ORIGINAL polynomial Keller map and
pi:Y->T its finite normalization, with the ORIGINAL open immersion X subset Y.
Assume the equality sector of ../proof.md Sections 5--6: the COMPLETE
irreducible A1-normalized nonproper divisor C has N>=1 ordinary nodes and
exactly one other finite singularity, a multiplicity-two unibranch point.

The parent author proofs give

    mu=2e, e>=2, d=e,
    Y smooth, one missing prime M, normal index e, residue degree one,
    target cusp (2,(2e-1)v), v positive odd,
    missing cusp germ M: z^2=u^v.

Those equality/normalizer results have NOT inherited the independent PASS
of ../proof.md Sections 1--4. They remain explicit author dependencies.

**Claim.** The original polynomial compactification forces M to be smooth,
so v=1. Thus the only target cusp allowed by these combined necessary
conditions is (2,2e-1). The classical one-dicritical degree-four theorem
further removes e=2. The remaining sector has e>=3; it is NOT excluded here.

More generally, the argument proves: in the actual finite normalization of
a polynomial Keller map, smoothness of Y forces every missing prime to be
a smooth affine line, and distinct missing primes to be disjoint, using the
specific boundary-chain model below. It is not an assertion about arbitrary
smooth finite analytic covers or arbitrary open surface embeddings.

## 2. The imported boundary theorem and the SAME normalization

Use the compactification of the original target as P1 times P1, and resolve
the original rational map from the projective source plane by blowups at
infinity. Orevkov [O86], Section 2, Lemma 2.1, supplies a smooth projective
surface S with full reduced SNC source boundary. For each connected piece
of the boundary over the affine target, its closure is a linear chain

    E_1 -- ... -- E_s -- D -- [infinity boundary].

Every E_j is mapped to a point; D alone is dicritical, and D meets the
infinity boundary at exactly one point at its other end. The finite part
D^o is therefore A1. A component with s=0 is allowed. This structural lemma
is proved before, and does not assume, the paper's degree-three theorem.
The source's actual polynomial coordinates are essential to its construction.

Put S^o=f^{-1}(T). The restriction f:S^o->T is proper, with the original
function-field extension C(x,y)/C(P,Q). Its Stein factorization is

    S^o --r--> Y --pi--> T.

Here the normal finite factor is precisely the integral closure of C[P,Q]
in C(x,y), not a newly chosen surface. The original source is unchanged:
f is quasi-finite and etale on X, so the proper birational map r is an
isomorphism over X. Its exceptional curves are exactly the finite constant
components E_j. Each connected chain is contracted to one point, and its
single dicritical D maps to the corresponding missing prime. Different
finite-boundary chains cannot acquire a common image under r, because r has
connected fibres and no curve connects the chains inside S^o.

These statements can also be read from integral closure and connected
fibres: r is birational, every curve contracted by pi after r was already
constant for f, and pi is finite. In particular there is no substitution
of a local model for the original finite normalization.

## 3. Endpoint contraction lemma

**Lemma.** Let r:V->W be a proper birational morphism of smooth complex
surfaces. Suppose that over a point w its exceptional divisor is a linear
chain of smooth rational curves. Suppose a smooth curve D on V meets that
chain only at an endpoint, once transversely, away from all other crossings.
Then the image r(D) is smooth at w and D->r(D) is a local isomorphism there.

**Proof.** A proper birational morphism between smooth surfaces factors
into blowups of closed points [S, Lemma 54.17.1, tag 0C5R]. Reverse a
factorization of the given morphism. Only curves in its exceptional chain
are contracted. At every stage the remaining chain, together with the
uncontracted curve D, is SNC and linear, with D at an end.

To check the induction rather than assume preservation of SNC, contract a
(-1)-curve A. It has at most two neighbours in that chain. Distinct
neighbours meet A transversely at DISTINCT points. Under the inverse of a
point blowup, these points specify distinct tangent directions at the
contracted point; each neighbour remains smooth, and two neighbours become
transverse. All other curves are unchanged. If A meets D, then D is one of
these neighbours and the same argument applies. If A is the last exceptional
curve, its single transverse intersection with D maps to a smooth point
of r(D). This proves the induction and the lemma. QED.

The transversality and endpoint conditions are load-bearing. For example,
under (a,b)->(x,y)=(a,ab), the smooth curve a=b^2 is tangent to the
exceptional curve a=0 and maps to the singular cusp y^2=x^3. That is NOT an
instance of the lemma. Nor may an exceptional chain with an internal arrow
be silently treated as an endpoint chain.

## 4. Application and precise improvement

The parent author proof proves that the actual Y is smooth. Apply the lemma
to each chain from Section 2, with D as the endpoint curve. Away from these
chains r is an isomorphism. Consequently the missing prime M is smooth
everywhere, and the induced map D^o=A1 -> M is an isomorphism. There are no
identifications of two distinct points of D^o: any such identification would
require a connected contracted fibre meeting D twice, contrary to the chain
model. The same argument gives the more general statement in Section 1.

At the equality cusp the parent identifies M with z^2=u^v, v odd. That germ
is smooth exactly when v=1, because its gradient at the origin vanishes
when v>1. Therefore

    v=1,       target cusp = (2,2e-1),       M=A1 smooth.

This removes an unbounded parameter by an actual polynomial-source
condition. The local finite germs Psi_(e,v) for v>1 in the parent remain
valid local controls. What fails for them is their realization as the
finite normalizer of this original polynomial source. The parent sentence
that smoothness alone does not imply smoothness of M is correct at the
local/abstract scope, but must no longer be used to keep v>1 alive after
this boundary adapter has been imported and checked.

## 5. The degree-four endpoint is a classical exclusion

When e=2 the field degree is mu=4. The chain-to-normalization bijection in
Section 2 and the already proved single missing prime give exactly one
dicritical, not merely an irreducible branch IMAGE. Domrina--Orevkov [DO98],
Theorem 0.2, excludes a four-sheeted locally invertible polynomial plane map
with one dicritical. Its hypotheses therefore match this endpoint.

This is a CLASSICAL-IMPORTED result; the theorem statement and precise
one-dicritical scope were read, but its full proof is not newly reconstructed
here. No unrestricted degree-four theorem is inferred from the broader
introductory announcement in that paper. After this import, e>=3.

## 6. What remains

Neither the smooth missing line nor v=1 proves that the same finite pair
P,Q cannot exist. The parent's global-control.md still prevents concluding
from a smooth surface, its Picard/canonical class or an exact two-form alone.
The companion retained-cover.md supplies further information on the
ORIGINAL pullback curve, and degree-six-pairing.md adds an actual connector
constraint at e=3. No infinity filling, same-tube generation, universal R1
coverage, or unrestricted inverse identity is claimed here.

References and source pins are recorded in references.md and dependencies.json.
