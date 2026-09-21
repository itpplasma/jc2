# Independent audit — vertical-translate product peripheral image

VERDICT: PASS

REVIEWED SCOPE:

I audited the exact Hroot claim in `/tmp/astra-product-geometry.md`: the
branched critical-point lift in Lemma A, fixed-critical-value normality, the
fixed-f punctured-t-line saturation in Lemma B, the local lollipop loops in an
actual component normal bundle, the centralizer-coordinate lift, simultaneous
root-map surjectivity, and the generic vertical-translate/intersection scope.
The result is a scoped PASS for the root-image statement

    nu_*(Gamma_i)=C_(B_n)(sigma_i) x prod_(j != i) B_n,

not a PASS for the actual complement product assertion (P) or for any Euler
consumer.

FROZEN INPUTS:

- Candidate SHA-256:
  `a3fe8fa9658cbc354421c84f304dbba053fa3ded026744a4cd7e52dca87493e2`.
- Research pin: `32db1437359d32966123a9499f355d08e10829dc`.
  The shared research worktree contains unrelated changes; all cited files
  were read with `git show` at that pin and no repository files were edited.
- C/70 general peripheral SHA-256
  `3fd108e484906bfbde538a0e7f63f1b069f7f6715034c8c6f2774e794de71c2d`.
- C/77 independent peripheral review SHA-256
  `15042f66cd8e84f64b9cb353cbbb55454a446ff8352e6ba24c35d50a1c39f2f0`.
- C/79 ordinary marked braid packet / C/82 review SHA-256
  `7fab57a8065db0b3129bbbdad901c3d3dc65a8ece27d78997dc76a69b4d59ac7` /
  `0be9d1f82b8d7d30bbb9795eeae2070739e6406f33785eaf71e1f6c15c48f99b`.
- The separate C86 finite-intersection author file was present only as an
  untracked worktree file, SHA-256
  `c0bad4ca9aa4a7df4639c7aa3fc8e1d55547b841d0465ca49506102cc1d2a0fa`;
  its general formula is not needed for Hroot.

FIRST BAD BRIDGE:

None in Hroot at the stated root-image scope. The first application gap is
exactly the packet's Pgap: a surjective tuple root map is not silently an
isomorphism, so its image theorem cannot by itself identify the actual
complement group with `prod_i B_n` or transport arbitrary actual-source
monodromy through that quotient. If the product assertion P is separately
proved, add the missing explicit Hopfian step (a surjective endomorphism of
the finitely generated residually finite product of braid groups is
injective), with the literal factor marking aligned; alternatively assume
monodromy factors through `nu`. The packet correctly leaves this outside
Hroot and claims no product theorem.

EVIDENCE — LEMMA A (BRANCHED CRITICAL-VALUE LIFT):

For the total space of pairs `(p,t)` with p monic, squarefree,
`p'(t)=0`, and `p(t) != 0`, forgetting t maps to the squarefree monic
polynomial space. A based loop can be perturbed off the derivative
discriminant on its open interval. The roots of p' can then be followed
continuously along the interval, starting at the unique critical root of
`p_0=z^n+delta_0`; at the endpoint all critical roots again coincide at 0.
Thus the lift is closed even though the finite map is branched. Along it the
critical value never vanishes, since a squarefree p cannot have a critical
root. This proves the total root image is all B_n, with no unjustified
unramified-cover assumption.

The critical-value map to C* is locally trivial by the displayed scaling
`p(z) |-> lambda^n p(z/lambda)`, `t |-> lambda t`, with
`lambda^n=delta/delta_0`. A fibre is a nonempty Zariski-open subset of an
affine space and is connected. Its root image is therefore normal in B_n.
The fibre contains a small meridian of a polynomial with one ordinary double
root and a distinguished, different critical point of value delta. The
double-root meridian is a half twist; its normal closure is B_n. Hence every
fixed-nonzero-critical-value fibre has root image B_n. Ramification and the
singular derivative fibre at the basepoint do not invalidate the argument.

EVIDENCE — LEMMA B (FIXED f, NO ESCAPE, FIBRE NORMALITY):

The coordinate map

    (t,q) |-> delta+(z-t)^2 q(z)

is triangular in `(t,c_(n-1),...,c_2)`, so the fixed-delta family is
`C_t x C_c^(n-2)`. The discriminant K(c,delta)(t) has degree
`N=n(n-2)`, with nonzero leading coefficient independent of c. The infinity
expansion has critical roots `z/t -> zeta`, `zeta^(n-1)=1`, `zeta != 1`, and
critical values asymptotic to `(n-1)(1-zeta)t^n`; the exact product gives the
nonzero leading term proportional to delta. Thus no puncture escapes at a
bounded coefficient path.

The squarefree-K coefficient locus is nonempty: for `f=z^n`, the displayed
factorization has pairwise disjoint simple zero sets. Over it, the N punctures
move in disjoint discs and define a locally trivial punctured-line bundle.
The complement of this coefficient locus inside the fixed-delta E is a
proper complex algebraic subset, so general-position perturbation makes the
inclusion of the squarefree-K open subspace surjective on pi_1. The fibre
image is therefore normal in pi_1(E), whose root image is B_n by Lemma A.
A simple K-zero is a transverse ordinary discriminant crossing: a multiple
double root or a triple root would make the discriminant zero non-simple.
Its t-lasso is a positive half twist. Since N>0, the fixed-f t-line image
contains a half twist and, by normality, is all B_n.

