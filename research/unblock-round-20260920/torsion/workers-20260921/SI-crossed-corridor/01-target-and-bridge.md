# SI-crossed-corridor: exact target and first unsupported bridge

Worker: Fable/Claude frontier worker (lane: special-infinity residual, 35%),
21 September 2026. Live main at start: `b6921e3d2039811dd4793337da20a3846db383b6`.
Scratch evidence only; no authoritative status edits; no Git operations.
Predecessor: W2 = `../SI-deepest-residual/` (blob `57a6c56` of `02-result.md`).

## EXACT TARGET (restated)

Member (W2 section 4, exact): `p = t^4 + 4t`,

    q = t^10 + 10 t^7 + 3 t^6 + 30 t^4 + 18 t^3 - 2 t^2 + 20 t      (lam = 3),

in the family `q_lam = t^10 + 10t^7 + 30t^4 + 20t + lam (t^6 + 6t^3) + (6 lam - 20) t^2`
(`Qt = w^5 + lam w^3 + (6 lam - 20) w`, `w^2 = p`). W2's exact profile:
birational, one unibranch `A_2` at `t = -1` (`x = -3`), seven ordinary
nodes, smooth folds at `t = -zeta, -zeta^2` (`x = -3 zeta, -3 zeta^2`),
`nu_1 != 0`, `nonshear(V) = 0` (rigid deepest residual member).

Claim: there exist a regular reference fibre `L = {x = x_0}` of the
`p`-projection, and three paths `gamma_0, gamma_1, gamma_2` in the
`x`-plane minus all critical values (cusp value `-3`, fold values
`-3 zeta^k`, the node values), from `-3`, `-3 zeta`, `-3 zeta^2`
respectively to `x_0` (the initial point excepted), such that:

* the two sheets coalescing at `t = -1` (resp. `-zeta`, `-zeta^2`),
  continued along `gamma_j`, are joined in every fibre of `gamma_j` by the
  STRAIGHT chord in the `y`-line, and this chord contains no other
  puncture of that fibre (the family of chords is an actual transport of
  the cusp cluster disk / the fold vanishing arcs to `L`);
* in `L` the three chords form an embedded spanning tree of the four
  punctures (a star or a path), so that thin disks `D_0` (cusp chord) and
  `E_1, E_2` (fold chords, in the tree order) satisfy the LITERAL hypotheses
  of C/293 section 2 (each `E_j` encloses exactly one old and one new
  puncture, `E_j meets D_(j-1)` in a disk about the old puncture, same
  based meridian at the overlap).

Then the `A_2` local group at `t = -1` surjects onto `pi_1(A^2 minus C)`
(C/293 s.2, reviewed C/294), and C/267 (reviewed) excludes `C` as the
COMPLETE irreducible nonproper divisor of any polynomial Keller map with
`mu > 1`. The claim concerns the complete irreducible divisor `C = image(p, q)`.

Fallback target (if straight chords fail along every path): the same with
W2's crossing-tolerant Theorem 3.3 (author level) at the LAST step only.

Frame: `L` regular; all disks, arcs, basepoints in `L`; the whiskers are the
normal-tube paths of C/284 s.2; the transported disks are actual transports
along `gamma_j` (a continuous family of embedded chords avoiding the other
punctures IS such a transport, C/293 s.5 mechanism).

Statement made unnecessary on success: W2's residual item (R1) for this
member ("C4 fails on both rays with the crossing puncture the other fold's
endpoint") is removed for `lam = 3`; the tooling residual "exact
certificates only on zeta-symmetric rays" is removed if the certificate
scheme works along arbitrary piecewise-linear paths.

Secondary target: a certificate scheme for arbitrary PL base paths with
rational vertices, and a family statement for `p = t^4 + 4t`, one bad point,
with the residual as an exact condition.

## FIRST UNSUPPORTED BRIDGE

W2 proved (Theorem 3.1, author) that on the zeta-symmetric rays the chord
transport is certified by Sturm counts, and showed (exact) that for
`lam = 3` the fold chords on both rays are crossed by the other fold's
endpoint puncture. The first implication not established is:

> for `lam = 3` there is SOME base fibre and SOME system of base paths for
> which the three transported chords are uncrossed and form a tree in `L`.

Nothing in W2 rules this out (W2 tested 20 straight paths from the fold
values only), and nothing supports it. Attacked below: (a) independent
replay of W2's crossing; (b) `pi_1(A^2 minus C)` by braid monodromy and a
group-level test of cusp-generation; (c) obstruction analysis: does an
invariant forbid a tree for every path system?; then the construction with
a rigorous certificate along a piecewise-linear path.

## Contract (research-workflow section 2)

    CLAIM: the corridor star above for the lam = 3 member; secondary: PL-path certificate
           scheme and family statement for p = t^4+4t single-bad-point members.
    SOURCE: C[t] -> C[x,y], (x,y) = (p(t), q(t)), p = t^4 + 4t, q as above; live main b6921e3d.
    INPUTS: established: C/293 s.2 + C/294 (ordered tree, scoped PASS), C/267 (PASS),
            C/284-285 (PASS). Author: W2 Theorem 3.1/3.3, W2's exact profile of lam = 3.
            Open: existence of an uncrossed corridor system for lam = 3.
    DELTA: a corridor system not restricted to zeta-symmetric rays and a certificate
           along piecewise-linear paths (validated interval arithmetic in place of
           W2's Sturm counts), or an exact obstruction.
    FIRST GAP: the bridge above.
    CONTROLS: lam = 1 (W2-certified positive member), the ray path for lam = 3 (the
           certifier must REPORT the crossing), a path through a critical value
           (the certifier must refuse), a wrong pair (non-coalescing sheets) at the
           start (the certifier must refuse).
    OUTPUT: 02-result.md, scripts, receipt.txt; consumer C/293 s.2 + C/267.
    CHECK: replay scripts; review the specification-to-code map of the interval
           certificate (Smith/Gershgorin root inclusion + interval chord test).
