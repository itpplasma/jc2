# Fresh Luna audit: frozen R5 positive-loss candidate

## Freeze and independence

Reviewed only the frozen packet at base `15837cbd7ba5d3fab714bdf1a3cc8b463457a1e5`:

- `proof.md`: SHA256 `328646fa2a8e510b6e69c7451ab6f2ab7dc03a5cb951ce181b4106389c5dd666`
- `frozen.patch`: SHA256 `2e296b19e576f76b81df0ea9dfb6e8fd957ad0ae5765ba073920149a7a1e1844`

Both requested digests match. I also checked that the 24 dependency files named in `freeze.json` have their frozen base bytes. The checkout advanced while I was reviewing; no later proof, PLAN, graph, or BB1/BB2 result was imported into the argument. No source file outside this review was changed.

## Verdict

**VERDICT: PASS.**

**REVIEWED SCOPE:** The candidate excludes every *actual* Keller source satisfying all of its displayed hypotheses: the coprime irreducible, non-special marked (T(r,s)) end; residue degree one; exactly one missing prime (M\cong\mathbb A^1); a singular normalizer with its unique quotient chart (1/g(1,-e)), (g\ge2), ((g,e)=1); and (V_0) a solid torus ((t\le1)). This includes the surviving (D\ge2) cells and imposes no degree or positive-loss bound. It is not an unrestricted JC2 conclusion.

**FIRST BAD BRIDGE: none within that scope.** In particular, the common-boundary collar is enough to put the actual trace in the interior of the larger Stein surface used for MPV; the proof does not rely on treating the compact inner domain (W) itself as an open ambient surface.

## Source geometry, signs, and actual trace