The bounded replay `python3 /tmp/astra-general-peripheral-check.py` exited 0
in 0.668 s. It returned the quartic factorization and exact degree/leading
term, squarefreeness for n=4,...,9, and the monomial nonsquarefree controls.
Checker SHA-256:
`bb945e97384a0a4ae8ac08c3e931675410f863f9a09af9f3a824504626f4f435`.

EVIDENCE — ACTUAL COMPONENT PERIPHERALS:

Fix i and j != i. On D_i's normalization, the j-th factor is
`R_(f,b_i-b_j)(t,z)`. Its K-zero parameters are exactly D_i intersect D_j.
For an ordinary transverse mutual node q, choose a small t-disc containing
only q and a normal framing of D_i. A lollipop around q in the punctured
normal bundle has the following root images:

- factor j: a positive half twist, because the K-zero is simple;
- factor i: identity, because the normal push-off is a fixed nonzero normal
  coordinate over a disc in the individual smooth D_i-complement, so the
  local loop contracts there;
- factor l outside {i,j}: identity, after shrinking the disc and push-off so
  that the l-th polynomial remains squarefree; no third component meets q.

The stem is traversed out and back by the same bundle path. Shrinking the
normal displacement to zero along the compact local t-loop is legitimate for
factor j (the loop avoids q and hence D_j); it identifies the j braid with the
fixed-f lasso. Paths in the direct-product target conjugate only the j
coordinate. Lemma B therefore gives

    {1} x ... x B_n(j) x ... x {1} <= nu_*(Gamma_i)

for every j != i. This is a genuine simultaneous tuple statement, not merely
separate factorwise generation.

To obtain the i-coordinate, compare the actual normal-circle bundle (with the
finite mutual punctures removed) to the individual D_i normal bundle. The
actual total space is obtained by deleting finitely many circle fibres from
the latter 3-manifold. Any based loop can be perturbed off those codimension-2
fibres, so pi_1 inclusion is surjective. C/70/C/77 supplies the full
`C_(B_n)(sigma_i)` image for the individual bundle. Lift any such loop to the
actual bundle, then cancel its other tuple coordinates using the supported
j-subgroups above. This proves the whole centralizer product is contained in
`nu_*(Gamma_i)`.

The reverse containment is immediate: an oriented normal-circle peripheral
loop centralizes the positive meridian in factor i; all other tuple factors
are unrestricted. Therefore Hroot follows.

EVIDENCE — MARKING, SHIFTS, AND COUNTS:

The local normal displacement has root-separation coordinate
`w=-delta/q_(c,t)(t)+O(delta^2)` with `q_(c,t)(t)=f''(t)/2 != 0` on the
smooth normalization locus, so the local meridian has degree `+1` and is the
literal positive half twist. C/79/C/82 supplies the ordinary marked family
context but is not used to replace the tuple root-image proof by injectivity.

For a fixed ordinary f, a nonzero generic vertical shift avoids the finitely
many values putting an intrinsic cusp/node of one translate on the other.
At any remaining intersection the two parameters satisfy `f'(t)=f'(u)`
with `t != u`; the tangent directions `(-1,t)` and `(-1,u)` are distinct,
so the contact is transverse. A finite tuple of shift levels avoids triple
intersections by the same finite-avoidance argument. Lemma B gives exactly
`N=n(n-2)=(n-1)^2-1` distinct mutual nodes when K is squarefree. The C86
author formula `n(n-2)+deg(g-f)` is consistent with this vertical case, but
is not needed for the root-image proof.

The bounded ordinary-family replay `python3 /tmp/astra-all-ordinary-braid-check.py`
also exited 0. It verified the Maxwell determinant, witness and infinity
identities for n=4,...,12, and the quartic cusp control. Checker SHA-256:
`48b0009810ec701b4967efd9c2768910ff15c56ced2df7726be4bd352c4c565e`.

CONDITIONAL SUFFIX THAT SURVIVES:

For every n>=4 and finite k>=2 in the squarefree ordinary vertical-translate
locus, the literal tuple root map is onto `B_n^k`, and each actual component
peripheral image has the stated centralizer-times-other-factors image. This
remains valid even if the full complement root map has a kernel. With a
separately established marked product/isomorphism (or an explicit source
monodromy factorization), the image theorem supplies the H* peripheral input
for downstream conditional arguments.

UNNECESSARY DEPENDENCIES:

No Oka–Sakamoto degree-product theorem, generic-plane Lefschetz theorem,
path-tree assignment, or full-complement injectivity is used. The finite
checkers are controls only. C/79/C/82 are contextual for the ordinary marked
locus, while C/70/C/77 are the relevant centralizer input.

NON-CLAIMS:

No actual product complement group P is proved. No arbitrary actual monodromy
may be treated as a B_n^k action through a merely surjective root map. No
Euler exclusion, retained-label theorem, universal reducible theorem, or
unrestricted JC2 conclusion follows. The separate vertical-product
countercontrol packet was not used as evidence here.

REOPENING CONDITION:

Reopen if a fixed-f K is nonsquarefree, a claimed mutual node is singular or
triple, the normal push-off cannot be chosen with the stated local factor
identities, the deleted-fibre inclusion fails the codimension-2 perturbation,
or an application invokes actual P/monodromy factorization without an
independent injectivity/Hopfian bridge.
