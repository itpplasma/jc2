# Independent Luna review: row 8c crossing control

Verdict: **PASS WITH SCOPE** for the stated local control and the refutation of
the inference “étale over $C_1^{sm}$ implies a constant-sheeted covering of
all of $C_1^{sm}$.” The packet does not give a plane Keller counterexample,
does not refute the conditional polynomial test-curve product (B)/(O) in
`bb2-r8c-B-cusp-monodromy`, and does not settle row 8c for actual Keller maps.

## Frozen inputs and reproducibility

I independently checked `freeze.json`. Its base is commit
`3b8ef97fd9b250577e907ddcf91b54b62565b45`, an ancestor of the checkout HEAD
`616c3f5845b28492067a7131d5a6bee8bb490463`. The SHA-256 digests of
`candidate.patch`, all three frozen packet files, and all six listed
dependencies match the manifest. The complete patch is therefore reproducible
against the stated base; no dependency drift was found.

I reran the exact localized-fibre oracle with `timeout 120`. It exited 0 and
reproduced both rows: for $e=1,3$, the fibre at $a=0$ is empty after
localizing at $u$, while the fibre at $a=1$ is reduced of length $e$.
This is an algebraic check of the fibre calculation; the topological
monodromy and covering conclusions below follow directly from the displayed
maps, not from the script.

## Independent reconstruction

For
\[
 \pi(u,v)=(a,b)=(u^e,v),\qquad Y=\mathbb A^2_{u,v},\qquad
 M=\{u=0\},\qquad X=Y\setminus M,
\]
the coordinate ring is free over \(\mathbb C[a,b]\) with basis
\(1,u,\ldots,u^{e-1}\), since \(u^e=a\). Thus \(\pi\) is finite of degree
\(e\). Its Jacobian determinant is \(e u^{e-1}\), a unit on \(X\), so
\(F=\pi|_X\) is étale. Let \(C_1=\{b=0\}\) and \(C_2=\{a=0\}\). They
are smooth and transverse at \(p=(0,0)\).

The retained inverse of \(C_1\) is \(\{v=0,u\ne0\}\), and its map to
\(C_1\) is \(u\mapsto u^e\). For \(a\ne0\) there are $e$ retained
points; over $p$ there are none. Hence the restriction is not a covering
of all \(C_1^{sm}=C_1\): its fibre cardinality is not locally constant at
the crossing. The smooth projective completion is \(\mathbb P^1_u\to
\mathbb P^1_a\), \(a=u^e\), with ramification index $e$ over $0$ and
infinity. A small positive loop about $a=0$ permutes the $e$ roots in
one $e$-cycle; the large-circle monodromy is also an $e$-cycle (with
inverse convention for the positive loop at infinity). Thus the extra finite
factor is at a point smooth on $C_1$, and that point is not a cusp. For
\(e=1\), the same disappearance occurs without ramification of the completed
curve map, confirming that the missing-point puncture is logically separate
from the branch-value puncture.

The localized equations used by the oracle are \(u^e-a=0\) and \(uw-1=0\).
At \(a=0\) they imply \(1=0\); at \(a=1\), elimination gives
\(u^e-1=0\), which is square-free in characteristic zero and has degree
\(e\). The exact computation is consistent with the direct geometric
calculation.

## Corrected factorization and scope boundary

For a finite \(\pi:Y\to\mathbb A^2\), normalize and complete each
dominating component of the retained inverse curve over \(C_1^{sm}\). The
induced maps to the smooth projective normalization of \(C_1\) are finite.
After deleting target infinity, branch values, points above singularities,
and images of points absent from the retained inverse curve, the remaining
map is finite, unramified, and proper. It is therefore a constant-degree
topological covering. On a rational base, choosing compatible access paths
gives the standard product of the finite puncture loops for the large circle.
Cross-component intersections belong in this puncture set even when smooth
on \(C_1\); the control supplies the nontrivial crossing meridian factor.
This repairs the local covering argument while preserving that product as a
conditional suffix.

The narrower cyclic-local-form repair is also sound under its stated premise:
away from \(\mathrm{Sing}(D)\), retained germs have local degree one by
étaleness and missing germs contribute no retained points, so the number of
retained sheets is locally constant on that stratum. Consequently
\(\nu_1^{-1}(\mathrm{Sing}(D))\), including cross-component intersections,
must be removed before applying the cusp-only fundamental-group product.

One important carrier limit is explicit in the author packet and must remain
attached to this verdict: in the displayed witness the complete nonproperness
divisor is only \(C_2\); \(C_1\) is a test curve, not a component of that
divisor. The control proves that étaleness alone does not provide the claimed
cover and that a crossing-type local factor cannot be omitted on those
hypotheses. It does not itself realize the configuration with \(C_1\) also a
component of the complete nonproperness divisor, much less with an original
Keller source. Thus it invalidates the stated local justification, while any
actual-Keller exclusion of such a crossing remains a separate possible
producer.

I independently checked the cited positive packet's §2. Its polynomial test
curve is assumed to meet the **complete** divisor only at finitely many
points, and its monodromy product is over every such puncture. The crossing
control does not contradict that argument or its orbit identity: it concerns
the separate assertion that the component-curve restriction is already a
cover over the cusp-only smooth locus.

No first bad bridge remains within the local-control claim. No authoritative
status, graph, plan, registry, or route-ledger change is implied by this
review.
