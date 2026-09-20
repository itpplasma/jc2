# Luna review: irreducible quadratic-projection sector

20 September 2026. **PASS WITH SCOPE; no promotion of the universal C
bridge.** This is an independent audit of `04-quadratic-projection-sector.md`
on the synchronized current main. The packet's QP1 and its conditional QP2
adapter are sound at the stated scope. The remaining source-to-sector adapter
is open.

## Frozen inputs

Review base:

```text
HEAD 490e47933a83827eb66b6d1bb5721e4d7796195b
```

The worktree had concurrent staged edits to `PLAN.md`,
`docs/proof-graph.yaml`, and `docs/route-ledger.md`; I did not modify or
unstage them. The reviewed file contents and immediate premises had these
SHA-256 digests at that base:

```text
949c11abaab0c6792309f3d29c5da6ab7968ba531031196b42e6c7e70b37a5e2  04-quadratic-projection-sector.md
f9a5362a88de8cf65206f09e2527654753ee13b15a217d22744f428f277cdfde  02-meridional-link-group-exclusion.md
e8136862b2e13e5003f6fb8007f8b1fc290f308431a5e4793acd4d03016363df  03-luna-review-meridional-link-group-exclusion.md
e1e3dbe1dff0d377cbb08e69d48ab7fcc79c9fe3b4364effc8727d15c8caa789  01-plane-boundary-theorem.md
a36405a4cb52de6c5ce3d2b548f0c0a94908a529b470bdd3a0413634318c3b12  02-luna-review-plane-boundary-theorem.md
8061b0707ff3704123f605ffd7be924b21dbcee47e61031ff3163a79ad859bbe  04-astra-cyclic-braid-adapter.md
8a51dc8127966968106db48fcb6dbb35aa903bb7fdda87efd9dc11310b01c88e  05-luna-review-cyclic-braid-adapter.md
52122d49c45ab261b27ebe2e1ede32c5ada2599cf43795750d07f7318264b52f  check_boundary_torsion.py
dc6997ecf98f1be410125c70f7e20757cfc2a965ae79266886a0ddf8712ec4d3  exact-receipt.json
```

The packet's embedded author base is historical; this review freezes the
actual current source files above.

## Reconstruction

1. If

   \[
   D=(v^2+B(u)v+C(u)=0)
   \]

   is irreducible and monic after a target polynomial automorphism, the shear
   (v\mapsto v+B(u)/2) gives (v^2=h(u)), with (h\in\mathbf C[u]) a
   nonzero nonsquare. Thus (h=a\prod_j(u-a_j)^{n_j}), and at least one
   (n_j) is odd. Therefore (q=\gcd_j n_j) is positive and odd.

2. Over the affine (u)-line with the roots (a_j) removed, the generic
   fiber is the (v)-line minus two points. A loop around (a_j) has actual
   two-strand braid (\sigma^{n_j}): a simple zero gives one half-twist and
   an order-(n_j) zero gives (n_j) half-twists. Monicity is load-bearing:
   no puncture escapes over a finite (u)-value, and the affine van Kampen
   presentation has no extra projective-infinity relation.

3. With genuine fiber meridians (a,b) and the Artin automorphism
   \(\sigma(a)=aba^{-1},\ \sigma(b)=a\), restoring the exceptional fibers
   gives

   \[
   G=F(a,b)/\!\!\left\langle\!\left\langle
   \sigma^{n_j}(g)g^{-1}:j, g\in F(a,b)
   \right\rangle\!\right\rangle .
   \]

   For (N_m=\langle\!\langle\sigma^m(g)g^{-1}\rangle\!\rangle),
   (N_m) is invariant under both \(\sigma\) and \(\sigma^{-1}\). Hence
   \(\sigma\) descends modulo the normal closure (N) of the (N_{n_j}).
   Bezout gives \(\sigma^q=1\) modulo (N), so (N_q\subseteq N); because
   (q\mid n_j), telescoping gives (N\subseteq N_q). Thus (N=N_q).

   The resulting marked group is the affine complement group of
   (v^2=u^q), namely the \((2,q)\) torus-knot group. The fiber generators
   are genuine meridians, and since (q) is odd the curve/link has one
   component. For (q=1) this is the unknot group \(\mathbf Z\); for
   (q\ge3) it is nonabelian.

