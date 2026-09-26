# Independent Astra audit: directional ramification bound

22 September 2026. Fresh audit, independent of the candidate author. Only
this review directory was written. No author proof, authoritative state,
staging, commit, or push was changed.

VERDICT: PASS, at the stated universal plane-source scope.

REVIEWED SCOPE: For every polynomial coordinate U on the target of an
actual plane Keller map, the directional identity

    R_U = mu + 2 g_U + k_U - 2

holds with the complete finite-normalizer ramification data. The case
`R_U=mu-1` forces invertibility. Hence every noninvertible plane Keller
map satisfies `R_U>=mu` in every such coordinate. Equality in that bound
forces `g_U=0,k_U=2` and is not excluded.

FIRST BAD BRIDGE: none.

## Freeze and dependencies

```text
task-start base: 4bf6992e6c5577dfd34301ce336bffeda775a045
observed HEAD: f43084fb6918dff2ad4623461d145d5da48d1c9d
candidate: ../01-directional-ramification-bound.md
candidate SHA256: aaf2125c0c8267ffc55cb64e2244a8b95f6cb206803ef0bdef97e4118aba3dac
dev/null patch SHA256: 7d4e17699b36ffa09360a002bd1026266ff05fd37f9dc04947b7502423b40db1
```

The candidate and patch digests were recomputed. All six repository
dependency hashes in its provenance table match: C/201 and its C/202
actual-source review, the projection-rigidity proof and review 136, and
the Nori continuation proof and its scoped review. The source interfaces,
projection-budget comparison, and exact negative-margin control were read.
The three-dimensional normalization control was also read for the scope
comparison; no independent re-audit of that separate control is claimed.

