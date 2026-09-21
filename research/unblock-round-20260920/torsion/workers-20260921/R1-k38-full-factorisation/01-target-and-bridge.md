# R1-k38-full-factorisation: target and first unsupported bridge

Worker: Fable/Claude (Opus), 2026-09-21. Shared checkout `main` at HEAD
`7c0e54c004d9383bfd48d86de298002da2fb5faa` (read at start; no git
operations by this worker). JC2 is OPEN; nothing here is a JC2 statement.

## EXACT TARGET

Let `C` be the rigid `(3,8)` `A_2 + A_8` member in its normalized
coordinates (R1-no-fixed-sheet 4.1, blob `ac1f4a9a`):

    p = 4t^3 - 3t,   q = 16t^8 - 32t^7 + 8t^5 + 14t^4 - 8t^2 + t,
    F(x,y) = Res_t(p - x, q - y)  (degree 8, irreducible, monic of degree 3 in y),

with profile `A_8` (t = 1/2), `A_2` (t = -1/2), two conjugate nodes
(certified by `k38_profile.sage`, independently replayed by Luna
`51b82ecf`), no fold (`gcd(p', q') = p'` up to scalar).

Theorem to establish (one exact instance, computational input to a
reviewed consumer): for `G = pi_1(A^2 \ C, far)` presented by the FULL
affine Zariski--van Kampen relator set of the `x`-projection (`x = p`,
fibre variable `y = q`, `B_3`, one relator `g_j^{-1}(g_j . beta_i)` per
fibre generator `j` per critical value `i`), with base sheet `j0 = 3`
lying in both bad clusters, the two tube-whiskered bad local groups in
the form certified by the fresh tube-model review
(`review-fable-tube-model-20260921.md`, claims (a),(c),(d); formula (1.1)
of R1-nofold 02-result.md section 1),

    K_{A_8} = c v^{-1} X_{A_8} v c^{-1},   K_{A_2} = c v'^{-1} X_{A_2} v' c'^{-1},
    c = c' = 1 (trivial base loops, j0 in both clusters),

generate `G` (coset index 1). Hence for EVERY transitive action `rho` of
degree `mu > 1` the joint image is transitive and `Fix rho(K_{A_8}) ∩ Fix
rho(K_{A_2}) = ∅`, contradicting C/284 Theorem 4.1 (independently reviewed
at C/285) for a common normal tube. The literal curve is then excluded as
the complete irreducible nonproper divisor of a Keller map with `mu > 1`,
in every degree.

Quantifiers: one curve (all `mu`, all Keller sources with this complete
nonproper divisor); the claim concerns the COMPLETE nonproper divisor
(irreducible, so the component is the divisor). Frame: ZvK far basing in
the base fibre `L_{x0}`, geometric basis chosen by Sage's
`braid_monodromy` (any geometric basis is admitted by review scope (a)),
tube paths = lifts of `lambda . delta_t^{std}` with `lambda` trivial.
Consumer: C/284--285 through the reviewed identification (1.1)/(5.2).
Statement that becomes unnecessary: R1-no-fixed-sheet Instance (II) in
its FAILED form (words from the pieces-relator adapter, unreviewed
identification); torsion/47 residual 1's `(3,8)` template entry.

## FIRST UNSUPPORTED BRIDGE (before this packet)

Luna `51b82ecf` (blob `acd82cf0`) FAIL-WITH-SCOPE: "the identification of
the normalized `(3,8)` chain words with actual same-normal-tube local
groups, together with the unreviewed local-relator/pure-braid adapter
used to construct its presentation". The fresh tube-model review then
covered the first half PROVIDED the words are `c v^{-1} X_t v c^{-1}`
from a FULL braid factorisation with the FULL relator set (or a set with
the same normal closure), `j0` in every bad cluster. So the exact
remaining bridge is:

  (B1) the presentation `K38n_data.g` (blob `dc2d85ff`, 4 Puiseux-form
       relators from `bm_k38_direct.sage`) has the same normal closure as
       the full ZvK relator set of the same braid factorisation, and
  (B2) the words `[3], [-2,-3,-2,1,2,3,2], [2], [3]` are literally
       `v_{j0}^{-1} X_t v_{j0}` for the local factors `X_t = F(D_t) .
       gamma_t^{-1}` of the full factorisation `beta_t = gamma_t alpha_t
       gamma_t^{-1}` (Sage `conjugate_positive_form`), with `j0 = 3` in
       both clusters.

Everything downstream of (B1)+(B2) is reviewed (tube model (a),(c),(d);
C/284--285). The author of R1-no-fixed-sheet could not compute the full
relator set because Sage's `FreeGroup` Artin action on the `s^9` braid
did not terminate; the pieces were computed from `gamma^{-1}` only.

## Contract

    CLAIM: (B1) and (B2) above, exactly, plus the index-1 certificate re-run on the full presentation.
    SOURCE: the polynomial pair (p, q) above over QQ; x-projection; Sage 10.9 / sirocco braid monodromy
            (same library as every R1 packet: not an independent braid-monodromy validation).
    INPUTS: established: C/284-285 (reviewed), tube model (1.1)/(5.2) (fresh review PASS-WITH-SCOPE);
            author-level: none consumed; open: nothing beyond (B1),(B2).
    DELTA: full relator set + cocycles computed with an independent Artin implementation (artin.py);
           exact free-group certificates of normal-closure equality; words rederived; index 1 rerun;
           y-projection cross-check; c295 positive control; fold-curve and mutation controls.
    FIRST GAP: (B1).
    CONTROLS: c295 (must reproduce the reviewer's frozen fields and index 1); R295 (fold curve, bad-only
              fibre group of infinite index); far-based / single-group / wrong-frame mutations.
    OUTPUT: 02-result.md + data/K38n_data.g + data/K38n_cert.json + logs; consumer C/284-285 via (1.1).
    CHECK: reduction-verified certificates; GAP coset enumeration with explicit limits; low-index profiles.

## Falsification phase (run before proof-writing)

1. Could the full relator set differ in normal closure from the pieces
   set? Tested by computing both and certifying each relator of one set as
   an explicit product of conjugates of the other (section 2 of
   02-result.md); no discrepancy on K38n, c295, R295, K38y.
2. Could the frozen pieces `X, S, v` of `K38n_data.g` differ from those
   of the full factorisation? Compared field-for-field: identical.
3. Could Sage's `conjugate_positive_form` fail `beta = gamma alpha
   gamma^{-1}` for the `s^9` braid? Checked exactly in `B_3`: true for all
   four braids (and all braids of the controls).
4. Could `j0 = 3` fail to lie in both bad clusters, forcing nontrivial
   base loops? Clusters `[2,3]` and `[3,1]`: no. Sheets 1 and 2 do fail
   (each misses one cluster) and were run through the reviewed 5.2 chain
   construction with nontrivial base loops instead.
5. Could the index-1 result be an artefact of the basing? Far-based
   mutation (v dropped), single local groups, and a wrong-frame
   conjugation all give proper subgroups certified by intransitive finite
   actions (section 5).
