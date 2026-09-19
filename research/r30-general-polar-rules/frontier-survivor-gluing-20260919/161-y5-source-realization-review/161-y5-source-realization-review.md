# Independent review 161: Y5 source-realization and nonbounding control

20 September 2026. Fresh Luna Max review of
`159-y5-source-realization-control` against the reviewed finite-normalization
suffix in `docs/proof.md` and the conditional SC-4 adapter in
`157-sc4-source-labelled-transfer`. The review is scoped to the
finite-normalization/open-source implications, the residue calculation, the
branch avoidance of the non-Keller control, and the (H_2(\mathbb A^2))
nonbounding claim.

## Verdict

**PASS WITH SCOPE after two scoped repairs.** The first replay was algebraically
correct, but the candidate needed (i) an explicit interpretation of the tube
as the rank-two-real normal disk bundle to (D), so that its boundary is the
real two-cycle used by SC-4, and (ii) an explicit avoidance condition for the
extra branch image of the non-Keller control. The note and checker now state
and verify both points.

## Frozen packet hashes after repair

```text
159-y5-source-realization-control.md
  c1c40b57319ee46beaccef8ec80fc28fd568daa55e2c7610952e5a5b69f632db
check_y5_source_realization_control.py
  5fa2a252c6199f9c3a6085d16089fc6e1b4bfb201813afe42de1c908b1d955e7
y5-source-realization-control.json
  6d5f87e4f58b316a85be3c940db389ceef5addcd3d37778650bddc06f8147595
```

The observed base was `0b9e4ce6`; the controller had unrelated dirty
authoritative files, which were not modified.

## Exact replay

```text
PYTHONDONTWRITEBYTECODE=1 python3 \
  research/r30-general-polar-rules/frontier-survivor-gluing-20260919/159-y5-source-realization-control/check_y5_source_realization_control.py
```

Result:

```text
PASS_EXACT_Y5_SOURCE_REALIZATION_CONTROL_WITH_SCOPE
```

The checker verifies the Jacobians, the finite normalization equations and
open-chart inverse, smoothness of the normalization surface, the boundary
parametrization and node, the escaping family, the residue, and the extra
branch-value separation.

## Mathematical audit

### Actual Keller finite-normalization part

Under the hypotheses already proved in `docs/proof.md`, (A) is finite over
(R=\mathbb C[P,Q]), (X=\operatorname{Spec}A) is normal, and
(U=\mathbb A^2\hookrightarrow X) is an open immersion. The boundary image
(D=\pi(X\setminus U)) is the nonproper-value locus. Over a compact set
disjoint from (D), the finite preimage has no boundary points and agrees
with the original source.

For a loop (sigma) in the smooth locus of (D), the repaired note uses
the normal complex disk bundle to (D) over (sigma). Its boundary
(	au) is a real two-torus/cycle. Since (	au\cap D=\varnothing),
(pi^{-1}(\tau)\subset U) is compact. In the Keller case the branch locus of
(pi) is contained in (D), so the preimage is a finite etale cover of
(	au), with closed oriented source two-cycles as components. This is a
valid source-labelled closed-lift statement; it does not make the map proper
over the central tube (T).

The finite-normalization input does not supply the next SC-4 hypothesis. If a
pulled-back closed class extended to the filled source (U=\mathbb A^2), its
integral on each compact source two-cycle would vanish because
(H_2(\mathbb A^2;\mathbb C)=0). A nonzero target tube period therefore
cannot simultaneously have that full-source closed extension. The packet
correctly records this as an obstruction to the proposed extension, not as a
source contradiction: a missing relative/boundary identity is precisely what
must still be proved.

The fact that (X) is only known normal, not smooth, is harmless here: the
preimage lies over the etale locus away from (D), where the finite cover is
smooth. No smoothness of the entire compactification is claimed.

### Explicit non-Keller control

For

\[
(u,v)=(x,xy^2+y),\qquad
(p,q)=(v^2-1,v(v^2-1)+u),
\]

the checker confirms

\[
J=-2v(2xy+1)=-2y(xy+1)(2xy+1)\ne1,
\]

so this is not a Keller pair. The surface

\[
v^2=p+1,
\qquad z^2-1-4qv+4p(p+1)=0
\]

is finite over the ((p,q))-plane, smooth, has function field
(\mathbb C(x,y)), and contains the source as the open (u\ne0) chart plus
(u=0,z=1). The omitted component (u=0,z=-1) maps to

\[
D_0: q^2=p^2(p+1),
\]

with normalization (p=t^2-1, q=t(t^2-1)). The two branches (t=\pm1)
map to the node.

For the rational form

\[
\eta=\frac{dp\wedge dq}{q^2-p^2(p+1)},
\]

the normalized residue is exactly

\[
\rho=\frac{dp}{2q}=\frac{dt}{t^2-1}.
\]

On a small loop around (t=1) it has residue (1/2), hence period
(\pi i\ne0) (up to orientation). The repair also checks that the extra
normalization branch values are away from this sufficiently small tube:
(v=0) gives (p=-1), while (z=0) gives
(q=v(v^2-1)-1/(4v)), whose values at (v=1,-1) are (-1/4,1/4).
Thus the control can use an unramified finite preimage of the selected tube
boundary. It remains deliberately non-Keller and cannot be used as a JC2
counterexample.

## First unsupported bridge

The first unresolved implication is exactly

\[
\text{target tube period + finite-normalization closed lifts}
\Longrightarrow
\text{an extended nonzero full-source class in }H_2(\mathbb A^2).
\]

The packet shows why this is not a consequence of (H_2(\mathbb A^2)=0):
that vanishing is the contradiction after an extension/nonbounding
certificate, not a producer of one. No source-uniform SC-4 transfer, trace
survival theorem, or JC2 conclusion follows.

## Nonclaims and reopening condition

- The non-Keller control is not a polynomial Keller counterexample.
- Finite normalization/open immersion does not imply properness over a tube
  meeting (D).
- A target residue does not by itself yield a nonzero full-source homology
  class.
- Reopen the route only with a source-faithful relative/boundary certificate
  that supplies the missing extension or an equivalent obstruction for an
  actual Keller source.

No PLAN, proof-graph, or frozen-registry file was modified.
