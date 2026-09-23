# Reconciling bo1's layer-3 NO against reviewed GI3's YES

Claim: bo1's reported layer-3 residue `-2905/11664` and GI3's reported
residue `0` are NOT rival evaluations of the same quantity: bo1's
`v_3` formula is not the Lagrange-reversion (inverse-series)
coefficient at all, only the direct Taylor coefficient of `Z(t)` at
`t^1`. Once the actual reversion is done, bo1's own inputs give
residue 0, agreeing with GI3 exactly.
Evidence status: EXACT-COMPUTATION-SCOPED (fresh third implementation,
independent of both packets' code, two internal checks: symbolic
series-substitution reversion and direct residue evaluation).
Base: origin/main `21e466b8`.
Cell: row 8c, ADMISSION (FA/23 s.6 conflict; bn1-adm-boundary-mmp
mechanism (b); reconciles bo1 vs GI3-GI7).
Mechanism: build `Z(t)=P^{1/6}` as a forward Puiseux series in `t`
with symbolic `p1=b/a,p2=c2/a`, then invert it order-by-order in
`W=1/Z` by substitution (Lagrange reversion), entirely independent of
either packet's script; compare the resulting `v_3` and its residue
against bo1's stated formula and GI3's stated formula, both evaluated
on the identical `a,b,c2` (corrected `h=-(B+3)/2`, `j=1`).
Depends on: `research/coord-20260922/bo1-adm-boundary-oracle-controls-2to4/proof.md`
s. layer-3 test (bo1's formula and reported number); `research/autonomous-20260923/row8c-third-leading-integral-max/proof.md`
GI3 section (reviewed, `review-luna/`) for the reversion formula and
`j=1` construction. Controls: this is an internal definitional
reconciliation of two already-reported exact computations on the same
carrier, not a new admission argument; not run against C*xC, Danielewski,
fold cusp, Briancon, the 3D control, or RK maps (none apply to a
pure series-algebra identity check).
First gap: none for the checkpoint question; open whether GI3's
residue-0 result (regular differential) extends to an actual primitive
*polynomial* Keller mate coefficient beyond formal exactness in `C(w)`.

## Setup shared by both packets

Carrier: `t=xy, B=x^3y^2`, first-free layer `a=B^6(B-1)^4`, corrected
`b=B^3(B-1)^3 h(B)`, `h=-(B+3)/2`, third layer `c2=B^2(B-1)^2 j(B)`,
`j=1`. Write `p1=b/a, p2=c2/a, u=a^{1/6}=Bw^2` (`w^3=B-1`), so
`Z=P^{1/6}=(u/t)(1+p1 t+p2 t^2+O(t^3))^{1/6}`.

## Independent oracle: build the forward series, then actually revert it

`Z*t = u + (u p1/6) t + u(p2/6-5p1^2/72) t^2 + O(t^3)` (plain binomial
expansion of `(1+x)^{1/6}`, `x=p1 t+p2 t^2`, verified by
`sympy.series`). This is the coefficient bo1 reports as "v_3"
(`layer3_primitive_residue.py`, and stated identically at
`bo1-adm-boundary-oracle-controls-2to4/proof.md:130`):

```text
bo1's "v_3" := u*(p2/6 - 5 p1^2/72)      <- coefficient of t^1 in Z(t)
```

But the object both packets' surrounding text needs — "Q's `t^{-4}`
coefficient", "the third INVERSE-series coefficient", i.e. the `t`
that recovers the source as a polynomial in the output `Z` — is the
reverted series `t=v_1 W+v_2 W^2+v_3 W^3+...`, `W=1/Z`, not the
forward Taylor coefficient of `Z(t)`. Substituting the ansatz into
`t*Z=u+(up1/6)t+u(p2/6-5p1^2/72)t^2` and matching `W^1,W^2,W^3`
order-by-order (fresh sympy `Poly`/`solve` pass, `/tmp` script, not
copied from either packet) gives

```text
v1 = u
v2 = u^2 p1/6
v3 = u^3 (p2/6 - p1^2/24)        <- ACTUAL Lagrange-reversion coefficient
```

This is exactly GI3's stated formula (`row8c-third-leading-integral-max/proof.md`,
"Exact GI3 criterion" section: `v3=u^3(p2/6-p1^2/24)`). GI3's formula
is correct Lagrange inversion; bo1's is the un-reverted Taylor
coefficient, missing the extra `u^2` scaling and the correct `-1/24`
(vs. bo1's `-5/72`) coefficient on `p1^2` that reversion introduces.

## Checkpoint: exact residues under each normalization

Both evaluated on the identical `a,b,c2` above (fresh sympy residue
calls, independent of `layer3_primitive_residue.py` /
`layer3_residue_crosscheck.py` and of `gi4_7_oracle.py` /
`independent_oracle.py`):

```text
GI3 normalization (correct reversion v3=u^3(p2/6-p1^2/24)):
  residue of v3 dB/B at each of the three B=0 points (w^3=-1): 0
  ==> matches GI3's r0 = (4 j'(0)-[B^3]h^2)/24 = (4*0-0)/24 = 0 exactly.

bo1 normalization (forward-coefficient "v3"=u*(p2/6-5p1^2/72)):
  residue at w=-1: -2905/11664
  residue at w=1/2-sqrt(3)i/2: 2905*(sqrt(3)+i)/(11664*(sqrt(3)-i))
  residue at w=1/2+sqrt(3)i/2: 2905*(sqrt(3)-i)/(11664*(sqrt(3)+i))
  ==> matches bo1's reported -2905/11664 at w=-1 exactly.
```

Both packets' own arithmetic is internally correct given their
respective formulas; the numbers disagree only because the formulas
compute different series coefficients of the same `Z(t)`.

## Verdict

**bo1 wrong, and here is where:** `bo1-adm-boundary-oracle-controls-2to4/proof.md:130`
("Reversion formula `v_3=u*[c/(6a)+(1/6)(1/6-1)/2*(b/a)^2]`") is
mislabeled — the displayed formula is the direct binomial-expansion
Taylor coefficient of `Z=P^{1/6}` at order `t^1`, not a reversion at
all. No series inversion (Lagrange reversion, or equivalently solving
`t` as a function of `Z`) is performed anywhere in
`layer3_primitive_residue.py` or `layer3_residue_crosscheck.py`; both
scripts build `v3` directly from the same un-reverted formula and
therefore reproduce the same wrong quantity by two "independent"
routes that share the identical definitional error. The genuine third
inverse-series coefficient is GI3's `v3=u^3(p2/6-p1^2/24)`, whose
residue is 0, consistent with GI3 holding.

This is not a case of "testing different statements" that are both
legitimate: bo1's stated target ("THIRD-layer primitive test",
"direct Laurent extraction of the 3rd inverse-series coefficient") is
the same object GI3 targets; bo1's formula simply fails to compute it.

## Consequence

The FA/23 s.6 conflict is resolved: GI3-GI7's residue-0 result stands
as reported and reviewed. bo1's "layer-3 NO" on the corrected
`h=-(B+3)/2`, `j=1` control does not survive; it should be retracted
or corrected in place (fix: replace the direct Taylor-coefficient
formula with the reverted `v3=u^3(p2/6-p1^2/24)`, after which
`layer3_primitive_residue.py`'s own residue call already applies
unchanged and returns 0). Row 8c admission remains OPEN on the terms
already stated by FA/23 item 84 (GI1-GI7 retired as a standalone
shortcut, not as an exclusion) — this packet removes the one
purported re-opening of that retirement, it does not itself close
admission.

## Not reached

Whether GI3-GI7's formal exactness in `C(w)`/`C(B)` extends to an
actual all-layer polynomial Keller mate; no new layer beyond GI7 was
attempted here.
