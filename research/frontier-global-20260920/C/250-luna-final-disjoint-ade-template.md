# Final composition audit: disjoint-pair ADE template

Date: 2026-09-21.  Mode: independent proof-audit of the composed,
actual-pencil theorem.  No repository or Git state was changed.

## Verdict

**PASS, scoped to the noncoordinate disjoint-pair sector.**  There is no
first bad bridge after composing the reviewed packets below.  For two
disjoint irreducible affine curves with normalization `A^1`, the
noncoordinate common-pencil alternative supplies, for arbitrary `N>=1`,
actual transported node systems whose geometric intersection graph is one
connected

    A_(2N), or E6 (only when N=3), or E8 (only when N=4).

This is an unbased geometric configuration theorem.  It is not a marked
source-word, source-Euler, Keller, or unrestricted-JC2 conclusion.

## Frozen inputs

The following exact file hashes were checked; the review hashes are included
so that the composition does not silently consume a merely labelled PASS.

* `03-integral-vanishing-cycle-basis.md`: SHA-256
  `ceddf0440b67e2b50e873df39cf066ee52f6138359036619adc9076ad7232a1c`;
  C224 review SHA `fb9142beb7901c561722d4bb92441b6966e8c1122ca0e39b4824d77d4933821d`
  (frozen candidate commit `de310fe884986dcb74ab62e42901c88fd5359853`).
* `05-discriminant-regularity-and-full-monodromy.md`: SHA-256
  `7174bc1e687a2e5b6589afb6529a7ebdcfd1598ac07b0e54f315ea7c0a9b6417`;
  C234 review SHA `7dd1c905944a8e365ba77a10c5917402b505f8685242b98bcfae20f82774c61b`
  (frozen review commit `92a5a4d7f16a79f5d4b4382dce155a0fb4c65458`).
* `06-geometric-infinity-sign-and-template-components.md`: SHA-256
  `0d22c72531f8e98536ab2cf9946f27d73c8c661bade5b321e4cbdee374ad39c8`;
  repair `codex-spectral-restriction-clarification.md`: SHA-256
  `b3b5465b7f079226f38a6a9e6ffe7a64ee797319935f75d3df5e49b10d811a86`;
  fresh repair-review SHA `23a7d50f9463492816fc04885afb866630f70625693990292245572b1d85b6a4`.
* `07-opposite-twist-signs-force-connectedness.md`: SHA-256
  `c490bffb3094403c8d468e5ca37a1bc47d1c79c7314e42b2f7e8646296cd56a3`;
  signed-connectedness review SHA
  `126fea368f924d791e6c859dd7527786838a27fd28e9b3134c2dd98c76543e97`.
* `01-parity-spectral-template-theorem.md`: SHA-256
  `a1b4c80b83c4e19b8b473a2f6b17549196dff4c3b9721d5ebd1048d954ba8904`;
  C222 review SHA `1bccb6a6ceead8495586bdb959300789723a70f1091061983bcd407fcbd3b468`
  (frozen review commit `686d4f84e36af089cf7a2d71f748d5fbd4e95f26`).

The 06 clarification review was read as a fresh PASS of its two new bridges;
the signed-connectedness review was read at §§3--5 as requested.  I did not
use the framed-infinity-openbook packet or any alternate source route.

## Composition audit

1. **Actual pencil and page.**  For equations of the two curves, the 05
   common-pencil argument gives `H`, with the curves as distinct fibres.
   In the noncoordinate branch Assi's reviewed one-place theorem applies:
   every fibre is reduced, irreducible, and one-place at infinity; the two
   selected fibres have exactly `N=mu/2` ordinary nodes; there are no other
   finite critical values, and the discriminant/root bounds give actual
   regularity at infinity for every finite parameter.  Riemann--Hurwitz in
   05 gives a smooth regular fibre of genus `N` with one puncture, hence
   `b1=2N`.  The same end trivialization, taken relative to the fixed unique
   infinity section as required by C234, gives the actual puncture-preserving
   mapping-class identity

       phi = T_A T_B,

   for a positive large circle, with `A` and `B` the node systems transported
   along the chosen distinguished paths.

   This is the point where the coordinate alternative is excluded.  No
   source action or marked product is substituted for this actual target
   monodromy.

