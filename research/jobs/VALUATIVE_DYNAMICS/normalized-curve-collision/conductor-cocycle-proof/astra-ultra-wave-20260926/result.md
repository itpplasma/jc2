# Complete affine collision–conductor identity

Status: independent author derivation; **fresh independent Luna review required**.
Consumer: VALUATIVE_DYNAMICS. Job: conductor-cocycle-proof.
Base inspected: `fee96b67c543684cac7a329bba8dca8c3d714fb7`.
Exact input and output byte hashes are recorded in `freeze.json` beside this file.

## Claim and scope

Let F: A2_C -> A2_C be polynomial and étale. Let C be an irreducible
closed reduced curve, D its reduced closed image, and f=F|C. Assume that
the induced map h: C^nu -> D^nu is an isomorphism and that C^nu=A1.
The normalization-isomorphism assertion is an input, not proved here.
For every z in D, the analytic branches i of D at z have a canonical
partition P_z: two branches share a block exactly when their unique
source branches have the same basepoint p in f^(-1)(z).
Then

    delta_aff(D)-delta_aff(C)
      = sum_z sum_{i<j in distinct blocks of P_z} I_z(i,j) >= 0.       (B1)

Each internal branch delta and every contact within a source basepoint
is retained. The equality case is equivalent to f being injective on
closed points, and in that case **f is an isomorphism of affine curves**.
No branch at infinity is counted or silently transported into this sum.

The proof below also gives the complete intermediate normalization
algebra and the componentwise change of its conductor ideal. The A1
hypothesis is needed here only to write the common normalization ring
as C[t]; the same argument works for any common affine normalization.

## 1. Global algebra: finiteness and the equality case

Use B=O(D), A=O(C), and T=C[t], identified through h. These letters are
local proof notation, not the global Keller-lift B in the project contract.
The actual maps give inclusions

    B subset A subset T.

Because T is the finite normalization of B, its B-submodule A is finite.
Consequently f is finite and surjective; there are no missing affine
target points. Both T/B and T/A have finite C-dimension, equal to the
sums of the respective local delta invariants. The exact sequence

    0 -> A/B -> T/B -> T/A -> 0                                (1)

gives delta_aff(D)-delta_aff(C)=dim_C(A/B). In particular a zero
increment implies A=B and f is an isomorphism. This implication does
not rely on treating a finite bijective morphism as an isomorphism:
such an inference alone would fail for the normalization of a cusp.

## 2. All finite branches and the basepoint partition

Fix z in D. Its normalization preimages correspond to all analytic
branches at z. The isomorphism h puts those points in bijection with
source normalization points, and nu_C assigns each to one p over z.
This proves that P_z consists of disjoint nonempty blocks covering every
target branch, with no duplication. This use of h is indispensable.

Let R=C[[u,v]] be the completed ambient ring at z, and choose distinct
irreducibles f_1,...,f_r with the reduced equation of D equal to their
product. Put B_z^hat=R/(product_i f_i) and N_z=product_i C[[t_i]].
The latter is the completed normalization, including singular branches.

Étaleness and residue field C give an isomorphism of completed ambient
plane rings at each p and z. Under it the local equation of C at p is,
up to a unit, g_p=product_{i in P_z(p)} f_i. Indeed the reduced local
equation of C divides the pulled-back equation of D, and the preceding
normalization bijection identifies exactly which irreducible factors occur.
Thus this is an isomorphism of the entire formal embedded germs, not
just a finite jet or a branch-count statement.

Completing the finite B-algebra A at z gives canonically

    A_z^hat := A tensor_B B_z^hat
              = product_{p over z} O_C,p^hat
              = product_{p over z} R/(g_p),
    B_z^hat subset A_z^hat subset N_z.                         (2)

The product permits independent values at different source basepoints;
within each factor its multiplication and every gluing condition survive.
The normalized branch coordinates in (2) are identified by the actual h.
Completion preserves all the finite lengths in question, and (1) gives

    delta(D,z)-sum_{p over z} delta(C,p)
                      = length_C(A_z^hat/B_z^hat).             (3)

## 3. Exact two-block sequence and its uniform iteration

For relatively prime reduced products g,h of distinct branch equations,
there is an exact sequence

    0 -> R/(gh) -> R/(g) direct-sum R/(h) -> R/(g,h) -> 0.       (4)

The first map is diagonal restriction and the last takes the difference
of the two residue classes. Exactness follows from (g) intersect (h)=(gh).
The final length is I(g,h). Contact additivity is itself exact: in
R/(g), multiplication by a factor h_1 with no common branch with g
gives

    0 -> R/(g,h_2) -> R/(g,h_1*h_2) -> R/(g,h_1) -> 0,

