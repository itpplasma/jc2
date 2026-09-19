Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

# R29_Q3_TRIPLE_ROOT_LOCAL_BUNDLE — Sonnet cross-model review

19 September 2026. **INDEPENDENT-PASS, agrees with the Luna Max review
(note 17).** JC2 remains **OPEN**. No dashboard `status`/`review` field is
changed by this note.

## Frozen inputs

Reviewed base: `1da1560e28ceb968a32b8cc5ca9780526d299cb4` (current
`origin/main` of the research repository at review time). SHA-256 of the
frozen working-tree inputs, identical to those recorded in note 17:

```text
05-triple-root-newton-reduction.md       3ca0bed924fec7e51dc4b275162a7ce9966084a698149454cb77689b2605c6c6
06-triple-root-perfect-cube-bound.md     cb3fe1215c24fa07a5a38cb9042d6e44b0577e269f9a9e8f3ac045afe89fd9b0
07-triple-root-simple-tangent-special-strata.md  cc96838a985ed09b943f37ce162dea4221e7e5f7c91a317bd21a89103d30e069
08-triple-root-generic-contact-compression.md    b5da74c9b5a579cc36cbe7517f091152a7162f54527a565ef1d06d556b32d000
09-triple-root-A2-curve-exclusion.md     f8c18ec3baf30459b030ba2562dbb207899e9ef23b1a8442e69a2a537d680f81
14-triple-root-A2-y2plus1-audit.md       fbdbc9e49895c83730a4d634d28d09e2f0157c490ed5c4f614007164a11d9bc5
15-triple-root-z-infinity-chart.md       b026fce9adb5056874a0c78687cab8f9a7822ddca2104755b7aed74d28394e54
16-triple-root-generic-k7-exclusion.md   54f5be216b6fde9a45060afd5c7b8cdc1c982a984eb49dbabf0047ab03935157
17-triple-root-chain-luna-review.md      9a07ad998ba60e10e3be34bc49b7a9109973243d3059fdfa5ba24dbb358e0198
check_triple_root_newton_reduction.py    a68430c5c31a548a6d566102e5d768e35e546dfbb0783eebc25a5ba85ea6d079
check_triple_root_perfect_cube_bound.py  8e07805b752d80029eebc189718e2180b2c7975bd62f48822cf1feb735507e55
check_triple_root_simple_tangent_special.py  7ca7b4d762e0840d381570d614b2d3e7f610129975a47ae63ddec8d237215889
check_triple_root_generic_contact_compression.py  37b182a0dff23ece1438b5a0e76ee4188dde6bef607a3e611d163a5f4f50cab0
check_triple_root_A2_curve_exclusion.py  7d84979a5e187f504a3192ccd9dbf4d8d6c4260a360cdfe554b9d46e10f2675e
check_triple_root_A2_y2plus1.py          f014a4eaf3efc22c5b043dc454304989f6f6fde7b2de728b1d6a015ad987e362
check_triple_root_z_infinity_chart.py    a6525508531592ba27b0202997c9dbc7ea7626bbc23a4815f33bdba080ad17cf
check_triple_root_generic_k7.py          2c25a97d706adf79b914c04afbb441c8043d8f4f01be7d98b4e599c8d163833d
```

All hashes match the files note 17 froze; no drift since the Luna review.

## Replay

All eight checkers replayed with `timeout 300` from this worktree:

```text
check_triple_root_newton_reduction.py            PASS (0.4s)
check_triple_root_perfect_cube_bound.py          PASS (0.7s)
check_triple_root_simple_tangent_special.py      PASS (0.4s)
check_triple_root_generic_contact_compression.py PASS (0.5s)
check_triple_root_A2_curve_exclusion.py          PASS (0.6s)
check_triple_root_A2_y2plus1.py                  PASS (0.2s)
check_triple_root_z_infinity_chart.py            PASS (0.2s)
check_triple_root_generic_k7.py                  PASS (13.8s, msolve)
```

No FAIL, BLOCKED, or timeout.

## Independent derivation (different method, different engine)

Companion script: `review_20260919_sonnet_triple-root-local-bundle.py`
(sympy for the shared local-family construction, Singular for every
verifying computation). Run: `python3
research/r29-local-repeated-root-polar/review_20260919_sonnet_triple-root-local-bundle.py`.
Full run: 27s.

**1. Direct local intersection multiplicity at the z=infinity witness.**
Rather than replaying the `S=vz` / `v=s^2 t` two-chart Hensel bookkeeping
that the historical omission slipped through, this computes the local
intersection multiplicity `dim_C O_(0,0)/(F,G)` **directly** at the origin
of the `(S,v)`-plane via Singular's Mora standard basis under the local
ordering `ds` and `vdim`. This needs no explicit blow-up chart at all, so it
cannot itself omit a branch the way the note-05 `z=infinity` chart did. At
the exact witness from review 17, `(a,d,e,f,b,C2)=(1,0,0,1,1,0)`, `C1=0`,
`lambda=-1` (`D0=lambda+ab=0`): `vdim = 8`, exactly matching the repaired
value. This is strong independent confirmation of the repair, by a method
structurally immune to the class of bug it fixed.

