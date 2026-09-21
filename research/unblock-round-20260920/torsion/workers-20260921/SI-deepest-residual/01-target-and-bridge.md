# SI-deepest-residual: exact target and first unsupported bridge

Worker: Fable/Claude frontier worker (lane: special-infinity residual),
21 September 2026. Live main at start: `98a8b9aee4ba111ef9db91611924581aa077020b`.
Scratch evidence only; no authoritative status edits; no Git operations.

## EXACT TARGET (restated)

Let `(p,q)` be a birational deepest special-infinity member of type
`(m'r, m's)`, `m' >= 2`, `gcd(r,s) = 1`, i.e. `q = Pol_(>=1)(Qt(p^(1/r))) + c`
with `Qt` monic of degree `s`, `Qt(0) = 0` (torsion/42, C/277 scoped PASS).
Put `beta := s - 2 - floor((s-1)/r)` and `nu_1 := [t^(-1)] Qt(w(t))`. Assume

* `nu_1 != 0` and `delta_bad := sum_(P bad) delta_P >= beta`
  (the torsion/48 rigid deepest residual: Astra's separation space `V`
  contains no non-shear direction, so Theorem B of
  `C/infinity-separation-conductor-20260921.md` does not apply);
* every finite non-node singular point of `C = image(p,q)` is unibranch.

Bad points are the parameters with `p'(t_0) = q'(t_0) = 0`; the other roots
of `p'` are smooth vertical tangencies (folds) of the `p`-projection of `C`.

Claim to attack (for every such member): EITHER

(i) every root of `p'` is a bad point (no fold), OR

(ii) for every smooth fold `a` (simple or not) there is an actual vanishing
arc of the two coalescing punctures in a fibre near `p(a)` and a path in the
regular locus of the `x`-line to a fixed reference fibre `L` such that the
transported arc lies in `L` with exactly one endpoint in the already
acquired disk `D_(j-1)` (the transported cluster of a bad unibranch point
together with the previously absorbed corridors) and one endpoint outside,
meeting `D_(j-1)` in a disk around that one puncture, all based in the same
normal-tube frame of C/284.

In case (ii) the ordered-tree lemma of C/293 section 2 (reviewed PASS with
scope in C/294) makes the root bad local group `K` surject onto
`pi_1(A2 minus C)`; C/267 (reviewed PASS) then excludes `C` as the COMPLETE
irreducible nonproper divisor of a polynomial Keller map of degree `mu > 1`.
With several root clusters, the joint version needs C/284--285 (same-tube
connectors) instead of C/267.

Frame requirements: the reference fibre `L = {x = x_0}` is a regular fibre
of the `p`-projection; all disks, arcs and basepoints live in `L`; every
transporting path avoids the fold, cusp and node values of the projection;
whiskers are the normal-tube paths of C/284 section 2. The claim concerns
the complete irreducible nonproper divisor, not a component.

If the claim succeeded for the whole residual class, the statement that
would become unnecessary is the separate "rigid deepest generation" producer
of PLAN lane 2: the residual would reduce to the no-fold generation
statement (worker R1-nofold) plus corridor production for folds.

## Consumer

C/293 section 2 (ordered tree) + C/267 (one unibranch local group, source
Euler, fixed retained sheet) for a single root cluster; C/284--285 for a
multi-core root. Both are reviewed.

## FIRST UNSUPPORTED BRIDGE

The intended proof of (ii) runs: fold vanishing arc (local, actual) ->
transport to `L` along an explicit path -> the transported arc is an
embedded arc in `L` meeting the previously acquired disk only at one
puncture. The first implication not independently reviewed is the middle
one: that a path exists along which the two coalescing punctures can be
joined by a STRAIGHT chord avoiding every other puncture (C/293 section 5's
mechanism), or, failing that, that the actual transported (curved) arc still
meets `D_(j-1)` in a single-puncture disk. Nothing in the deepest normal form
controls this: the normal form places the folds (roots of `p'` with
`q' != 0`) but says nothing about the chord geometry in a fibre.

This bridge is attacked below by exact computation (falsification first):
section 2 of `02-result.md` shows that (i) fails on explicit one-parameter
sub-families of the residual (`s = 5, 7, 9`); section 3 gives an exact straight-chord
certificate theorem (all real `q` with `p = t^4 + 4t` and a single unibranch
bad point) and exact positive instances; section 4 gives an exact member of
the residual family for which the straight-chord bridge FAILS on the natural
ray path, isolating the strictly smaller open bridge.

## Contract (research-workflow section 2)

    CLAIM: alternative (i) or (ii) above for the rigid deepest residual.
    SOURCE: C[t] -> C[x,y], (x,y) = (p(t), q(t)), monic p of degree n = m'r,
            deepest normal form in the monic branch w = p^(1/r); live main
            98a8b9ae.
    INPUTS: established: C/293 s.2 + C/294 (ordered tree, scoped PASS),
            C/267 (PASS), C/284-285 (PASS), C/277 (scoped PASS of the
            normal form).  Author: torsion/48 counts, Astra Theorems A/B
            (not used here except to define the residual).  Open: (ii)
            universally.
    DELTA: exact members of the residual WITH folds (so (i) is not a
            theorem); an exact certificate theorem for straight-chord
            corridors with p = t^4+4t; exact certified members s = 5, 7, 9;
            an exact residual-family member where the straight-chord
            bridge fails; mutation controls (non-deepest, nu_1 = 0).
    FIRST GAP: existence of corridors when the straight chord fails
            (curved transported arcs, other paths, other base fibres).
    CONTROLS: C/293's member (certificate reproduces the hand proof);
            numeric-vs-symbolic cross-check of the chord function.
    OUTPUT: 02-result.md, scripts, receipt.txt; consumer C/293 + C/267.
    CHECK: replay scripts (exact rationals; Sturm/real-root counting);
            review the geometric reading of certificates C1-C5.
