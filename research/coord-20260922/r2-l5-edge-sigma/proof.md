# L5 at mu = 6: local meridian words settle the Sigma test — EXCLUDED

| Card | |
|---|---|
| Claim | L5 = (t^3-3t, t^5-5/2 t^4+5t^2-5t), A4+A2+A1(node), has a UNIQUE edge-type rho: G -> S_6 (idx<=6, nonabelian, meridian a genuine 3-cycle, d=M=3): image A_6 (order 360). Extracted local meridian words at A4, A2, node independently satisfy ababa=babab, aba=bab, [a,b]=1. Under this rho: n_A4=1, n_A2=2, n_node=0 (LM passes, disjoint supports). Sigma: sum Delta_z = (3-1)+(3-2)+0 = 3 = d, not d-1=2. L5 at mu=6 FAILS Sigma by exactly one, the same failure mode as the B_4 control and the RK factory. **L5 mu=6 is EXCLUDED.** |
| Status | EXACT-COMPUTATION-SCOPED. Oracle relations checked only under this one rho (necessary, not a G-internal word-problem proof — see First gap). B_4 regression reproduced on the same pipeline. |
| Base | 4bbd1504. Writes only this directory. |
| Depends-on | r1-edge-polynomial/proof.md Sec.5 (L5 datum, mu=6, image A_6, 3-cycle meridian); gluing-two-branch Sigma/EDGE/LM (AUTHOR-PROOF); Sage zariski_vankampen braid_monodromy + GAP LowIndexSubgroupsFpGroup/FactorCosetAction. |
| Controls | Briancon: no mate, no rho, fails at the first line. Punctured plane C*xC: S_F smooth, no singular point, Sigma reads sum Delta=d-chi(source)=d trivially (0=0), never reaches a Keller-vs-control distinction. C3 control (docs/control-normalization.md): (a) is a plane genus identity with no branch-surface analogue, fails at line 1.1 of r1-edge-polynomial. Henon maps: mu=1, S_F empty, not applicable. RK control factory (unconventional/ideas.md Sec.3): passes its own census but fails Sigma at chi(source)=1, same "sum Delta=d" line reproduced here for L5. |
| First gap | Relation checks (A4/A2/node oracle) were verified as `IsOne` under the single candidate homomorphism rho, not as G-internal word-problem identities (`IsOne` in the full FP group timed out at 100s, likely infinite/hard coset enumeration — see Sec.3). This is a necessary, not sufficient, consistency check; since the candidate rho is unique at this index, it decides L5 mu=6 regardless, but the word-extraction-to-presentation match should get an independent second derivation (e.g. via Puiseux-based ZvK) before this exclusion is promoted past ECS. |

## 1. Local meridian words (braid monodromy)

`braid_monodromy` on the implicit equation of L5 (degree 3 in Y, matching p=3) gives
3 braids on 3 strands, one per singular fibre, with exponent sums 5, 2, 3 —
identifying them as A4 (sigma1^5), node (sigma1^2), A2 (sigma1^3) respectively
(`l5_locals.sage`). Conjugating each to the standard model sigma_i^e and pulling
back the two involved free generators through the conjugating braid gives the local
meridian pair at each point, as Tietze words in the ZvK generators x1,x2,x3:

- A4: a = x2, b = x3
- A2: a = x3, b = x3^-1 x2^-1 x1 x2 x3
- node: a = x3^-1 x2^-1 x1 x2 x3, b = x3^-1 x2^-1 x1^-1 x2 x1 x2 x3^-1 x2^-1 x1 x2 x3

## 2. Independent oracle: relation check

`fundamental_group(g, simplified=False)` on the same curve gives the ZvK presentation
G = <x1,x2,x3 | 3 relators>. `LowIndexSubgroupsFpGroup(G, 6)` finds exactly ONE
transitive nonabelian index-6 action with a genuine-3-cycle meridian (moved=3,
cycle type one 3-cycle) and image order 360 = |A_6|; this matches the single
(6,3,'[ , 1 ]',360) row of `r1-edge-polynomial/m6_L5.txt` (the other rows there have
moved in {4,5,6}, i.e. do not have M=d=3 with a pure 3-cycle meridian, so they are
not edge data for this mu=6, d=3 configuration and are not further tested here).

Applying this rho to the local words above (`l5_sigma_check.sage`, log
`l5_sigma_check.log`):

```
A4 ababa=babab:  True
A2 aba=bab:      True
node commute:    True
```

All three pass. This is consistent with (necessary for) the words being the correct
local meridian pairs, though it is a check under one representation, not a proof
inside G itself (First gap).

## 3. Sigma, LM, and the verdict

Images under rho (S_6, points 1..6):

```
A4:   a -> (2,4,5)   b -> (1,2,3)   n_A4   = {6}         -> Delta_A4 = 3-1 = 2
A2:   a -> (1,2,3)   b -> (1,3,6)   n_A2   = {4,5}        -> Delta_A2 = 3-2 = 1
node: a -> (1,3,6)   b -> (2,4,5)   n_node = {}  (disjoint supports)
```

**LM (node).** The two local meridians at the node have images (1,3,6) and (2,4,5):
disjoint supports (n_node = 0). LM PASSES — the node behaves as a genuine edge point.

**Sigma.** mu=6, d=M=3, b=1 at A4 and A2 (unibranch), b=2 at the node.
Delta_A4 + Delta_A2 + Delta_node = 2 + 1 + 0 = 3.
Keller requires sum Delta_z = d - 1 = 2 (equivalently n_A4+n_A2 = 4, per the task's
statement). The actual value is 3 (equivalently n_A4+n_A2 = 3), which is the
CONTROL value (chi(source)=1 line, "sum Delta = d"), not the Keller value.
**Sigma FAILS by exactly one.**

Because the index-6 edge-type rho is unique (Sec.2), no other candidate exists to
check at mu=6: L5 is EXCLUDED at mu=6, joining the (3,4) B_4 edge and the RK
control factory as instances of the same "sum Delta = d" failure. The end test
(E1)-(E3) is not needed: Sigma alone decides it.

## 4. Regression: B_4 at mu=4

Same pipeline on (t^3-3t, t^4-2t^2) (`b4_locals.sage`, `b4_regression_check.sage`,
log `b4_regression_check.log`). Braids have exponent sums 3, 2, 3 (A2, node, A2).
The mu=4 index-4 edge-type action (moved=2, meridian a transposition, image S_4,
order 24) gives:

```
n_A2a = {3}   Delta_A2a = 4-1-2 = 1
n_node = {}   Delta_node = 4-0-2*2 = 0
n_A2b = {1}   Delta_A2b = 4-1-2 = 1
```

Sum Delta = 1+0+1 = 2 = d (d=2), while Keller needs d-1 = 1. **Fails Sigma by
exactly one**, reproducing gluing-two-branch Sec.5's recorded result (sum Delta=d)
on an independent, from-scratch run of the pipeline. Regression PASSES.

## 5. Not reached

L4 (A6+A1) and L7 (A4+A3) at mu=10, and mu=30 for all five (3,5) curves, per the
METHOD step (4) extension, were not attempted: the mu=6 decision (Secs.1-4) filled
the checkpoint's time budget. r1-edge-polynomial's table already records L4 and L7
excluded at mu=6 (no nonabelian edge-type image at all), so with this result the
full mu=6 row of the (3,5) table is now EXCLUDED for L4, L5, L7, L8, L9.

Files: `l5_locals.sage`, `l5_sigma_check.sage`, `l5_sigma_check.log`,
`b4_locals.sage`, `b4_regression_check.sage`, `b4_regression_check.log`.