Primary inputs were checked at the exact cited versions:
[Chau, arXiv:0804.3172v3](https://arxiv.org/pdf/0804.3172v3),
Theorem 3 on printed page 2 and Theorem 4 with its proof on pages 2–3;
and [Neumann–Norbury, arXiv:math/9805093v1](https://arxiv.org/pdf/math/9805093v1),
Theorem 2 and the proof on both pages. Chau's two-rational-components
theorem was checked for the comparison with the earlier screen. Its
earlier erroneous versions are not used.

## Decisive checks

**There is no exceptional target-coordinate omission.** Postcomposition
by an actual target automorphism gives another Keller map and transports
the complete nonproper set. If U were constant on a component, that
component would be the whole coordinate line `U=c`, contradicting the
no-affine-line-component input. The normalization is A1, so U becomes a
nonconstant polynomial `a(t)`. The ring `C[t]` is finite over `C[a]`;
its intermediate coordinate ring is a finite `C[a]`-module because the
base is Noetherian. Thus the actual singular image curve, as well as its
normalization, is finite over U. Polynomial parametrizations in the
classical input do supply A1 normalization: their normal affine images
are rational curves dominated by A1 and can omit only one projective
point. No immersedness or residue-degree-one assumption enters here.

**Polar constancy is proved on a genuine finite cover.** Over a small
closed subdisc in the U-line, the complete nonproper set is compact under
its finite projection, hence V is bounded there. Above the remaining
exterior product, the original F is finite étale of degree mu by the
actual-source interface. The inclusion of a fixed annulus fibre into the
disc-times-annulus induces an isomorphism on fundamental groups. Therefore
each connected covering component restricts to one connected cyclic
annulus cover on every fibre. These are exactly the V-polar ends.
Their number is locally constant in U and therefore constant on C.
The argument makes no assertion of properness or topological constancy
for the whole affine polynomial family. All nonproper components,
including images of unramified missing primes, are needed in this step.

**Generic ramification accounting survives singular Y and arbitrary
residue degree.** A normal surface has only finitely many singular points.
For the fixed U, every missing prime is nonvertical because its finite
image curve is nonvertical. Choosing a general value avoids singular
images, projection critical values, and the finite exceptional loci of
the prime maps. Transverse base change at a generic ramified prime gives
curve index `e_i`; the residue map supplies `f_i` distinct points above
each of the `d_U(C_i)` generic intersections. Thus its contribution is
exactly `(e_i-1) f_i d_U(C_i)`. Several primes over one image must be
summed separately, as the candidate does.

The primitivity argument is valid on the original plane: the relative
constant-field normalization is an affine rational curve dominated by
an affine source line, hence A1. A nontrivial polynomial composition
`u=h(w)` would force `du=0` on a nonempty fibre over a root of `h'`.
Consequently the generic source fibre is geometrically integral. The
finite-normalizer fibre contains it densely in every component and is
smooth for the chosen value, hence is also integral. Its map to the
V-line has degree mu. The usual finite-map generic-rank argument, or
normal-surface miracle flatness over the regular target, justifies this
degree without assuming Y smooth everywhere.

The smooth completion has exactly `k_U` points over V-infinity, with
total ramification `mu-k_U`. Riemann–Hurwitz then gives the displayed
identity. Removing missing-normalizer points to recover the source
fibre does not change its genus or V-poles: those points have finite V
values. In particular, polar ends are not confused with all punctures.

**The equality consumer has the exact original-plane hypotheses.**
If `R_U<=mu-1`, nonnegative genus and `k_U>=1` force
`g_U=0,k_U=1,R_U=mu-1`. Every source fibre is smooth and reduced because
du never vanishes. On each component, v is nonconstant by the Keller
condition and therefore has a pole on the projective completion.
Distinct components contribute distinct branches. Constant polar count
one thus proves every fibre irreducible; this is a deduction, not an
imported hypothesis on special fibres.

Neumann–Norbury Theorem 2 applies to a rational polynomial on the
original A2 with all fibres irreducible. Rationality allows punctures;
one total puncture was not assumed. It makes u a source coordinate.
For a polynomial mate w, the Keller equation in `(u,w)` is
`d H_w=constant!=0`, so `v=H(u,w)=a w+b(u)` with `a!=0`. Both the
changed pair and the original F are automorphisms. No unsupported
one-rational-component version of Razar or Chau is used.

## Controls and comparison

The independent [oracle](./independent_oracle.py) uses exact rational
arithmetic and does not import the author calculation or the old pair
resultant. It confirms

    p''(-3/4)=9/4, q'(-3/4)=27/128,
    monic gcd(p-p(-3/4),q-q(-3/4))=t+3/4.

Thus the projection critical point is simple, immersive and has a unique
normalization preimage. The old one-value tangency theorem already rules
out a connected degree-five cover with those stated data. The new
application is valid but is not a newly established exclusion of that
control.

The oracle also checks a nonplane cyclic calibration, including a
nonlinear target shear. Its retained generic fibre is Gm, with two
punctures but only one pole, and `R_U=mu-1` really occurs. A constant
branch-projection mutation gives three smooth fibre components, showing
why étaleness on an arbitrary open source cannot replace plane-source
primitivity. The universal proof itself is geometric, not certified by
these computations.

```text
command: /Users/ert/code/infra/.venv/bin/python -B research/autonomous-20260922/universal-two-map-geometry-max/review-astra/independent_oracle.py
oracle SHA256: 4190a2dce8aa23fa994c63985f040c31973a80a58ea719a2b5d79e9bc6703f7d
Python 3.14.6; SymPy 1.14.0
final result: 8 check PASS lines, one terminal PASS line, zero failures
```

The first oracle run exposed a coefficient-domain-sensitive `Poly`
comparison (`QQ` versus `ZZ`); changing that check to polynomial-expression
equality fixed the harness without changing any mathematical expectation.

The old projection budget retains the stronger generic-linear statement
`deg Delta_pi>=mu+1`, obtained by selecting two rational directions if
it failed. The present result extends coverage to each exceptional linear
direction and every polynomial target coordinate, with the weaker bound
`R_U>=mu`. It does not prove positive genus in every direction. Historical
novelty was not assessed beyond this precise repository comparison.

The proof is plane-specific: one-coordinate fibres are curves and the
coordinate criterion is a theorem about polynomials on A2. The C3 control
has surface fibres at that stage. Neither its smooth finite free
normalizer nor its polynomial coframe supplies the missing curve argument.

REPLACEMENT ARGUMENT: none required.

CONDITIONAL SUFFIX THAT SURVIVES: the entire stated theorem and its scoped
application pass. No additional smoothness, prime-count, residue-degree,
or special-fibre irreducibility hypothesis is needed.

UNNECESSARY DEPENDENCIES: Nori margins, marked caps, the immersed-source
extension, and Chau's two-rational-components theorem are not premises
of the new bound. The latter theorem is used only for the older comparison.
No new global compactification or finite cutoff is required.

NON-CLAIMS: no upper bound forcing `R_U<=mu-1`, no exclusion of the
surviving `g_U=0,k_U=2` case, and no unrestricted JC2 proof or counterexample.
No authoritative promotion is made by this audit.

REOPENING CONDITION: a changed complete-support or original-plane
hypothesis, a changed divisor/residue weighting, an altered target map
that is not an automorphism, or a concrete defect in an imported theorem.
Excluding the two-polar-end case requires a new producer.
