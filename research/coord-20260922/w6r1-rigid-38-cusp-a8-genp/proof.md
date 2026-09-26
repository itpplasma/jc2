# GC test on the rigid (3,8) A_2+A_8+2-node curve: geometry confirmed, group computation OPEN

Card (round w6r1, 23 September 2026, base 1872505e; writes only this directory)
- Claim: for the rigid (3,8) curve p = xi^3/3 - xi^2/2, q = xi^8-6xi^7+4/9xi^6+71/3xi^5-71/4xi^4-2/3xi^3-7xi^2-2
  (note 37 section 9, note 47 item E.1/R1), does H = <tube-whiskered A_2 and A_8 local groups, m> equal G?
- Status: OPEN. Only the geometric input to the tube-frame pipeline is established
  (EXACT, symbolic): the branch/node locus in the x-line. The group-theoretic computation
  (index [G:H], GAP cross-check) did NOT complete: it hit a numerical-pipeline obstruction
  before any relation for the A_8 loop was produced.
- Base: 1872505e (jc2, as named in the task; local HEAD read as 55087cf6, unrelated files).
- Depends on: research/coord-20260922/r3-tube-generation/{tube.py,present.py} (reused
  unmodified, imported by path), Lemma K/N/U and Theorem S of that packet's proof.md
  (AUTHOR-PROOF, unaffected by this result), note 37 section 9 (Tjurina 12, B_4-fingerprint
  subgroup-class data), note 47 item E.1/R1 (listed this curve as open residual).
- Controls (failing line, all inherited from r3-tube-generation, unaffected by this OPEN result):
  PP C*xC fails C/284 (4.2) with chi(source)=0, d=0, no retained fixed sheet.
  Fold-cusp W fails (4.2) with n_1=0. RK D_4 factory: source Omega != A^2, fails (4.2)/chi.
  C3 control (docs/control-normalization.md): no plane curve, fails at Lemma T. Briancon: no mate.
  Henon: mu=1, not applicable. None of these bear on the OPEN status below; they bound the
  scope of Lemma N/Theorem S, not this specific curve's computation.
- First gap: `words38.py`'s tube-frame path for the A_8 critical point (x = -1/6) did not
  terminate inside the 2-minute compute cap, even after shrinking RHO to 0.002 to avoid the
  cusp/node1 clash (see section 3). Root cause not yet isolated: likely repeated bisection
  (`Tracker.move`, depth < 60) from close root approaches somewhere on the direct X0->(-1/6)
  segment, distinct from the cusp-side fix. No coset enumeration, no [G:H] index, and no B_4
  cross-check (23 subgroup classes at index <= 6, note 37 sec.9 / fp_38_b4.log) were attempted;
  GAP was never invoked.

## 1. What was checked before the numeric pipeline (all EXACT, symbolic, under 60s each)

Read docs/frontier-index.md, r3-tube-generation/proof.md sections 3-5 (Lemma K/N/U, Theorem S,
the B4/L5 decisive computation and its `tube.py`/`present.py`/`words.py`/`runall.sh` method),
note 37 section 9 (this curve: Tjurina 12, local=[2,2,8], B_4 subgroup-class fingerprint
[1,1,2,5,2,12,7] at index <=7, identical to B_4 in every entry — `rigid_members_r3s11.log`
lines 13-18, `fp_38_b4.log`), and note 47's residual item 1 (E.1 in the task's numbering; this
curve listed open, geometry side only).

`p' = t(t-1)`: the two critical points of p are t=0 (x=0) and t=1 (x=-1/6), each with
ramification index 2 (as required for a totally-ramified-style tube frame, cf. Theorem S /
B4/L5, both n=3-sheeted with two ramification-2 branch points of p).

Node locus (`nodes.py`, `nodes4.py`): eliminating t2 from p(t1)=p(t2), q(t1)=q(t2) via
`sp.resultant` gives, after removing the (t1-0)^2(t1-1)^8 factor coming from the two branch
points themselves, the quartic `8*t1^4 - 8*t1^3 - 8*t1 - 1`. Its 4 roots pair into exactly
2 real nodes:
- NODE1: t = 1.488940150759876, -0.122914746975436 (both real), x = -0.008173017612776112,
  q = -2.109229585990624 (both branches agree to 1e-10).
