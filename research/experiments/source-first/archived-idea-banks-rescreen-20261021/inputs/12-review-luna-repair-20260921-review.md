# Independent follow-up audit: smooth-point VF contraction

21 September 2026. This review audits only the repaired S.4(b) paragraph in
`02-result.md` and its use in the bounded abstract enumeration. It does not
edit or promote the author packet, PLAN, proof graph, or route ledger.

## Frozen input

```text
HEAD: 2f9565ce843a27eae555068e7afa0e1cc72ea7b0
02-result.md blob: ccaba51d8a5d3d54c26c6ab27011c03712d41316
worktree diff for 02-result.md (sha256):
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

The empty relevant worktree diff records that the repaired candidate is now
committed at the frozen HEAD; unrelated dirty paths were left untouched. The
audit uses the preceding scoped review, the actual-source interface and its
review, BGV Corollary 11.4(1)--(2), and the standard factorization of a proper
birational morphism of smooth surfaces into point blow-ups.

## Verdict

**PASS, at the following scope.** The repaired S.4(b) reduction is sufficient
to put the bounded enumeration in a model with zero or one VF cluster per
D-type dicritical, provided the already reviewed actual-source interface is
used to identify the resolution as an isomorphism over the retained affine
`A^2`. The universal discriminant implication remains OPEN; no bounded
enumeration result is promoted to an all-degree contradiction.

## Reconstruction

Let `rho: X~^0 -> Y` be the Stein factor of the restriction over the finite
target plane. The actual-source interface supplies `rho^{-1}(A^2)=A^2` and
the identity there. Hence a positive-dimensional fibre relevant to a VF
component lies over a point of a missing prime `M_j`, not over a retained
source point. BGV 11.4 gives that the `M_j` are disjoint copies of `A^1` and
that each contains at most one point of `Sing(Y)`.

For a smooth point `y in M_j`, choose a neighbourhood in the smooth locus of
`Y`. The restriction of `rho` is a proper birational morphism between smooth
surfaces, hence is a sequence of point blow-ups. Its exceptional fibre is a
connected negative-definite tree. The existing S.3/S.2(vi) attachment
statement puts this fibre in the VF subgraph, attached to exactly one
D-type component at one point; no infinity component or second missing prime
can meet it. Reversing the point blow-ups contracts the whole fibre to the
smooth point `y`. Since every curve in the fibre is mapped by both `phi` and
`psi` to the same finite target point, both joint morphisms factor through
the contraction. The fibre is outside the original affine source, so that
open `A^2` is unchanged. Locally the boundary is the total transform of the
single smooth branch `M_j`; inverse blow-ups/blow-downs therefore leave a
smooth surface with an SNC boundary pair.

There are only finitely many such exceptional fibres. Contracting all of
them leaves exceptional fibres only over `Sing(Y) cap M_j`. Zariski
connectedness makes the fibre over each singular point one connected VF
cluster, and BGV permits at most one such point on each `M_j`. Thus the
result has zero or one non-contractible VF cluster per D-type, exactly the
one-cluster-per-D-type abstraction used by `abstract_search.py`. Its finite
weight/size/component bounds remain explicit search caps, not consequences
of this reduction.

## Conditional suffix and non-claims

The identities, determinant formula, and the finite search remain conditional
on their stated imported hypotheses and exact caps. This repair does not
prove `|disc(<A,B_Q>^perp)| != mu^2` for arbitrary `mu`, weights, boundary
size, or VF cluster size; it does not exclude any Keller pair or finish JC2.

The reduction should be reopened only if the actual-source isomorphism over
the retained `A^2`, the one-point D-type attachment, or the BGV
at-most-one-singular-point statement is unavailable at the exact `Y` used by
the packet.