where the first arrow multiplies by h_1. This proves
I(g,h_1*h_2)=I(g,h_1)+I(g,h_2), and symmetry gives additivity in g.

Iterate (4) over the source-basepoint blocks in (2). Each two-block
term expands into the intersections between its individual branches.
Every pair in different blocks occurs once and only once. Hence

    length_C(A_z^hat/B_z^hat)
         = sum_{i<j in distinct blocks} I(f_i,f_j).             (5)

This is a proof for every finite branch set and all contact orders.
Equivalently, iterating down to individual branches proves directly

    delta(D,z)=sum_i delta(branch_i)+sum_{i<j} I(f_i,f_j).

The first sum need not vanish. The second sum includes tangencies of
arbitrarily high order even when both branches are smooth. Étaleness
retains both terms for each source-basepoint block; only cross-block
terms remain in (5). Summing (3) proves (B1).

Distinct plane branches through z have positive finite intersection
multiplicity. Thus a fiber with at least two source points contributes
strictly positively, while a single-block fiber contributes zero.
This proves the claimed equivalence with point injectivity; (1) proves
the stronger isomorphism conclusion.

## 4. The full conductor ideals, without a derivative surrogate

Let N_i=C[[t_i]], B_i=R/(f_i), and let the intrinsic conductor of
B_i subset N_i be t_i^(c_i) N_i. For any block S containing i,
the elements of R/(product_{j in S}f_j) supported on the i-th
normalization component are exactly

    (product_{j in S, j != i} f_j)|_i * B_i.

To see this, a lift in R must vanish on all other components, hence be
divisible by their product; R is a unique factorization ring. Requiring
that such an element remain in the ring after multiplication by every
element of N_i then gives the exact i-th conductor component

    t_i^(c_i + sum_{j in S, j != i} I(f_i,f_j)) N_i.           (6)

Here ord_{t_i}(f_j|_i)=I(f_i,f_j). One elementary justification is to
compare multiplication by f_j on B_i and N_i: the induced endomorphism
of the finite-dimensional N_i/B_i has equal-dimensional kernel and
cokernel, so length(B_i/f_j B_i)=length(N_i/f_j N_i).

It follows from (6) that passing from A_z^hat to B_z^hat raises the
i-th conductor exponent by exactly

    d_i = sum_{j in a different source-basepoint block} I(f_i,f_j).

Consequently sum_i d_i=2 length(A_z^hat/B_z^hat). This also records
which normalized branches acquire each conductor increment. Formulae
(2) and (4), rather than the exponent vector alone, retain the full
completed subrings and their multiplication. No claim is made that a
conductor ideal by itself determines the entire singularity algebra.

## 5. Exact controls and their admitted scope

All displayed local lengths are over C. Polynomial calculations use Q
coefficients, embedded in C. Completion is at the displayed origin;
in particular factors with nonzero constant term are units. The script
`controls.py` independently checks the polynomial identities, Jacobians,
local orders, and derivative gcds; its bounded samples are checks of
the uniform derivations below, not the basis of their universal claims.

**Cusp, with whole-plane étaleness.** Take C:(y^2=x^3), normalized by
(t^2,t^3), and F(x,y)=(x,y+x^2), with Jacobian 1 everywhere. The target
equation is (Y-X^2)^2=X^3. In the target coordinates u=X,v=Y-X^2,
the source and target completed rings are both C[[t^2,t^3]], equal to
C+t^2 C[[t]]. Their delta is 1 and conductor is t^2 C[[t]]. There is
one branch and one source basepoint; the increment is zero. This checks
explicitly that an intrinsic unibranch delta is preserved, not discarded.

**Node and tacnode, including an arbitrary-contact family.** For k>=1,
take the smooth graph C_k with parametrization (t,t(t^2-1)^k) and the
polynomial map F(x,y)=(x^2,y). Its image has parametrization

    (X,Y)=(t^2,t(t^2-1)^k),  Y^2=X(X-1)^(2k).

The equation is irreducible and t=Y/(X-1)^k in its function field, so
the normalization map is degree one. The sole singular target point
is (1,0), supplied by t=+1 and -1. At these source points J_F=+2,-2.
In the target formal coordinates u=X-1 and v=Y/sqrt(1+u), whose
denominator is a unit, the branches are v=+u^k and v=-u^k. Thus

    B_k={(a,b) in C[[u]]^2 : a-b is divisible by u^k},
    N/B_k = C[[u]]/(u^k),  conductor(B_k,N)=u^k N.

