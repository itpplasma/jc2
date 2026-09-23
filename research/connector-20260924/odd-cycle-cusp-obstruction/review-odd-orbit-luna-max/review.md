# Fresh independent review: odd-orbit parity theorem OP

## Frozen inputs

- Candidate revision: `c06d057479c057fd847a3770c7922686cf091c10`.
- Candidate: `odd-orbit-parity.md`, SHA-256
  `38ea50b4a369ef68769867c83921ea6144810b2505cea8ffd7f6b38909407bd3`.
- Checker: `odd_orbit_check.py`, SHA-256
  `83e03cd4622fe04b75b1fab6aecb484730bec19f0b1d3a9943602db94cdd954d`.
- Recorded verification: `odd-orbit-verification.json`, SHA-256
  `1f5dce576d3be3d77b7d58329b6bbad98a7ccdbc534e8306d635a50c64b93a98`.
- Background and controls read: `proof.md` (Theorem F),
  `central-extension.md`, the reviewed componentwise MLAT and Theorem-A
  inputs, and `docs/control-normalization.md`.

## Verdict

**VERDICT: INDEPENDENT-PASS-WITH-SCOPE.**

**REVIEWED SCOPE:** For odd `n>=3` and odd `N`, every transitive permutation
action of
`G_n=<a,b | (ab)^k a=b(ab)^k>`, `k=(n-1)/2`, has, after the actual
meridian-power fillings, the formula

    dim_F2 H1(M;F2) = z(x0)+1-z(a0)-z(c0) = 2g+r-1,

where the subscript-zero permutations act on the central `h`-blocks,
`h=c^n=x^2`, `r=|Fix(x0)|`, and `g` is the filled Seifert-base genus.
The consequence `g=0,r=1` is valid when the action is the actual connected
sheet orbit over a full local branch divisor consisting of this one cusp in
an actual plane Keller normalizer. The result does not admit arbitrary R7
passports to that contract.

**FIRST BAD BRIDGE:** none found.

## Independent reconstruction

1. From `x=c^k a=b c^k`, one gets `a=c^{-k}x` and
   `x^2=c^{2k+1}=c^n=h`. The common value is central in the equivalent
   presentation `<x,c | x^2=c^n>`. If a power of the central permutation
   `h` fixes one sheet, centrality and transitivity make it fix every sheet.
   Thus all `h`-orbits have one length `d`, the order of `h`, with
   `N=dN0`; both `d` and `N0` are odd. The quotient action on the blocks is
   still transitive, `x0^2=1`, `c0^n=1`, and
   `a0=c0^{-k}x0`.

2. Quotienting the Seifert exterior by the lifted regular fibre gives the
   connected degree-`N0` cover of the orbifold disk with cone orders `2,n`.
   Remove the two cone disks. Its Euler characteristic is `-N0`; restoring
   one disk for each cycle over the cone generators gives

       chi(B_ext) = z(x0)+z(c0)-N0.

   Since `gcd(k,n)=1`, `c0^{-k}` has the same cycle count as `c0`. The outer
   boundary cycles are exactly those of `a0`, so capping them gives

       2-2g-z(a0) = z(x0)+z(c0)-N0.                 (1)

   An involution on odd `N0` letters has
   `r=2z(x0)-N0` fixed letters, with `r` odd and positive. This establishes
   the base formula without assuming a regular or Galois cover.

3. The cone lifts have multiplicities `2` over fixed `x0` blocks and `1`
   over `x0` transpositions. A cycle of `c0` of length `ell` has multiplicity
   `n/ell`, which is odd. For an outer boundary orbit of `<a,h>`, let `L` be
   the common length of the `a`-cycles and `t` the number of those cycles.
   Commutativity makes `h` act on them in one orbit, so `t|d` and the
   boundary-cover degree is `Lt`. In the target peripheral lattice
   `P=<a,h>`, the meridian and regular-fibre slopes are the primitive pair
   `(a,h)`. In the source boundary subgroup `K`, the actual lifted meridian
   is the primitive curve `a^L`, while the primitive lifted fibre is `h^d`.
   Therefore their geometric intersection is

       |det((L,0),(0,d))|/[P:K] = Ld/(Lt) = d/t.       (2)

   This is an odd multiplicity. It also covers fixed-sheet cycles (`L=1`);
   no cap is replaced by a freely chosen slope. The filled total space has
   exactly the `r` order-two fibres above `x0` fixed blocks, with every other
   fibre multiplicity odd.

