# Sole-active trigonal source: the multi-prime cusp budget

24 September 2026. **AUTHOR-PROOF; independent review required.**
Frozen base: `f0e267b64388be03f8f80da2a9e8ca9b8738d035`.
This packet changes no authoritative status and uses no finite census as a
proof input. `freeze.json` records the proof hash and exact addition digest.

## 1. Exact carrier and statement

Let `F:X=A2_C -> A2_C` be a noninvertible plane Keller pair of generic
degree `mu`, and let `pi:Y->A2_C` be its full finite normalizer with its
marked dense original source `X`. Assume the ramified target support has
exactly one irreducible component `W`, and, in one polynomial target
coordinate `x`, the finite map `x:W^nu=A1->A1` has degree three. This is the
reviewed sole-active `r=3` carrier of CB; inactive omitted components are
allowed. Let `u` count the index-one missing primes included in the
saturated etale open, exactly as in CB and the saturated-support theorem.

For a generic meridian `sigma` of `W`, put `s=|supp(sigma)|`, let `c` be its
number of nontrivial cycles, and let `d` be the number of distinct
nontrivial cycle lengths. Let `H` be the number of distinct ramified
missing primes over `W`; their indices and residue degrees are
`(e_j,f_j)`, with `e_j>1`. Generic divisorial monodromy gives

    s = sum_j e_j*f_j,     c = sum_j f_j,     1 <= d <= H <= c.

Then

    mu <= 3s - 2c - 2H + 1 - u
       <= 3s - 2c - 2d + 1 - u.                         (MP)

A separate normalization-degree refinement gives the stronger bound

    mu <= 3s - 3c - H + 1 - u.                         (RH)

Together with the reviewed meridian bound `2s<=mu`, these imply
`s>=2c+2H-1+u` and, respectively, `s>=3c+H-1+u`.
The proof below establishes MP without using the refinement in section 4.

## 2. Reviewed inputs and the number of cusp orbits

CB section 2, with its independent Opus review, supplies two distinct
unibranch `(2,n_+)`, `(2,n_-)` cusps, with odd exponents, at distinct
normalization parameters of `W`. At either cusp choose its own adapted
geometric basis `(a,b,g)` of the nearby three-punctured line. The pair
`a,b` generates the full local cusp-group image; `<a,b,g>` is transitive
on the `mu` sheets, and all three permutations have the type of `sigma`.
The two cusps need not be adjacent pairs in a single simultaneous triple.

Write `U_i=|supp(a_i) union supp(b_i)|` and `k_i` for the number of
nontrivial `<a_i,b_i>`-orbits. CB and saturated support give, unchanged,

    Delta_i = U_i-s,
    sum_(all finite singular values) Delta = mu-1-u-s,
    Delta >= 0.                                         (B)

Theorem A applies to the actual integral normalizer with dense `X`: the
missing curves are pairwise disjoint, analytically unibranch, and have
normalization `A1`. Finiteness and normality identify local monodromy
orbits with points of `Y` above the cusp, as in the reviewed 1806 proof.
At a ramified missing point there is one missing analytic branch, with
one index `e>1`. A cusp meridian on that orbit has cycle lengths in
`{1,e}`. Several cycles of length `e`, and retained fixed sheets, are
allowed. Consequently `k_i>=d`: cycles of two different nontrivial
lengths in `a_i` cannot belong to the same orbit. This proves the
cycle-length version without assuming that a cusp has a unique prime.

In fact `k_i>=H`. For every ramified prime `M_j`, the induced map
`M_j^nu=A1 -> W^nu=A1` is finite and dominant of degree `f_j`, hence
surjective. It has a point over each cusp parameter even when `f_j>1`.
Analytic unibranchness identifies distinct normalization points with
distinct points of `M_j`; disjoint primes give distinct points of `Y`.
Each such point has a nontrivial local orbit, since its branch has
`e_j>1`. Thus each of the `H` primes contributes at least one orbit at
each cusp. Index-one omissions do not contribute to this lower bound.

## 3. Orbit merging and MP

Every point outside the union support of `a_i,b_i` is fixed by both.
Every orbit meeting that support is nontrivial. Their total number of
orbits is therefore exactly `mu-U_i+k_i`. A permutation of type `sigma`
is a product of `s-c` transpositions. Adding the third generator `g_i`
can merge at most `s-c` existing orbits. Transitivity forces

    mu-U_i+k_i-1 <= s-c,
    U_i >= mu-s+c+k_i-1.                               (O)