The source intermediate algebra is N because the smooth branches have
different source basepoints. The increment is k. The cases k=1 and k=2
are respectively a node and tacnode. These are actual polynomial curve
maps but **not Keller maps**: J_F=0 along x=0. The map is étale on the
entire open set x!=0 containing both colliding source germs. At t=0,
where ambient étaleness fails, the source and target curve germs are
nevertheless smooth (Y'(0)=(-1)^k), so no additional delta occurs.
The global delta calculation is valid by this direct germ check, not
by claiming these controls satisfy the whole-plane theorem hypotheses.

For every k, the source derivative gcd is 1, and the target derivative
gcd gcd(2t, d/dt[t(t^2-1)^k]) is also 1: the second derivative component
is nonzero at t=0, the only possible root of the first. Nevertheless
the delta increment is k. A derivative-gcd replacement therefore loses
unbounded contact information even within this precisely stated control.

**Mixed multibranch control, with one old and two new contacts.** In
R=C[[u,v]], use the cusp f_1=v^2-u^3, tangent line f_2=v, and transverse
line f_3=v-u. Their intrinsic deltas are (1,0,0), and the pairwise
intersection multiplicities are I_12=3, I_13=2, I_23=1. Partition the
branches into source basepoints {1,2} and {3}. The source is the disjoint
union of these two plane germs; each ambient map to the target germ is
the identity, hence formally étale. This is a formal/local model, with
no assertion that it is a single global irreducible A1-normalized
curve or the restriction of one entire Keller map.

The completed source algebra is A=R/(f_1*f_2) direct-sum R/(f_3),
and target algebra B=R/(f_1*f_2*f_3). Sequence (4) identifies

    A/B = R/(v(v^2-u^3),v-u) = C[[u]]/(u^3(1-u)),

of length 3. The factor 1-u is a unit here; counting its other root
would be an incorrect global-polynomial calculation of a local length.
The source delta is 1+3=4; the target delta is 1+3+2+1=7.
With parameters (u,v)=(t^2,t^3),(s,0),(r,r), the conductor ideals in
N=C[[t]] direct-sum C[[s]] direct-sum C[[r]] are

    conductor(A,N) = t^5 C[[t]] direct-sum s^3 C[[s]] direct-sum C[[r]],
    conductor(B,N) = t^7 C[[t]] direct-sum s^4 C[[s]] direct-sum r^3 C[[r]].

The exponent shifts (2,1,3) have sum 6, twice the increment. The old
cusp-line contact of order 3 and the intrinsic cusp delta 1 remain
inside one source factor and cancel from (B1).

**Deliberately failed étaleness hypothesis.** Take the line C:y=0
and G(x,y)=(x^2,x^3+y). Its image is the cusp, and the normalization
map is an isomorphism. The map on C identifies no distinct points,
but delta increases from 0 to 1. Here J_G=2x vanishes at the source
origin: the sole branch itself changes from smooth to cuspidal. This
is a counterexample to (B1) with ambient étaleness removed, and also
to the inference that normalization isomorphism plus point injectivity
alone makes the singular curve restriction an isomorphism.

## Return contract

- Exact claim: (B1), the complete algebra (2), conductor formula (6),
  and equivalence of zero increment, point injectivity, and isomorphy.
- Proof/evidence: Sections 1–4 are uniform exact proofs. Section 5 gives
  complete representative rings and explicitly scoped positive and
  deliberately failed-hypothesis controls; `controls-output.json` records
  exact polynomial checks. No finite-prefix experiment substitutes for proof.
- First gap: none found in the conditional identity. Input A, identifying
  the normalizations for the actual source, is separately audited. Beyond
  this identity there is no supplied mechanism forcing a cross-block pair.
- Conditional suffix: on any orbit where A applies, (B1) telescopes and
  the increments are nonnegative; a zero step is a curve isomorphism.
  A contradiction from positive increments still requires an independent
  finite-conductor budget or another global obstruction.
- Nonclaims: no normalization theorem is proved here; no collision,
  bounded conductor, orbit periodicity, inverse theorem, or source-global
  conclusion is obtained from the local or non-Keller controls. No infinity
  invariant or derivative-gcd ledger replaces the complete affine algebra.
- Next distinct test: for an actual Keller nonproper orbit, produce a point
  of the off-diagonal fiber product of one orbit curve with itself over its
  image, or identify an actual-source obstruction to its being empty. This
  must use more than the completed étale germs, normalization degree, and
  the cocycle, all of which permit a zero-increment orbit.
- Admission: fresh independent review required; no controller promotion.