4. The weighted radial scaling of (v^2=u^q) gives a deformation retraction
   of its complement onto the \((2,q)\) torus-knot exterior (up to the usual
   collar replacement). Therefore this is a meridian-preserving group model,
   not only an abstract presentation. The independently reviewed LF theorem
   applies to every transitive action of this group: after grouping fixed
   meridian lifts by peripheral orbits and filling all degree-one meridian
   slopes, a nontrivial action leaves at least one boundary torus and hence
   nonzero rational (H_1). The retained source filling quotient cannot be
   trivial when \(\mu>1\).

This proves QP1. It uses LF's meridian-preserving hypothesis and does not use
PB to manufacture a peripheral representation. PB is a separate source-side
homology constraint, not an omitted step in this sector.

## Polynomial-normalization adapter (QP2)

Let \(\nu(t)=(p(t),s(t))\) be a polynomial normalization of an irreducible
curve with \(\deg p=2\). Then \([\mathbf C(t):\mathbf C(p)]=2\), while
birationality forces (s\notin\mathbf C(p)). Since \(\mathbf C[t]\) is finite
integral over \(\mathbf C[p]\), (s) is integral over the integrally closed
ring \(\mathbf C[p]\). Its trace and norm therefore lie in \(\mathbf C[p]\),
so the minimal polynomial is

\[
V^2+B(U)V+C(U),\qquad B,C\in\mathbf C[U].
\]

It is the irreducible defining equation of the image curve, so QP1 applies.
Cusps and self-identifications do not affect this argument. Thus QP2 is a
valid conditional consumer whenever the stated *polynomial* normalization and
literal degree-two coordinate are available.

The sentence identifying this with the Chau (k=1,m'r=2) sector still needs
the separately stated source/target-frame adapter: the review does not certify
that literature-to-coordinate bridge.

## Exact replay and controls

There is no QP-specific executable checker in the packet. I replayed the
available exact boundary control, which is a dependency control rather than a
proof of QP:

```text
PYTHONDONTWRITEBYTECODE=1 python3 \\
  research/unblock-round-20260920/boundary-torsion/check_boundary_torsion.py \\
  --max-degree 12 --monodromy-degree 6
```

It exited zero with `status=EXACT-COMPUTATION-SCOPED`, Python 3.14.6,
SymPy 1.14.0, script digest
`52122d49c45ab261b27ebe2e1ede32c5ada2599cf43795750d07f7318264b52f`, and
the expected cyclic-cover table (degree 3: rank 2, torsion `2,6`; degree 12:
rank 4, torsion `12`). The replay also returned the legal/illegal retained
versus branched filling control as rank 1 versus rank 0.

An independent exact symbolic replay of the QP family and normalization
adapter returned:

```text
PASS: QP family normalization/gcd and degree-two monic-minimal-polynomial replay
```

This checks the displayed polynomial identities and sample integral
degree-two adapter; it is not a universal proof substitute for the argument
above.

## Verdict, first gap, and surviving scope

**VERDICT: PASS WITH SCOPE.** QP1 is a valid all-\(\mu\) exclusion of the
irreducible monic quadratic-projection sector, conditional on the independently
reviewed LF interface. QP2 is valid under its explicitly stated polynomial
normalization/coordinate hypotheses.

**FIRST BAD BRIDGE (outside the packet):**

\[
\text{arbitrary actual Keller nonproper divisor}
\Longrightarrow
\text{an irreducible monic quadratic projection, or another
meridian-preserving link-group model}.
\]

The packet does not cover projection degree at least three, reducible complete
nonproper divisors, or non-link-group complements. A link at infinity, an
abstract group quotient, or a numerical monodromy passport cannot replace the
meridian-preserving affine group adapter. No PB/C1--C5 universal contradiction
or JC2 conclusion follows.

**CONDITIONAL SUFFIX THAT SURVIVES:** whenever a future source-faithful adapter
supplies the QP1 hypotheses (including component and meridian labels), LF gives
the all-degree retained-filling contradiction and hence \(\mu=1\).

**REOPENING CONDITION:** provide a reviewed source-to-QP coordinate adapter
for an actual Keller nonproper divisor, or a separate reviewed peripheral
presentation for a degree-at-least-three/non-link-group case.
