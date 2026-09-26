# Row 8c / R7 end-at-infinity check for Theorem SP: (a)-(c) are NOT forced either way; (d) S4 gets a new SP exclusion, S3 does not

- CLAIM: for the four open configurations named in FA/12 s.3/s.5 attack 1, decide whether their ramified
  components have separated or shared ends at infinity in the target P^2, so Theorem SP (bb4-cex-realize-survivors)
  can be checked or ruled out. RESULT: (a) (N)/(1,9) leaf and (b) j=2 leaf and (c) nodal o=3 attachment are
  NOT forced to either pattern by the existing row-8c identity systems (I1'/(E1'), NQ, Q27, (S)/(K), the o=3
  linking transfer): every one of these derivations is blind to the point at infinity (degrees, intersection
  numbers, local germ data only), so a leaf may split into a separated-end sub-case (closed by SP where realised)
  and a shared-end sub-case (still open, no product theorem). (d) S3 has both ends at [0:1:0] (SHARED, computed
  two independent ways): SP does not apply; S4 has ends [1:0:0] and [0:1:0] (SEPARATED, computed two independent
  ways): SP applies directly and gives a NEW exclusion of S4 as Keller branch data.
- STATUS: (d) EXACT-COMPUTATION-SCOPED (two independent symbolic methods, both confirming the FA/12 coordinator
  reading), SP-application AUTHOR-PROOF (hypothesis check only, reusing bb4's reviewed Theorem SP); (a)-(c) a
  negative/no-forcing finding, AUTHOR-PROOF-level reading of the cited files, not a computation. No new review.
- BASE: 3a5be80d (only this directory written).
- CELL: FA/12 s.5 attack 1 (row 8c a-c) and R7(i) (S3, S4 of bb3-r7-cex-search-finish).
- MECHANISM: for (d), parametrize each component, take t->infinity, and read the leading homogeneous point
  two ways (leading-coefficient limit of [x(t):y(t):1], and factoring the homogenized implicit curve at Z=0);
  for (a)-(c), trace which quantities each cited identity actually constrains and check that "point at infinity
  of C_i" never appears as a variable or output.
- DEPENDS-ON: Theorem SP (bb4-cex-realize-survivors, AUTHOR-PROOF unreviewed + review-opus IPWS on Lemma U');
  w11r2-row8c-source-bezout-size (I1')/(E1'); bb4-r8c-two-level-u (S)/(K); bb3-r7-cex-search-finish parts a-c.
- CONTROLS (four listed in the task, each with the line where it fails for THIS check, not for SP itself):
  punctured-plane C*xC pairs: no line at infinity in the usual sense (chi=0 target, SP control already fails at
  its own s.3 step 4); not a row-8c/R7 configuration, excluded from this table by type. Danielewski A^2->Y_(l+1):
  target is not A^2, so "point on the line at infinity of the target P^2" is not defined; excluded by type
  (matches SP's own CONTROLS line: s.3 step 2 fails). Fold cusp W=(z^3+wz,w): one ramified component only, so
  the two-component end-comparison is vacuous (SP hypothesis void by component count, not by an end computation).
  Briancon: no mate, no D, vacuous for the same reason. 3D control (docs/control-normalization.md): D is not a
  plane curve pair (branch locus is a surface in C^3), so "line at infinity of P^2" does not apply; excluded by
  type, matching SP's own line "no product theorem for plane curves, step 2 fails". RK maps: source is not C^2,
  Theorem A fails, so disjoint-missing-curve bookkeeping needed for either verdict is unavailable; excluded by
  type (matches SP CONTROLS). None of the six controls is itself a row-8c/R7 leaf, so none gets an end verdict
  here; they are listed to show why the (a)-(d) machinery (parametrize, take t->infinity) does not transfer to
  them, consistent with SP's own control table.
- FIRST GAP: (a)-(c) need an actual realised source (explicit F, or at minimum explicit target curves C_1, C_2
  with fixed embeddings) before "separated vs shared" is even a well-posed question; the cited identity systems
  only pin degrees, intersection counts and local (germ-at-a-point) data, never absolute position in P^2. The
  w11r2 check_D.py example (below) shows separated ends are at least CONSISTENT with the (N)/(1,9) numerics; it
  does not show they are forced, and no computation here shows shared ends are inconsistent either.

## 1. Method

Two independent, cross-checked ways to find the point at infinity of a rational-parametrized affine plane
curve C: (x(t), y(t)), degrees (d_x, d_y), d = max(d_x, d_y):

- **Method 1 (parametric limit).** [X:Y:Z] = [x(t):y(t):1]; divide by t^d and let t -> infinity. Only the
  top-degree coefficients of x, y survive; the point is [c_x : c_y : 0] with c_x, c_y the leading coefficients
  (0 if that coordinate's degree is < d).
- **Method 2 (implicit homogenization).** Compute the implicit curve f(x,y) = Res_t(x - x(t), y - y(t)) (sympy
  `resultant`), homogenize to degree d = deg f, set Z = 0, and factor. The surviving monomial (all root
  multiplicity at one point) gives the same point at infinity as an independent check that does not go through
  the parametrization's leading terms directly.

Script: `ends_check.py` (Method 1), `ends_check2.py` (Method 2); both `timeout 120`, both ran to completion in
under 2s. Full output kept in `ends_check.log`, `ends_check2.log`.

## 2. Table (checkpoint)

| leaf | components | end (Method 1) | end (Method 2) | verdict | SP applicable? |
|---|---|---|---|---|---|
| (a) (N)/(1,9), mu=27 survivor (w11r2 realizer) | C1: (t^2+1,t^3-t); C2: (u^3+2,u^2+3) | [0:1:0]; [1:0:0] | (not rerun; check_D.py already verifies this pair independently at the affine level) | SEPARATED for this one realizer | yes, for this realizer -- but see s.3: not forced for the leaf |
| (a) (N)/(1,9), mu>54 / general leaf | abstract (o,k,c) datum, no fixed embedding | n/a | n/a | NOT DETERMINED | undecided; identities don't constrain it |
| (b) j=2 leaf patterns | abstract Seifert datum (V~_1, Q~, W_k) | n/a | n/a | NOT DETERMINED | undecided |
| (c) nodal o=3 attachment | abstract peripheral-action datum | n/a | n/a | NOT DETERMINED | undecided |
| (d) S3 = {(t^2,t^3+t), (t^2+t,t^3)} | A: (t^2,t^3+t); B: (t^2+t,t^3) | [0:1:0]; [0:1:0] | [0:1:0] (X^3 factor); [0:1:0] (X^3 factor) | SHARED | no |
| (d) S4 = {(t^3-t,t^2), (t^2,t^4-t^2)} | A: (t^3-t,t^2); B: (t^2,t^4-t^2) | [1:0:0]; [0:1:0] | [1:0:0] (Y^3 factor); [0:1:0] (X^4 factor) | SEPARATED | yes -- new exclusion (s.4) |

## 3. Why (a), (b), (c) are not decided by existing data

Every quantity appearing in the cited derivations is either a **degree** (d_1, d_2, mu, e_j, o, k, c), an
**intersection/linking number** (L = C_1.C_2, delta, i_p, lk(K_1,K_2)), or a **local germ invariant** (a_q,
n_p, the Seifert data of the link of a missing curve). None of these is a coordinate or an invariant of the
embedding of C_i in P^2 beyond its degree; in particular none of them can distinguish "C_1, C_2 pass through
the same point of L_inf" from "C_1, C_2 pass through different points of L_inf" at fixed degrees and fixed
local data. w11r2's own (I1') step (a) states its Bezout count "with every point affine (R large)" as an
explicit HYPOTHESIS (this is literally the separated-ends condition, since two projective curves meeting at a
point of L_inf contribute to Bezout there); it is not derived from anything earlier in the file. The
`check_D.py` realizer in that directory (C1 = (t^2+1,t^3-t), end [0:1:0]; C2 = (u^3+2,u^2+3), end [1:0:0],
confirmed above) exhibits ONE toy pair (degrees (2,3), not the leaf's real (24,9)) consistent with that
hypothesis, i.e. it shows separated ends are geometrically realisable at the leaf's numerology, not that they
are forced. bb4-r8c-two-level-u's (S)/(K) machinery similarly works entirely inside the source link of the
missing curves (Seifert data on the boundary S^3 of the source at infinity: V~_1, Q~, T~'_k) and never refers
to the target embedding of C_1 vs C_2 in P^2 at all -- a target line-at-infinity question cannot be read off
it directly. The nodal o=3 attachment (c) is the same kind of purely local (peripheral-action) statement.
Conclusion: SP cannot close (a)-(c) as stated; each leaf genuinely splits into a separated-end sub-case
(closable by SP once/if realised) and a shared-end sub-case (open, needs the shared-end product theorem of
FA/12 attack 1's other half). This matches, and sharpens with an explicit reason, FA/12 s.6's own "unchecked"
flag: the reason it is unchecked is that the invariants computed so far cannot decide it, not merely that no
one looked.

## 4. S4 exclusion via SP (new)

S4 = {(t^3-t,t^2), (t^2,t^4-t^2)} has ends [1:0:0] (component A) and [0:1:0] (component B): DISTINCT, hence
separated. Theorem SP's hypotheses are: F Keller, Y its normalisation, Z = Y-X disjoint A1 missing curves
(Theorem A, holds for any actual Keller map, not instance-specific), ramified part of D = C_1 u C_2 (S4 is
exactly the two-component candidate branch locus under test in bb3-r7-cex-search-finish, i.e. this is the
hypothesis being tested, not something to verify about S4 itself), and separated ends (verified above, two
methods). All hypotheses are met. SP therefore excludes S4 outright as the ramified part of any Keller map's
branch divisor, with NO further condition on i_p, tangencies, singularities of the S4 components, Y, or the
number of missing curves -- stronger than the mu<=8 ECS abelian-rho result already on file for S4's sibling S3
(bb3-r7-cex-search-finish part c never even reached S4; "time budget" was the stated reason). This closes S4
for ALL mu, by a mechanism independent of the sirocco/GAP computation used for S3. S3 itself is NOT covered:
its ends are both [0:1:0] (shared), so SP's separated-ends hypothesis fails and the existing abelian-rho result
(ECS, mu<=8 only) remains the only evidence on S3.

## 5. Non-claims

No graph/PLAN/registry change made here (coordinator integrates). (a)-(c): a no-forcing finding, not a proof
that shared ends actually occur for any of them -- an actual realised source curve pair could still turn out
separated for one or all three, closing them; this session did not attempt to construct or rule out such
realizations beyond the existing toy example. (d): the S4 exclusion is a direct, unreviewed application of an
already-IPWS theorem to a hypothesis check that is itself elementary (a leading-term computation); it still
needs the fresh Luna review FA/12's split rule calls for before promotion. Row 8c, R7, JC2 remain OPEN.
