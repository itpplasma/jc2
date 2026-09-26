# Independent proof audit: orbit 1806 integral link

## Frozen inputs

- Base commit: `73ea85a430659be05d312c4d0cdb6a47bc0dbe0a` (checkout `HEAD` matches).
- Task patch SHA256: `946a7f06a799cbfebbe46b2e79c7fc12771fc435c00e642c641b6af68bc34548`.
- `proof.md`: `bb5027120e180827422ae366652256f5d002533fe6a49eefb6bf89d113c5ea9e`.
- `integral_link.py`: `cab67d35007506b2900ed19ffa5042d983af214e9566943ef88c48b77b195112`.
- `gap_oracle.g`: `7ef56ca21e264278798e86d87efca1d653a9c12242a7e2f7a244158374699be6`.

## Verdict

**PASS / INDEPENDENT-PASS-WITH-SCOPE** for the abstract complete branched
link-cover homology claim.

REVIEWED SCOPE: Every transitive seven-sheet pair `(a,b)` with both cycle
types `[3,2,1,1]`, support union seven, `c=ab` a 7-cycle, and relation
`c^3 a = b c^3` has trivial integral first homology after filling all lifts
of the meridian. The result holds for every `T(2,n)` exponent
`n=7+14m`, `m>=0`. The orbit-1806 witness is in this pair class.

FIRST BAD BRIDGE: none in that scope.

## Evidence

The convention is consistent throughout: products apply the left factor
first; the Python `compose(p,q)=q∘p` realizes that convention. The target
permutations restrict and relabel to the displayed `[3,2,1,1]` pair, and the
code verifies that this pair is in the canonical enumeration. In the
two-meridian presentation of `T(2,n)`, the relator is the equality of the
two alternating words of length `n`; for odd `n=2k+1` this is
`(ab)^k a = (ba)^k b = b(ab)^k`. Thus `c^k a=b c^k` is the correct relation
under the stated convention.

The pair reduction is exhaustive: simultaneous conjugation fixes `a` as
`(0 1 2)(3 4)`, and the script enumerates all 420 choices of `b` by choosing
its five-point support, its 3-cycle support, and cycle orientations. The
filters leave 36 pairs; each has a 7-cycle `c`, and hence is transitive. The
script checks that `k=3` is the unique relation residue for each pair.

The cellular presentation is correct for the requested branched cover. Its
connected one-skeleton has seven vertices and fourteen directed generator
edges, so `rank(d1)=6` and `rank ker(d1)=8`. The seven lifted relators close
because the pair satisfies the knot-group relation. Each `a`-cycle, including
both fixed sheets, contributes one actual meridian-power filling disc. The
edge boundary of every such closed relator or filling loop is zero; this is
uniform for every enumerated pair. The code directly checks `d1 D_7=0` for
the target witness.

For the target matrix, the exact Smith diagonal is `1^8,0^3`. For all 36
canonical pairs, the Python script obtains that same diagonal. Eight unit
invariants make `im(D_7)` primitive in `Z^14`; it has rank eight and lies in
the rank-eight kernel of `d1`. Since `ker(d1)` is itself saturated, the two
lattices are equal, giving `H_1=0` over `Z`. This use of Smith form is
stronger than a rational-rank or modular-rank calculation.

The all-exponent step is valid. Increasing `k` by seven appends an `(ab)^7`
block to one alternating side and a `(ba)^7` block to the other. Because
`ab` and `ba` are 7-cycles, each block traverses every `a`-edge and every
`b`-edge once, from any starting sheet. Their abelianized edge-count vectors
are both the sum of all fourteen edges, so they cancel in each lifted
relator column. The filling columns do not depend on `n`. Therefore
`D_(7+14m)=D_7` exactly for every `m>=0`, not only at sampled exponents.

Both supplied calculations passed when run from the repository root under
`timeout 120`:

- `python3 .../integral_link.py`: the 36-pair enumeration, unique residue,
  Smith diagonals, and sampled matrix identities passed. Its exact block
  argument supplies all exponents.
- `gap -q .../gap_oracle.g`: an independently constructed stabilizer
  presentation via Reidemeister--Schreier, with the actual `a`-cycle powers
  killed, returned trivial abelianization for all 36 pairs at `n=7,21,35`.
  GAP printed an unavailable-package-manager notice but exited successfully.

The earlier reviewed seven-sheet LAT result concerns two 5-cycle meridians
and finds noncyclic link homology. It does not apply to this `[3,2]` pair and
does not conflict with the zero-homology result here. The census consumer
correctly identifies orbit 1806 as a zero-defect survivor; this calculation
supplies an exact abstract link result beyond that parity check.

## Remaining scope

CONDITIONAL SUFFIX THAT SURVIVES: the abstract orbit-1806 local link has
trivial `H_1` for all admissible exponents. Its trivial discriminant group
passes the cyclicity and torsion-linking tests considered here.

NON-CLAIMS: no proof places this pair as a complete isolated cusp orbit on an
actual Keller normalizer; no census admission or completeness is proved;
there is no broader R7 or JC2 conclusion. The source-placement gap remains
exactly as stated in the candidate and current R7 reviews.

UNNECESSARY DEPENDENCIES: none for the stated computation. The GAP result is
an independent behavioral check of the finite chain calculation, while the
all-exponent conclusion comes from the explicit seven-block identity.

REOPENING CONDITION: reopen this local result if an exact pair satisfying
the stated hypotheses yields nontrivial `H_1`, if the presentation or
meridian filling is shown not to model the complete branched link cover, or
if the permutation convention or orbit-1806 restriction changes. A source
application requires its own frozen placement proof and review.