- NODE2: t = -0.183012701892219 +- 0.805927448867656 i (complex conjugate pair), giving a
  real x = 0.424839684279443 and real q = -12.970631525120474 (both branches agree to 1e-10).

This matches "2 nodes" exactly and is independent confirmation (a second, symbolic oracle,
not a repeat of the same characterization used by the enumeration search that produced
`fp_38_b4.log`) that the geometric datum in the task is what it says it is: 1 cusp (x=0),
1 A_8-type point (x=-1/6), 2 nodes (x=-0.008173, x=0.424840). deg(f) in y is 3
(`implicit()`, 0.09s), consistent with n=3 sheets.

## 2. Pipeline reuse

`words38.py` (this directory) imports `tube.py`/`present.py` from
`../r3-tube-generation` unmodified by `sys.path` and reproduces `words.py`'s method
(tube-frame word tracking, `xloop_relations` for the presentation, `find_whisker` +
local `a`/`b` generators per critical point) for a `CURVES`-style entry
`{0.0: ('cusp',0), -1/6: ('A8',1), NODE1: ('node',None), NODE2: ('node',None)}`, with a
`singular_y` for the node type that evaluates `Q` directly at high-precision roots instead
of `sp.nsimplify(c)` (the original `words.py` node handler), since the node x-values here are
irrational algebraic numbers, not nice rationals like L5's `11/8`, and `nsimplify` on an
un-rounded float is unsafe here.

## 3. The obstruction (first gap, in detail)

`implicit()` and the base-point root sort are fast (< 0.1s). But at RHO = 0.2 (the B4/L5
default), the cusp (x=0) and NODE1 (x=-0.008173) are only 0.0082 apart — the RHO=0.2 loop
around the cusp encircles NODE1 too, corrupting the local relation. Shrinking RHO to 0.002
(comfortably inside the 0.0082 gap, still far above DELTA=1e-4) fixed `xloop_relations` for
c=0 (completes in 1.7s, produces a clean length-55 relator). The same RHO=0.002 call for
c=-1/6 (the A_8 point, 0.159 from NODE1, 0.592 from NODE2, in no obvious clash) did NOT
terminate in the remaining budget (>98s). `Tracker.move`'s bisection is only capped by
recursion depth (60), not by wall-clock or step count, so a segment with several
close-root approaches can blow up combinatorially without raising an error; this was not
isolated to a specific x-range before time ran out. No output at all was produced for
gen g at x=-1/6, so no presentation, no `a_p,b_p` at the A_8 point, no coset enumeration,
and hence no answer to "does H generate G" for this curve.

## 4. Next

1. Bisect the X0 -> -1/6 segment (and its RHO-circle) with `diag.py`-style minsep sampling
   to find where `move()` is thrashing; likely fix is either a smaller RHO for this call only,
   or moving X0 to reduce path proximity to x=0/NODE1 while circling -1/6.
2. Once both `xloop_relations` calls return, extend to `find_whisker` for all 4 critical
   points (3 values of j0 in {0,1,2}), matching `runall.sh`'s j0-loop and re-rooting variants.
3. Cross-check the emitted presentation against `G_rigid_3_8_11_14_full.g`'s 23 subgroup
   classes at index <= 6 (independent oracle #1 from the r3 method), then run GAP coset
   enumeration of `<m, a_cusp, b_cusp, a_A8, b_A8>` for the index (independent oracle #2),
   and check `aba=bab` / T(2,9) / node commutation in every transitive rep of index <= 6
   (independent oracle #3), exactly as specified in the task.
4. Only after (3) succeeds does this packet get to say EXACT-COMPUTATION-SCOPED, either
   confirming GC (index 1, dirty tube classes empty) or producing the counterexample data
   the task asks for (dirty classes, index, smallest fixed-point rho <= 8).

No claim of exclusion or counterexample is made. This is a reproducible computational
stopping point, not a mathematical obstruction: the geometry is confirmed exact, and the
group computation is a `move()`-tuning problem in the existing pipeline, not a gap in
Lemma K/N/U or Theorem S.
