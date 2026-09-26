# Independent target-group audit

**VERDICT: PASS** (the stated target-group scope only).

I verified the v2 freeze, candidate/result digests, review-input patch digest,
and all listed mathematical-input hashes. Both included scripts reproduce
PASS. The geometric conclusions below were also checked independently;
the scripts are supporting checks, not the proof.

## Audit

- **Paths and lassos.** The corrected `alpha_-` reaches the right edge of the
  `h_-` disk and follows its upper semicircle to the left basepoint. The
  half-circle, positive left-based circle, and reversed half-circle have net
  winding `+1`; the stem avoids all four exceptional values. The real stems
  and stated upper detours for `alpha_c`, `alpha_0`, and `alpha_n` avoid the
  deleted centers. The radius-`1/1024` disks are disjoint. After forgetting
  `Gamma_3`, the `alpha_0` detour is contractible because `h_c` is then an
  ordinary value, so its old pencil lasso class is retained. The `alpha_-`
  loop is the positive nodal meridian, not the invalid v1 straight crossing.
- **Labels and local motion.** Continuing the square root of
  `1+512h/7` from `+3i/sqrt(7)` along the specified paths gives the stated
  `h_c` pairs `(p1,p2)` and `(p3,p4)`, the `h_0` collision `(p2,p3)`, and
  the `h_n` identification `(p1,p4)`. The upper detour at `h_c` selects the
  positive real square root on the far side; the upper detour at `h_0`
  continues the `w_-` square root from below the negative real axis. At
  `h_-`, the `w` discriminant is `-25/7`, so all four marks continue
  distinctly through the disk and miss the pencil node. The local expansions
  give positive half twists at `h_c` and `h_0`, and a positive full twist at
  `h_n` (the two branch positions separate linearly, with coefficient
  `-32i/105` in the stated ordering). The `X=2` section avoids `Gamma_3`
  over the complete named path-and-disk region.
- **Based actions and fillings.** The stated handle automorphisms preserve
  the boundary commutator and satisfy the braid identity by direct
  substitution; their abelianizations are the displayed `T_0,T_-`. The
  puncture collision supports at `h_0` and the pencil-node support at `h_-`
  are disjoint, so composing their local actions introduces no unaccounted
  support interaction. The local Artin convention gives `c1=c2`, `c3=c4`
  when the two `h_c` half-twist lassos are filled. Its square at `h_n`
  conjugates both local meridians by their product, hence filling gives
  `[u_+,u_-]=1`. The packet correctly leaves `eta_0` and `eta_n` as based
  arcs in their own access frames and does not identify them with words in
  the separate `c_i` tree.
- **Finite target action and local indices.** The action is a representation
  of the reviewed unmarked semidirect presentation: conjugation by `gamma_0`
  and `gamma_-` sends the two translations exactly according to `T_0,T_-`.
  Pulling it back to the marked target kills the fiber meridians and the two
  filled lassos, so it satisfies the marked target presentation without
  needing guessed point-pushing words. The degree-216 action is transitive;
  the nodal subgroup orbit sizes and the non-braid witness follow from the
  explicit permutations. Each assigned simple-root word has 3-cycles, and
  the double-root word `gamma_0^2` also has 3-cycles, so the stated index-3
  local compatibility holds. The seven branch words and inverse product at
  infinity yield the displayed RH genera. These are abstract allocations;
  they do not identify actual retained primes.

## First bad bridge, surviving suffix, and limits

There is no bad bridge in the audited target-group construction. The first
unsupported bridge for any source-level use is the identification of the
actual source monodromy `rho_U` with the pullback `rho_W o j_*` for the
inclusion `j: U -> W`. The inclusion gives `j_*: pi_1(U) -> pi_1(W)`, but
nothing here proves that the actual source representation factors through
that map (nor identifies the seven local residue loops on the same sheets).

The surviving suffix is the full target-level marked lasso calculation, its
van Kampen filling relations, and the degree-216 target-group countermodel
with either prime grouping and compatible index-three types. The first
reopening condition is a same-source adapter: prove the relevant based disks
and access paths survive in the complete source complement and identify the
actual residue-loop words and sheet action there, or otherwise establish
that `rho_U` is this pulled-back representation.

**Non-claims:** no source-complement relator or actual source-sheet
identification; no distinction between the actual `B0=B1` alternatives; no
m=9 exclusion, Keller counterexample, or unrestricted JC2 conclusion. The
v1 crossing is refuted and is not part of this verdict.
