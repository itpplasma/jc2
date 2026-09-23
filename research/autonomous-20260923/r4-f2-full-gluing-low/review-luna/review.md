# Independent Luna audit: R4 f=2 Seifert cone filter and collar control

23 September 2026. Fresh independent review of the frozen packet.

## Freeze and verdict

**VERDICT: PASS WITH SCOPE. FIRST BAD BRIDGE: none for the stated necessary condition and topological collar countercontrol.**

Reviewed base: `84550a44c4b7052c750156719160d9b5553439f2`.
The proof hash is `64c89432003a3fd94867fb8219c25b68bae307905f53da9a5a8551f4da180d00`; the candidate patch hash is
`364681cb26cd8e0d43839847baf1a5a722e62d6160c2f7a23ab1ac9eefc05132`.
The frozen dependency hashes in `freeze.json` were checked and match, including the reviewed smooth-cap adapter and T123 actual-complement criterion. The checkout has unrelated shared edits; this review neither stages nor changes authoritative files.

## Reconstructed necessary condition

The input is an actual selected smooth missing prime with `e=3,f=2`, together with a supplied adjacent orientable-base Seifert piece `W` in the actual covered source-end decomposition. In the selected boundary basis, the adapter gives

    m_M -> 3m,
    lambda -> -2 ell -(2c-1)m.

For primitive target fibre `h=t m+ell`, `B=t-c`, and `g=gcd(3,2B+1)`, its primitive lift is

    h_* = ((2B+1)/g)m_M -(3/g)lambda,
    degree(h_* over h)=6/g.

Its distance from the disk-cap meridian `lambda` is `kappa=|2B+1|/g`. Since `2B+1` is odd and nonzero, the cap is never a fibre filling. Extending the fibration over this solid-torus cap preserves the orientable base genus and adds exactly one exceptional core of order `kappa` when `kappa>1`; for `kappa=1` the core is regular. Write `W'` for this capped piece.

The key actual-source step is valid at the stated scope: the reviewed cap adapter identifies this selected cap in the full source boundary, retains every other boundary component, and after restoring all actual complementary pieces the boundary is the original source `S^3`. Hence `W'` is an actual compact Seifert submanifold embedded in that `S^3`. Applying T123's coarse capped-base orbifold quotient gives base genus zero, at most two cone points, and coprime orders if there are two. This gives exactly

    G=0,  s + [kappa>1] <= 2,

with coprimality for a resulting two-cone list. No complement is replaced by a solid torus. If `W'` has empty boundary, it is the full connected `S^3`; the same capped-base quotient applies directly, so the empty-boundary endpoint is covered too. The four values with `kappa=1` are exactly `B=-2,-1,0,1`.

The cone restriction is only necessary. In particular zero- and one-cone pieces survive and the proof correctly does not infer a contradiction for the actual Keller source.

## Collar-cover control

The displayed map on `T^2 x I` has matrix

    [ 3  -15 ]
    [ 0   -2 ]

in the stated meridian/longitude bases and has determinant `-6`, hence is a connected six-sheet torus cover extended over the interval. Its source fibre `5m_M-lambda` maps to `30m+2ell=2(15m+ell)`, so fibre degree is two and base degree is three. Both source and target pieces are regular annular Seifert pieces. Filling one source end along `lambda` gives the Seifert solid torus over a disk with one cone of order five: the meridian/fibre distance is five. Filling the other end along `m_M` produces `S^3`, since the two filling slopes are a basis and have distance one. Thus all pieces of the modeled collar and both fillings are retained; the example satisfies the filter with `s=0`, `kappa=5`.

This is a topological covering and filling record only. The second source filling has no asserted retained/missing-prime marking and is not shown to extend over a prescribed target piece. It therefore refutes the weaker inference from the selected lattice plus an `S^3` filling, but is not an actual global Keller-source cover and does not refute the actual-source cone condition.

The degree-12 polynomial finite-map control has the same selected constants `c=8,t=15,B=7,g=3,kappa=5` and compatible peripheral lattice, as the separately reviewed adapter computes. Its etale source complement is `A^1 x G_m`, with boundary `S^1 x S^2`, not `A^2` with boundary `S^3`. It fails precisely the actual-source embedding premise needed to apply the S3 Seifert-submanifold criterion. It remains a valid non-Keller control to any proposed implication based on the scalar lattice alone; its global covered Seifert-piece cones were not calculated and are not inferred here.

## Scope and residual

The author packet correctly retains the other boundary pieces and actual fillings in the source application, and correctly distinguishes it from both the collar-only record and the degree-12 non-Keller control. The first remaining bridge is the production of forbidden cones or incompatible actual boundary meridians from the full target-piece decomposition and covering data. No global gluing enumeration, Keller exclusion, or unrestricted JC2 conclusion follows from this result. The general three-dimensional control lacks the actual source `S^3` embedding, so it does not trigger this dimension-two criterion.

No computation is load-bearing; all checks above are direct lattice, slope-distance, Seifert-filling, and quotient-group calculations. No repository tests were run.
