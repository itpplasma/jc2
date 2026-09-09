# Independent audit of the finite-subring zero-moment counterexample

VERDICT: **PASS**.

REVIEWED SCOPE: the complete frozen `/Users/ert/proj/meta-audit-evidence/finite-subring-zero-moments-max-20260909.md`, SHA-256 `485c2d9e0fdded66d6040d5e6c3d92625d79d5f1cb9e43128fd05b03bc13e8d3`, mathematical base `jc2@2280872595025a1e6b625ab93e31d92f85e71571`. The digest and repository base were checked. The proposed `f=z w^d`, `g=w^(d−1)` corollary is reviewed separately below because it is not part of the frozen packet.

FIRST BAD BRIDGE: none in the stated scope.

## Finite geometry and full normalization

The two affine charts in the packet cover the entire displayed hypersurface, solve respectively for `w` and `z`, and have dense isomorphic overlap. Thus the surface is smooth and integral with function field `C(t,z)`, and the complement of the original plane is exactly the stated affine line `E`.

The binary form is nonzero over every target point because its middle coefficient is one. Its positive degree gives finite, nonempty geometric fibers. The projection is projective and therefore finite by [Stacks 02LS](https://stacks.math.columbia.edu/tag/02LS). Affineness follows from finiteness over the affine target.

The hypersurface equation is a nonzero section on the integral relative projective line, so the displayed injective hypersurface sequence applies. The four cohomology groups used in the packet are the correct specialization of [Stacks, Lemma 30.8.1](https://stacks.math.columbia.edu/tag/01XS), with projective dimension one and twist `−d−1`. It yields `0→B→A→B^d→0`, which splits as a sequence of `B`-modules. Consequently `A` is free of rank `d+1` over `B=C[z,w]`.

The monomials `1,w,…,w^(d−1)` give a basis of `B` over the embedded polynomial ring `R=C[z,w^d]`. Composing these two free extensions gives rank `d(d+1)` over `R`. Smoothness gives normality, and integrality in both directions identifies `A` with the full integral closure of `R` in the same `C(t,z)`. No partial extension or changed function field is used.

## Functional and all-degree calculation

This audit treats `L` exactly as defined in (4). A global regular function restricts to a polynomial on the dense original plane, so its polynomial antiderivative in `z` exists uniquely with zero constant term. Substitution produces a finite Laurent polynomial in `s`; extraction of its `s^1` coefficient defines a `C`-linear functional on `A`. No unasserted identification with a de Rham period is needed for this calculation or the counterexample.

For `z^a w^b`, put `v=−s^d u` after substituting `t=s^(−1)`. Then `w=s^(−1)(1−u)`, `v^a=(−1)^a s^(da)u^a`, and `dv=−s^d du`. The total scalar factor is therefore exactly

    (−1)^(a+1) s^(d(a+1)−b).

The remaining integral is `a!b!/(a+b+1)!`, by integration by parts for all nonnegative integers `a,b`. Its coefficient is nonzero. Hence only exponent `d(a+1)−b=1` contributes to `L`. This proves the displayed formula and its resonance shift for every asserted index, including `a=0` or `b=0`.

For every monomial of `R`, the `w` exponent is divisible by `d`, whereas the required resonant exponent is congruent to `−1` modulo `d`. Since `d≥2`, none resonates. Linearity gives `L(R)=0`. The element `w^(d−1)∈A` does resonate and has value `−1/d`, so the functional is nonzero. The claimed failure of restriction from a finite extension is therefore exact.

Direct differentiation of the transition also confirms both signs in the volume form and primitive. Their coefficients are regular for every `d≥2`, and the form vanishes along `E` to order `d−1`.

## Generator and ramification checks

The new pair `P'=z+w^d`, `Q'=z+2w^d` generates exactly `R`, since `w^d=Q'−P'` and `z=2P'−Q'`. At `t=0`, one has `w=0`, and both polynomials restrict to `z`. If either were `h(g(t,z))` with `deg h≥2`, then `g(0,z)` could not be constant, and degree multiplication would force `deg_z h(g(0,z))≥2`, contradicting its value `z`. Thus the asserted individual noncompositeness holds. No assertion about every linear combination is needed.

Differentiating `Q=w^d` gives the factor `d w^(d−1)`, and differentiating `w=t^(d+1)z+t` gives the bracket in (7). Substitution `t^d z=sw−1` gives (8), including its sign. The two critical loci in the packet are disjoint by the printed case split. The equation `w=0` may describe a reducible curve on the original plane; the packet does not assume irreducibility and retains its whole zero locus.

At the generic point of `E`, the normal target function is `P=s^d(−1+sw)`, so its ramification index is `d`. The boundary residue map is `w↦Q=w^d`, of degree `d`. The generic boundary coefficient is therefore `d−1`, agreeing with the source volume order. At the particular point `s=w=0`, the additional vanishing of the Jacobian ratio is retained, not dismissed. These computations confirm the stated failure of the global Keller identity and do not import a Keller-only boundary budget into this non-Keller control.

## Separate proposed corollary

The proposed corollary is **PASS**. Let `f=z w^d∈R` and `g=w^(d−1)∈A`. For every integer `n≥0`,

    f^n=z^n w^(dn),
    gf^n=z^n w^(dn+d−1).

The first exponent fails the resonance condition for `a=n`, whereas the second satisfies it exactly. Therefore

    L(f^n)=0,
    L(gf^n)=(−1)^(n+1) n! (dn+d−1)! / ((d+1)n+d)! ≠ 0.

This includes `n=0`, giving `L(1)=0` and `L(g)=−1/d`. All factorial arguments are nonnegative for the stated range. The conclusion follows for all degrees directly from the proved formula, not from the controller's finite checks.

## Review endpoint

REPLACEMENT ARGUMENT: none required.

CONDITIONAL SUFFIX THAT SURVIVES: the counterexample invalidates the stated finite-subring restriction step for this literal coefficient functional. Any use involving an actual Keller map must still supply its own coupled differential input. The packet explicitly does not claim that its finite target pair is Keller.

UNNECESSARY DEPENDENCIES: a separate de Rham-period adapter, the earlier source-projective descent theorem, and numerical moment sampling are unnecessary for the displayed finite surface and literal-functional counterexample.

EVIDENCE BOUNDARY: the formulas and universal arguments were independently rederived here, and the primary Stacks statements were opened and checked. The controller reports 256 direct rational integral checks; those were not rerun or counted as this reviewer's computation. No repository edits, formalization, delegation, or promotion occurred.

NON-CLAIMS: no JC2 proof or counterexample, no claim about an unasserted functional convention, and no audit of ongoing moment-repair proposals.

REOPENING CONDITION: none for the reviewed scoped result; a materially different functional or added coupled Keller premise would be a new statement requiring a new proof.