**2. Corrected A2=0 projection gcd/factorization, cross-engine.**
Reconstructed the exact `Pphi`, `Pdel` polynomials in `Y` that note 09's own
checker builds (degree 288/331, 255/294 terms) and computed their gcd and
factorization with **Singular's** `gcd`/`factorize`, not sympy's (used by
the checker). Result: `gcd` has degree 204 and factors as `Y^34 * (Y-1)^56 *
(Y^2+1)^1 * Q4^20 * P16^2` with `Q4=Y^4-6Y^3+5Y^2+4`, `P16` the stated
degree-16 polynomial — exactly the corrected factorization quoted in review
17, confirmed by an independent CAS engine.

**3. Generic-tangent k7 emptiness, cross-engine.** Reconstructed the exact
`N4,N5,N6,N7` system (fingerprints (10,52),(15,170),(20,376),(25,706)
matching the checker) and the legal auxiliary `q*(r*c*Y*lambda*A2)-1=0`, and
computed a Groebner basis of the combined ideal with **Singular's** `std`
(not msolve) at three primes: `32003`, `40009`, `65537`. All three give the
unit ideal (`SI[1]==1`), agreeing with msolve's characteristic-zero `[-1]`
(empty variety). A genuine characteristic-zero Singular Groebner attempt was
also run but timed out at 280s (`timeout 300` budget); this specific
alternate-engine exact confirmation is therefore **OPEN/BLOCKED**, per the
research workflow's own rule that a timeout is not a proof either way. The
three-prime agreement plus the already-passing msolve run are treated as
convergent evidence, not as an exact characteristic-zero certificate from a
second engine.

**4. Non-violation probes.** Several additional numeric points on the
perfect-cube (`A1=p5=0`) branch and on the generic `A2!=0` simple-tangent
chart were probed directly via vdim at the origin: all gave values `<=12`
(perfect-cube, including the exact `T=0` witness `e=e0(a)` at `a=2`) and
`<=10` (generic chart, `a=2` at `r=2,c=5,Y=3` and `r=1/2,c=-1,Y=7/2`
substitutions), i.e. comfortably inside the claimed `<=14`/`<=13` bounds.
None of these ad hoc points reproduced the tight extremal values 13/14
exactly — those sit on the further special loci (`P9(a)=0` for the double
common root, `e=e0(a)` combined with additional conditions for the T=0
branch reported by the checker as a *sub-branch* contribution, not
necessarily the raw total vdim at a generic point of that sub-branch) that
this review did not independently re-derive. This is a **non-violation
check**, not a tightness re-derivation of 13/14; it does not weaken the
gcd/factorization and k7-emptiness confirmations above, which are exact.

## Hunt for omitted charts/strata

The historical `z=infinity` omission is exactly the failure mode a
chart-free direct `vdim` computation cannot reproduce (it sums all
infinitely-near contributions automatically). No further omitted chart was
found: the covered strata (finite simple/repeated tangent, `a=-1`, `X=0`,
`A2=0` (with the `Y^2+1` sub-stratum separately audited), generic `A2!=0`
through `k7`, and `z=infinity`) match a case analysis on (i) whether `F,G`
share a tangent at `v=0` and (ii) whether that tangent point is finite or at
`z=infinity` in the first blow-up chart, which by construction exhausts the
`P^1` of tangent directions. No illegal division or quantifier drift was
found in the reused constructions; all pseudo-remainders/gcd computations
are performed on the literal `(a,d,e,f,b,C0,C1,C2,lambda)`-parametrized
family, not a specialized or truncated shadow.

## Verdict

**PASS.** No repair needed beyond the two already recorded in note 17
(z=infinity chart, A2=0 projection gcd), both of which this review
independently reproduces by different methods. First bad bridge: none.

## Comparison with the Luna Max review (note 17)

Agreement on both historical repairs and on all eight checker PASSes.
Independent value added: (1) the direct-vdim method is a genuinely
different derivation from the Hensel/Newton-Puiseux chart bookkeeping in
notes 05–09 and from Luna's own re-verification of that bookkeeping — it
recomputes the total local intersection number from its definition, not
from the chart decomposition; (2) the A2=0 gcd and k7-emptiness claims are
now confirmed by a second CAS engine (Singular) rather than resting solely
on sympy and msolve. No disagreement found.

## Exact scope

Local fixed-family evidence only, at the normalized packet-13 `q=3, ell=0,
r=2` cell. Does not close `[3,3]`, `[3,2,1]`, or `[3,1,1,1]` by itself (those
are separate consumer nodes, reviewed separately — see the companion Sonnet
reviews in this folder). Does not address other passports, `r>2`, `ell=1`,
or unrestricted JC2. The R27 24-unit opposite budget this bundle is later
compared against (`R27_Q3_SMALLEST_POLAR_BUDGET`) is itself **CONDITIONAL**
on the packet-13 normalization/source-to-chart bridge
(`research/r24-common-prefix/19-q3-smallest-polar-budget-luna-review.md`);
this review does not re-open that upstream conditionality, only notes it.

## Lean scope comparison

No direct Lean consumer of this bundle node exists yet (it feeds
`JC2Formal/R29/TripleOneThreeAccounting.lean` and
`JC2Formal/R29/TripleThreePartition.lean` only through the imported numeric
bound `<=14`, carried there as a `Nat`-valued structure field, not
reproved). See the companion Sonnet reviews of those two consumer nodes for
the Lean-scope comparison.