By (B), summing (O) at the two cusps yields

    mu-1-u-s >= U_+ + U_- - 2s
                 >= 2mu-4s+2c+k_+ + k_- - 2,
    mu <= 3s-2c-(k_+ + k_-)+1-u.                       (K)

Now `k_+ + k_- >= 2H >= 2d` proves MP. This counts all local orbits,
including the singleton orbits, before using the third generator; it
does not treat the support union as one transitive local orbit.

## 4. Separate residue-degree refinement

For prime `M_j`, the finite map between the two affine normalizations is
a polynomial of degree `f_j`. Its total finite ramification is `f_j-1`.
For two distinct target parameters, if their fibre cardinalities are
`N_(j,+), N_(j,-)`, then

    (f_j-N_(j,+)) + (f_j-N_(j,-)) <= f_j-1,
    N_(j,+) + N_(j,-) >= f_j+1.

The orbit-point and unibranch arguments in section 2 give
`k_+ + k_- >= sum_j (N_(j,+)+N_(j,-)) >= c+H`.
Substitute this into (K) to obtain RH. No assumption `f_j=1` is made.

## 5. Census-free consequences and the frozen controls

For type `[3,2]`, `(s,c,d,H)=(5,2,2,2)`: MP gives `mu<=8-u`, while
MG gives `mu>=10`. For `[4,2]` it gives `mu<=11-u` and `mu>=12`.
Both types are impossible at every degree on this exact source carrier.
This supersedes the need to examine their individual frozen Hurwitz
orbits. It does not assert that the abstract permutation triples fail.

For `[4,3]`, `(s,c,H)=(7,2,2)` gives `mu=14,u=0`. Equality in the proof
forces `k_+=k_-=2`, `U_+=U_-=10`, `Delta_+=Delta_-=3`, and zero excess
at every other singular value. Each cusp has one homogeneous index-four
orbit and one homogeneous index-three orbit. The frozen `h_14_3_4-3`
orbit 2039099 has budget codes with `10+10`; they are not excluded by
this inequality. Codes involving `9` cannot be actual cusp assignments.

For `[3,3]`, `s=6,c=2`. RH gives `mu<=13-H-u<=12`, excluding `mu=13`
without a census. At `mu=12`, it forces `H=1,f_1=2,u=0`,
`k_++k_-=3`, `U_++U_-=17`, and all finite ramification of that degree-two
normalization map above one of the cusps. Two residue-one primes fail MP.
The remaining one-prime case is not excluded here.

Checks against previous controls: the `[3]`, `mu=6` A6 datum has
`s=3,c=H=1,u=0` and satisfies both bounds with equality, as required.
The abstract 1806 link still has integral `H1=0`; its mixed local orbit
fails the actual-source homogeneity input. The frozen `[4,2]` rows at
`mu=12,13` satisfy the older CB tests but not MP. No census completeness
claim or new computation is used. For the fold-cusp control, MG fails;
for `C* x C` sources, (B)'s saturated Euler value fails. The 3D control
has neither CB's three-strand plane-line basis nor Theorem A's plane
boundary-curve argument. These are the dimension-two inputs.

## 6. Source pins and boundary

All references below mean their revisions at the frozen base.
- `research/coord-20260922/bm2-r7v-sole-active-r3-mu7/proof.md`, section 2,
  and `review-opus/review.md`: CB, MG and the source-adapted basis.
- `research/connector-20260923/multi-active-saturation/proof.md`, sections
  1-2, and `review-luna/review.md`: the saturated open, `u`, and (B).
- `research/coord-20260922/genus-drop-attack/proof.md`, Theorem A, and
  `review-theoremA-sonnet/review.md`: missing curves and normalizations.
- `research/coord-20260922/bp1-r7-1806-prime-homogeneity/result.md` and
  `review-luna-max/review.md`: the rederived local orbit-point and
  homogeneous-index arguments, reused without its finite census suffix.
- `docs/control-normalization.md`: the required three-dimensional test.

The first remaining boundary is a source with higher projection degree,
several active components, or a sole-active profile satisfying these
necessary bounds. The `[4,3]` equality case is explicitly retained.
No general R7 or unrestricted JC2 conclusion is claimed.
