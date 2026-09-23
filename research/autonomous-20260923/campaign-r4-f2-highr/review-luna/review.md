# Independent Luna review: R4 degree-eleven, vertical degree four source reduction

23 September 2026. Fresh independent review of the frozen source reduction.

## Verdict

**PASS-WITH-SCOPE** for the stated reduction: an actual plane Keller map of
field degree `mu=11` with the reviewed complete support `D union D'`, missing
primes `E(3,2)` and `E'(2,1)`, and `r=deg(y|D'^nu)=4` has a generic original
source fibre of genus zero with exactly three poles of its actual mate. The
reviewed three-polar adapter therefore supplies its polynomial residue triad
on the unchanged original `A^2`.

No r=4 exclusion or realization is proved. The all-noncoordinate triad
obstruction remains open; `r>=5`, `mu>=12`, and unrestricted JC2 are outside
scope. The finite branch-cycle construction is a cover-of-a-line control,
not a representation of the complete complement group or an actual Keller
source. No central-fibre limit is claimed.

**FIRST BAD BRIDGE:** none in the stated reduction.

## Frozen inputs and provenance

- Base commit: `7a64bc9b6f2e787069f13407053c52b011b05fa5`.
- Candidate patch SHA-256: `e73884f1865e63bee5ec5531b75a64d3a76510d861063eea5d0f7025cbdfa9f0`.
- Candidate proof SHA-256: `fc0182c40f934bf03e576ed0b545891a61e7c98616877762b52e2272a1178564`.
- Corrected `freeze.json` SHA-256: `c4e15953a684341bc1ce7c5208268d4d9045086c8813c6345e26c475915a4afd`.
- All 22 file hashes listed in the corrected receipt match. I also checked
  the 18 referenced dependency proof/review blobs at both the frozen base and
  current `origin/main`; all match. Main advanced after the freeze, but none
  of these dependency blobs changed.

The initial receipt had a malformed 63-character digest for
`research/autonomous-20260922/two-polar-source-sections/review-astra/review.md`.
The author corrected it during review to the actual digest
`01c2c65055768bc8b3a7de6364c6a03c190f0e2e957bcd2e4eedb08315d92350`.
The tracked review content and its two-polar scope were intact throughout.
The R4 argument does not apply its two-polar conclusion; the separately
reviewed three-polar adapter reconstructs the required three-end extension.

## Source and directional ramification

The exact carrier is an actual source, not an abstract cover: the reviewed
R1/R2 input gives `mu=11`, the full nonproper support `D union D'`, exactly
the two missing primes `E(3,2)` and `E'(2,1)`, the target frame
`D={x^2=y^3}`, and `D'^nu=A^1`. The R2 qualification that branches of `D'`
are smooth is not used. The target swap `u=y o F`, `v=x o F` preserves the
Keller condition, field degree, complete support, and finite normalizer on
the same original plane.

On the cusp normalization `(t^3,t^2)`, the degree of `y` is two; on `D'^nu`
it is the stipulated four. The reviewed directional formula therefore
counts both actual ramification primes:

```text
R_y = (3-1)*2*2 + (2-1)*1*4 = 8+4 = 12.
```

The formula is for ramification of `v` on the finite normalizer fibre. Its
Riemann--Hurwitz identity gives
`12 = 11 + 2g + k - 2`, hence `2g+k=3`. Since `g>=0` and `k>=1`, the only
possibilities are `(g,k)=(0,3)` and `(1,1)`. The reviewed elliptic one-polar
exclusion applies to this actual Keller pair and target coordinate and
removes `(1,1)`. Thus the generic fibre is geometrically rational and has
exactly three `v`-polar ends.

The eight deleted finite-normalizer points are counted separately: the
generic `u`-line meets `D^nu` in two points, with two `E` points above each,
and meets `D'^nu` in four points, with one `E'` point above each. These are
eight finite-`v` points removed to recover the original source fibre; they
are not polar ends. The three poles lie over `v=infinity`. This distinction
matches the directional theorem, which explicitly keeps finite missing
points out of `k`.

## Three-polar adapter

The hypotheses of the reviewed adapter are met on the actual `A^2`: the
directional result supplies a geometrically rational generic fibre and the
three polar sections; `u` has no critical point because `(u,v)` is a Keller
pair; and the finite normalizer is the one for this same pair. Its reviewed
conclusion gives polynomials `A,B` in the original source ring with
`(A,B)=C[a,b]`, `C=B-A != 0`,

```text
B delta(A)-A delta(B) = A B (B-A),
C(u,B/(B-A)) = C(a,b),
delta(h)=Jac_(a,b)(u,h).
```

The reviewed coordinate obstruction excludes any of `A`, `B`, or `B-A`
being a polynomial coordinate, since each would force a critical point of
`u`. This leaves the all-noncoordinate triad case as the exact next target;
it is not excluded here. The finite three-polar model controls do not realize
the retained original plane and are not used as a source theorem.

## Branch-cycle control and exact check

With right-to-left composition, the two displayed cusp permutations have
type `3^2 1^5` after fixing labels 9--11. Direct image tracing gives
`aba=bab=(1 7 6 8)(2 5 4 3)`. Their joint action is transitive on labels
1--8. The four transpositions
`(1 9),(1 10),(1 11),(1 2)` make the full eleven-label action transitive.
Tracing the product right-to-left gives

```text
a b (1 9) (1 10) (1 11) (1 2)
  = (1 7 6 4 8)(2 11 10 9)(3 5).
```

The finite branch index is `2*4+4=12`; the product has three cycles, so its
index at infinity is `11-3=8`. Riemann--Hurwitz gives
`-22+12+8=-2`, hence genus zero. The supplied exact checker passes
(`timeout 120 python3 .../check.py`, exit 0); the cycle product and braid
relation above were also reconstructed directly by hand, independent of its
permutation-list composition routine. Riemann existence gives the claimed
connected cover of a line. No complete-complement relation, global covering
cocycle, central-fibre limit, or original-plane realization follows from
this control, as the candidate correctly states.

## Scope boundary

The reduction is sound and useful for the `r=4` carrier. The first decisive
unresolved implication is the all-noncoordinate source triad theorem. Until
that theorem or another actual-source exclusion is proved, this packet does
not close the R4 cell.