2. **Integral basis and parity.**  Apply 03 to the same paths and the two
   selected fibres.  Its Neumann--Norbury direct-summand theorem isolates the
   finite node-core groups even if infinity Milnor pieces are present; the
   rank equality `b1=2N=N+N` from 05 saturates their direct sum.  Thus the
   `2N` actual node classes form a `Z`-basis of `H1(F)`.  With the compact
   genus-`N`, one-boundary model, the algebraic block matrix `M` is unimodular
   and the geometric crossing matrix satisfies `C=M (mod 2)`.  Therefore
   `det(C)` is odd.  Curves in each colour are disjoint, and no A/B curve is
   common: a common isotopy class would give dependent basis classes.

   There is no circular use of 03 for the genus or for the full monodromy:
   05 establishes both before invoking the basis lemma.

3. **Infinity sign and geometric spectrum.**  The repaired 06 adapter is
   applicable to this actual pencil: the smooth projective generic fibre is
   geometrically connected, its unique geometric missing point is retained
   as a `K`-rational section, and finite parameters are regular at infinity.
   Semistable reduction at `t=infinity` then gives, for some `e>0`,

       phi^e = product T_gamma^(-m_gamma),  m_gamma>0,

   after discarding trivial/peripheral factors.  The positive/negative sign
   is geometric plumbing orientation and the `t` versus `1/t` inversion; it
   is not a homological assertion.

   The repaired restriction-before-capping step also applies.  Boundary
   circles of each saturated regular-neighborhood component are fixed by
   `phi`, and the twist-annulus winding argument forces any ambient
   multitwist support in an equality to be disjoint from them.  Restriction
   to the cut component followed by marked-disk capping has only the boundary
   twist kernel.  Hence the filled component sees a genuine multitwist, so
   Leininger's two-multitwist construction rules out geometric radius `>2`.
   This is the required bound on the actual nonnegative crossing matrix, not
   a finite-order homology shortcut.

4. **Component templates.**  The C222 all-size graph theorem now applies to
   the actual `C`: odd determinant and componentwise spectral radius at most
   two force every component to be an even path, `E6`, or `E8`; all are trees
   with radius strictly below two.  No degree cutoff or finite enumeration is
   used.

5. **Connectedness.**  Let the components have `2n_j` vertices.  The
   reviewed §§3--5 of 07 show that each saturated component neighborhood has
   genus `n_j` and exactly one boundary circle.  If there were `k>=2`, every
   such boundary would be essential, nonperipheral, and pairwise distinct on
   the once-punctured page.  Capping one component and using its radius `<2`
   gives a periodic mapping class; the boundary-twist kernel and
   right-veering sign argument strengthen this to a strictly positive power
   of its boundary twist.  A common power of `phi` is consequently a
   nonempty positive multitwist on these boundaries.  The negative multitwist
   power supplied by 06 cannot equal it: twist-annulus winding first forces
   the two supports to be disjoint (up to equal classes), and independence of
   twists on a multicurve then forbids positive coefficients equalling
   negative coefficients.  Hence `k=1`, and the one component fills the
   once-punctured page.

The same distinguished paths can be used throughout; changing their common
base convention only conjugates the entire identity and does not alter the
unbased geometric graph.  All conclusions therefore concern one actual
pair of transported systems, not separately chosen algebraic diagrams.

## Minimal scope and nonclaims

The exact input is: two disjoint irreducible affine plane curves over `C`,
each normalized by `A^1`, and the noncoordinate branch of the common-pencil
lemma. `N` is arbitrary and positive. The output is the single connected
`A_(2N)`/`E6`/`E8` geometric configuration described above.

This does not claim a based source presentation, leaf conjugations, joint
generation, a source-Euler identity, a Keller exclusion, coverage of the
coordinate branch, reducible/non-graph sectors, or the full JC2 theorem.
The reviewed packets do not assume a marked product hypothesis. The only
external mathematical inputs are those already scoped and independently
reviewed in C222, C224, C234, and the fresh 06-repair and 07 reviews.

**First gap:** none in this composed scope. Reopen if the actual-pencil
interface ceases to provide geometric generic connectedness with the retained
infinity section, if the 05 end trivialization is not puncture-relative, or
if the negative-power equality is only homological rather than an equality in
the once-punctured mapping class group. Those are explicit intake conditions,
not silently inferred source-marking assumptions here.