The local quotient calculation and the source (S^3=\partial W_X\) give (P_M) as a solid torus with meridian-distance (g). Since (V_0) is also a solid torus, (S^3=V_0\cup_TP_M) is a genus-one splitting and the core (K'\) of (P_M) is an unknot. These are facts about the actual marked normalizer and original source ball, not an inference from an outgoing filling alone.

On the same marked torus the frozen packet has

```text
m_M = x beta + g lambda,    h = c beta + d lambda,
|xd-gc| = 1,                rs*x = mu*c.
```

The reviewed signed Euler change forces (xd-gc=+1); the sign is not selected after solving the absolute determinant equation. The lifted cone order (A=|c|) divides (r) or (s), so (r+s-A\ge2). Riemann--Hurwitz gives \(\mu(1/r+1/s)=e+1/A\). I checked the arithmetic below directly from these relations.

The normal cap is the actual smooth two-handle attached to (W_X=B^4). Its marked slope gives (K_{cap}=T(g,x)) and the Seifert framing (n=gx\ne0). The capped Seifert surface avoids the singular point and meets the smooth missing curve once. On (Y_{reg}), (dP\wedge dQ) has divisor ((e-1)M): it is nonzero on (X), has order (e-1) at the generic point of (M), and a nonzero section of a line bundle on a smooth surface has no additional isolated zero divisor. Thus the actual trace has \(\langle c_1,\Sigma\rangle=-(e-1)\). This uses the actual volume form and core--cocore intersection, not a local quotient substitute.

### Shared (V_0) face and interior containment

The apparent boundary problem is real: \(\partial W_X=S^3=V_0\cup P_M\), while the outer \(\partial W_Y=V_0(m_M)\) retains the common (V_0) face. The trace must therefore be regarded as a cornered submanifold whose zero-handle meets the outer boundary along that face; merely saying “(W) is Stein” would not put the trace in the interior.

The frozen construction supplies the needed collar. Its (f_0=|P|^2+|Q|^2) level comparison takes place in the actual outer end, in (Y_{reg}), and is the marked collar isotopy of the reviewed S1 Lemma 3.1. That isotopy transports the marked torus, \(\Delta\), and its disk bundle together. Since (W_X) is the complement of that disk-bundle neighborhood in (W_Y), it transports the complementary (B^4) as well; the actual cap handle (D'_t\times D_z) is carried with the same marked torus. Consequently the shared (V_0) face, the trace, its capped surface, and its attaching/product framing all move through one common collar. The collar misses the quotient singularity, so resolution is the identity on it.

Next take the slightly larger resolved domain used in §3.1. The inner (W_{res}), including its collar, is compactly contained in this larger domain. The BdO deformation is (C^\infty)-trivial, so it carries the whole inner trace into the interior of the deformed larger Stein surface, with a collar margin. This is the ambient Stein surface for §3.2; its proper holomorphic embedding supplies the small ball (B\) inside the trace's zero-handle and a larger regular sublevel containing the complete trace. The point can be chosen off \(\Sigma\), and the small ball then misses \(\Sigma\). Thus the trace is an embedded (X_n(K_{cap})) between (S^3) and its actual surgery boundary (N=S^3_n(K_{cap})), compactly inside an open Stein ambient surface.

The collar isotopy preserves the marked slope and the product framing, hence the integer (n). The subsequent differentiable trivialization is homotopic on the inner domain, carrying \(\Sigma\) and preserving the Chern pairing. This verifies the specific push required when (B^4) shares (V_0) with the outer boundary.

## Floer and adjunction bridges

MPV Theorem 3.1 accepts any integer framing and gives

```text
n + |<c1, Sigma>| <= 2 tau(K)
```

for a nonzero \hat-Floer cobordism map in the specified Spin-c structure. The contact-class paragraph immediately before the theorem gives the nonzero canonical map from (S^3) for the Stein cobordism. Cutting at (N=S^3_n(K_{cap})) is legitimate: (n\ne0), (H_1(N;\mathbb Z)) is finite, and (H^1(N;\mathbb Z)=0). Hence the two fixed Spin-c restrictions have a unique gluing; there is no extra Spin-c summand that could cancel the canonical map. The actual trace restriction map is nonzero and MPV applies. I checked the primary arXiv v1 statement and its all-integer wording: [Mark--Piccirillo--Vafaee, Theorem 3.1](https://arxiv.org/pdf/1710.08346v1).

For (x>0), the positive torus-knot value yields (e\le2-g-x), impossible. For (x=-k<0), the mirror value yields (e\le g+k). With (e=k+vg), (v\le1), the source equations reduce to

```text
k(r+s-A-vD) = v+1,    D=d>0.
```

If (v\le0), (r+s-A\ge2) makes the left side at least (2k\ge2), while the right side is at most one. Thus (v=1); then (e=g+k), (k(r+s-A-D)=2), and (k\in\{1,2\}). This is an all-degree reduction: it does not use the older \(|x|\le g\) window or a finite search.

For (k=1), the trace caps the unknot (T(g,-1)) to a sphere with square (-g\ne0) and (|\langle c_1,\Sigma\rangle|=g). Forstneric's Stein adjunction inequality for a nontrivial embedded sphere gives (-2\ge\Sigma^2+|\langle c_1,\Sigma\rangle|=0), a contradiction. The sphere is essential by its nonzero square. The primary statement and its negative-square case are [Forstneric, Appendix Theorem II](https://users.fmf.uni-lj.si/forstneric/papers/2003J.Geom.Anal.pdf).

For (k=2), (g) is odd and at least three. The *whole outer boundary* is the unknot filling with meridional coefficient (-2), hence (L(2,1)=\mathbb{RP}^3); this is not confused with the possibly reducible boundary of the knot trace. The induced Stein contact structure is positive and tight. Honda's Theorem 2.1 gives one positive tight class on (L(2,1)) (the continued fraction is ([-2]), count one), so Lisca's standard quotient-contact filling theorem applies. I checked the exact primary statements at [Honda, Theorem 2.1](https://msp.org/gt/2000/4-1/gt-v4-n1-p11-p.pdf) and [Lisca, Theorem 1.1, v4](https://arxiv.org/pdf/math/0312354v4); the erratum does not change Honda's theorem used here.

At ((p,q)=(2,1)), Lisca's sole unblown model has \(b_2=1\). The candidate's handle count gives \(\chi=2\); its rational-homology-sphere boundary and (H^3=0) give (b_1=0), hence (b_2=1). A Stein filling has no smooth ((-1))-sphere by the same adjunction inequality, so no blowup occurs. Meanwhile the actual minimal quotient resolution has (l\ge1) negative-definite exceptional spheres, disjoint from \(\Sigma\). Their intersection block with \(\Sigma\) is \([-2g]\oplus Q_{exc}\), nondegenerate. Pairing any rational homology relation with these classes proves they are independent, so (b_2(W)\ge1+l\ge2), contradiction. The exceptional spheres and \(\Sigma\) survive the differentiably trivial deformation.

The BdO hypotheses are met on the enlarged minimal resolution: it is smooth and relatively compact with strictly pseudoconvex boundary, all compact curves map to points of affine (Y) and are exceptional, and minimal resolution has no exceptional ((-1))-curve. The checked primary inputs are Theorem (2') and Proposition (2) in [Bogomolov--de Oliveira](https://www.math.miami.edu/~bdeolive/amss.pdf). The one-boundary-component contact conclusion does not require the deformation to preserve a particular contact form: tightness plus Honda's one-class count is sufficient.

## Applicability, controls, and evidence boundaries

The candidate's upstream carrier remains its explicit actual-source contract. The later BB2 equivariant-germ construction is a local quotient germ, not a Keller pair with the original (B^4), marked non-special (T(r,s)) end, and global filling; it shows that local germ existence alone cannot exclude the (|x|=1) case, but it does not contradict this global trace argument. BB2's (3,5), \(\mu=10\) census review is an exact-computation result about the indicated plane-curve presentations, not a producer of a source satisfying the full contract. Neither is used as a dependency. The newer conditional BB1 (h_M=1,t\le1) route similarly has different dependencies and does not weaken the implication proved here.

No computation supports the theorem. The two tuple calibrations in the candidate are consistency examples only; the universal reduction and contradictions are analytic/topological. The route is specific to dimension two: the original source ball, genus-one splitting, actual framed knot trace, Stein adjunction, and (\mathbb{RP}^3) filling classification have no stated counterpart in the C3 control with boundary (S^5).

**CONDITIONAL SUFFIX THAT SURVIVES:** If any upstream source-end producer is withheld, §§3--6 remain a valid conditional exclusion whenever the actual marked relations (2.1)--(2.5) hold on one normalizer and its trace.

**UNNECESSARY DEPENDENCIES:** The w9r2 finite window, the old finite tuple census, Hom cabling, Gordon--Luecke, and general lens-space contact classification are not used. The checked signed Euler rule in w10r1 is used only to fix the determinant sign.

**NON-CLAIMS:** No conclusion is made for multiple missing primes, special infinity, reducible/non-coprime nonproper curves, (t=2), or unrestricted JC2. The local quotient germ and finite branch census are not promoted to actual Keller sources.

**REOPENING CONDITION:** Reopen this pass only if a frozen source dependency changes, the actual common collar fails to transport the complementary (B^4)/marked cap as stated, the BdO deformation fails to contain the transported inner trace with a collar margin, or a counterexample satisfies the entire displayed actual-source contract.