4. In the standard orientable Seifert presentation, write the primitive
   source fibre as `phi=h^d` (the packet's `h` in the homology relations is
   this source-fibre generator). The relations are

       alpha_i q_i + beta_i phi = 0,
       sum_i q_i + b phi = 0,

   plus `2g` surface generators. At an order-two fibre `beta_i` is odd,
   hence mod two `phi` vanishes. Every odd `alpha_i` then kills its `q_i`;
   the `r` order-two generators have only their one sum relation. Since `d`
   is odd, replacing `phi=h^d` by the corresponding mod-two fibre class is
   harmless.
   Thus `dim_F2 H1=2g+r-1`. Substituting (1) and
   `r=2z(x0)-N0` gives `z(x0)+1-z(a0)-z(c0)`. Since `g>=0` and `r` is
   positive odd, this is a nonnegative even integer and is zero exactly when
   `g=0,r=1`.

5. The reviewed MLAT input applies to the actual normalizer: its integral
   closure is a normal irreducible affine surface containing the original
   plane densely, and the reviewed Theorem A supplies pairwise disjoint
   missing curves. Theorem A gives rational-homology-sphere local links;
   MLAT identifies finite local link homology with a cyclic discriminant.
   Hence an actual one-cusp connected local orbit has mod-two H1 dimension
   at most one. The formula makes any positive value at least two, so it is
   excluded. The source adapter is conditional exactly as stated: extra
   active local branches, a disconnected orbit, or a merely abstract
   neighbourhood would not justify this conclusion.

## Checks and hostile controls

The frozen checker was replayed with
`timeout 120 python3 odd_orbit_check.py --output /tmp/odd-orbit-review-verification.json`;
it exited zero and reported all 22,103 cellular comparisons agreeing with
the cycle-count formula. I also independently implemented the permutation
quotient, lifted relator, actual `a`-cycle fillings, and binary rank, and
exhausted all labelled actions for `N=3,5`, `n=3,5,7,9`. The counts and
formula values were `(8,{0:6,2:2})`, `(2,{0:2})`, `(2,{0:2})`,
`(8,{0:6,2:2})` for `N=3`, and `(144,{0:144})`, `(624,{0:240,2:360,4:24})`,
`(24,{0:24})`, `(144,{0:144})` for `N=5`.

The nine-sheet central-order-three, product-(3,3,3), and five-sheet cyclic
controls all have zero parity defect, as they should; the theorem does not
overclaim their nonexistence. The three-dimensional smooth finite-free
normalization control has no curve-generated unimodular middle-dimensional
lattice, so MLAT and the source consequence are not dimension-free claims.

## Conditional suffix that survives

The abstract formula is all-degree at the stated odd scope. Zero defect is
only survival of this mod-two test: odd-primary torsion, even local orbits,
additional branch components, arbitrary R7 source admission, and global
Keller compatibility remain open. No inverse identities or JC2 conclusion
follows.

## Unnecessary dependencies and non-claims

Theorem F and the central-extension packet are useful background but are not
needed for the arbitrary-orbit derivation; no full-product or single-cycle
assumption enters. The finite checker and Smith examples are corroboration,
not the proof. No finite degree or exponent census is being promoted.

## REOPENING CONDITION

Reopen only on a concrete failure of the standard primitive peripheral
identification `(a,h)`, the assertion that actual filling uses `a^L`, the
primitivity of `h^d`, the base boundary cycle count, or the one-cusp source
adapter. In particular, an additional active local branch or a different
filling slope would change the reviewed scope.
