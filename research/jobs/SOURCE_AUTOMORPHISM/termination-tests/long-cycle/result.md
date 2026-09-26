# Audit: all-length nonlinear shear words at \(D_0\)

25 September 2026. Independent, scoped audit for `SOURCE_AUTOMORPHISM`.

## Verdict

**PASS WITH SCOPE.** The valuation recurrence in the frozen
`full-stabilizer/result.md` is valid for every finite alternating word of
nonlinear additive upper and lower shears specified there. A word with a
lower factor has negative valuation on \(XY\), so it cannot preserve the
ordered \(D_0\) mark \(v(xy)=1\). The recurrence is structural and independent
of word length or coefficient choices. It does not handle affine or linear
factors interspersed with triangular factors.

## Frozen input

- Candidate: `research/coord-20260924/queue/source-normalization/full-stabilizer/result.md`.
- Candidate SHA-256: `337a52ad0d78b73aa422d6e26d9d9d56edb42fca65925c4507d91ea22fa30412`.
- Candidate patch SHA-256: `ed866773ec12df8f450b5692410434d66d06bcdfb4d03418f062b2539e8eaeec`.
- Candidate freeze SHA-256: `015b1aa0fa941f13fc42e99a25b9ff420fc936cf36288b153e88dad139c2b133`.
- Candidate base: `2ea28830635fb6ad9b5c69d73004a268e487e998`.
- Its current proof-specific control files match the hashes listed in that
  freeze. `AGENTS.md` and `docs/proof-graph.yaml` have since changed; this
  audit uses the current job context and does not use those old snapshots as
  mathematical premises.
- The original worktree-input patch digest is
  `b674bcda34d709e902f3929f865192f7cec5e3376df1e8f065f925710ec7572b`.

## Reconstruction

At the generic point of \(D_0\), the chart gives \(v(x)=-2\), \(v(y)=3\),
and \(v(t)=v(xy)=1\). If \(v(z)<0\) and \(f\) has degree \(d\ge2\), then
the leading term of \(f(z)\) has valuation \(d v(z)\), strictly below the
valuation of every lower-degree term. Thus \(v(f(z))=d v(z)\), with no
coefficient cancellation.

Before the first lower shear there is at most one upper shear. It leaves
\(v(x)=-2\), \(v(y)=3\): every term of \(f(y)\) has nonnegative valuation,
so it cannot cancel the pole of \(x\). At the first lower shear of degree
\(m\ge2\), \(g(x)\) has valuation \(-2m<3\), giving
\(( -v(x),-v(y))=(2,2m)\), so both coordinates now have poles and \(b>a\).

Write the subsequent pole orders as \(a=-v(x)>0\), \(b=-v(y)>0\). After a
lower shear, \(b>a\). The next upper shear of degree \(d\ge2\) has
\(v(f(y))=-db<-a=v(x)\), hence
\((a,b)\mapsto(db,b)\). This yields \(a\ge2b\). The next lower shear of
degree \(e\ge2\) has \(v(g(x))=-ea<-b=v(y)\), hence
\((a,b)\mapsto(a,ea)\), restoring \(b>a\). Induction gives strict
valuation separation at every step, so the dominant terms cannot cancel.

At the end \(v(X)=-a<0\) and \(v(Y)=-b<0\), and therefore
\(v(XY)=-(a+b)<0\), contradicting preservation of the ordered \(D_0\)
mark, which requires \(v(XY)=1\). This covers any finite word length. Each
factor is a polynomial automorphism of determinant one, so precomposing an
actual polynomial Keller pair by such a word preserves polynomiality and
its constant Jacobian; the obstruction is the marked-chart condition.

## Boundary and remaining gap

This is a concrete all-length no-go for pure alternating additive shears
with every factor degree at least two. It subsumes bounded word checks in
that exact class. It does not cover affine factors outside the triangular
subgroup, triangular factors with affine or linear terms, or arbitrary
Jung–van der Kulk words. The first extension remains the shortest reduced
affine-containing word and an exact test of its \(D_0\) valuation. A single
such word preserving \(D_0\) would refute the stronger blanket extension;
absence from a finite census would not prove it.

No full marked-stabilizer theorem, selected normalizing rule, termination
invariant, split Keller source, or JC2 conclusion follows. The companion
whole-pair degree calculation in the candidate is outside this audit's
scope; its stated S17 hypotheses remain required.
