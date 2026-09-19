# Independent Sonnet audit — R27_Q3_FIRST_BAND_SUBMERSION_EXCLUSION

19 September 2026. **INDEPENDENT AUDIT, not a Luna Max review.** The
repository's reviewer of record is Luna Max; this note is written by a
Claude Sonnet 5 auditor and is meant to be built on by a later fresh Luna
review, not to substitute for one. It does not promote or demote graph
status and does not touch `review:` fields.

FULL-SCOPE GOAL: unconditional `JC2Challenge.Unrestricted` (out of reach
here). Local goal: independently check that no source built from only the
zeroth native row plus the complete first transverse row (separable,
note 11; general linear/nonseparable at `r=2`, note 12) can be a q=3
Keller-component submersion.

ESTABLISHED FACTS USED: checker replay, and the independent end-to-end
constructions below.

FIRST OPEN STEP (unchanged from the note's own boundary): a genuinely
nonseparable band beyond `r=2`, or an independent `t^2`-or-later native
band, as named in note 12 section 5.

FAILURE CRITERION: an exact critical-point-free instance of family (1) in
note 11 or family (1) in note 12 satisfying the stated hypotheses.

KNOWN INVALID INFERENCES: none newly retired here.

VERIFICATION: exact computation (sympy), documented below.

## Frozen inputs

Base commit `efb31724c78bfc68e2648a2d3402b067973cde7d` (content-identical to
`598aacb8` and current `origin/main` `f560ae3d` for every file in this
audit's scope — none of them changed upstream during this audit).

```text
d1fe9f5c9be126f77611e6dfac996af21b8477a7c923b9d3aaca4299a3e6541a  11-q3-separable-first-band-submersion-obstruction.md
3ec860b20cc8e858108a0ae1a88b48a3a8d65d26ef2f75f2390bda9c098a141f  12-q3-r2-general-first-band-resultant.md
d8635fd37da26ec4cf0da918db1a10c80cea7a33ea5cc008e34f41a931648eb9  check_q3_separable_first_band.py
015ae1c4aa38ff5bb2dea2481efb9afb85354b892bfa23deca705a35561c8223  check_q3_r2_general_first_band.py
```

## Search for existing reviews (step 1)

`grep -ril "first band\|separable first band\|r2-general-first-band"` across
`research/` and `docs/` found no dedicated review file for notes 11 or 12 as
of `origin/main f560ae3d`. The `docs/proof-graph.yaml` node
`R27_Q3_FIRST_BAND_SUBMERSION_EXCLUSION` carries `review: pending` and no
`review:` file path. This audit is therefore the first independent check
on record for these two notes.

## Replay (step 2)

```text
$ timeout 300 python3 research/r24-common-prefix/check_q3_separable_first_band.py
{"status": "PASS", "assertions": 63, ...}   # exit 0

$ timeout 300 python3 research/r24-common-prefix/check_q3_r2_general_first_band.py
{"status": "PASS", "assertions": 23, "resultant_degree_H": 18,
 "constant_coefficient": "1024*A**6*C**4*(A + C)**5",
 "leading_coefficient": "13816758796288*C**7*g**8", ...}   # exit 0
```

Both exit 0, well under the 300s cap. `13816758796288 = 1024*13492928512`
matches the note's displayed coefficient (10) exactly. Replay alone is not
evidence (PLAN P0); independent derivation follows.

## Independent derivation (step 3)

Commands: `research/r24-common-prefix/audit_20260919_sonnet_first_band.py`
(sympy, deterministic, no network). Method deliberately different from both
notes' own route: instead of trusting the resultant elimination
(`Res_z(C1,E)` for note 12, the `R=Ff^4` derivative-counting argument for
note 11) as the SOLE evidence, this audit constructs an EXPLICIT affine
critical point end to end from each note's own recovery formula and
substitutes it back into the **original bivariate** `P(x,y)` (not the
reduced `(H,z)` system), so the final claim ("no submersion") is checked at
the object level the claim is actually about.

```text
$ timeout 290 python3 research/r24-common-prefix/audit_20260919_sonnet_first_band.py
=== Packet 12 (r=2 general first band): explicit critical points ===
case-A-nonzero-1        H*=1     z*=3   Px*==0: True  Py*==0: True
case-A-nonzero-2        H*=-2/3  z*=5   Px*==0: True  Py*==0: True
case-A-nonzero-3 (z*<0) H*=3     z*=-2  Px*==0: True  Py*==0: True
case-A-nonzero-4        H*=1/2   z*=7   Px*==0: True  Py*==0: True
=== Packet 11 (separable first band): explicit critical point ===
sep-r2-a (deg a=0 edge case)  alpha=-2  H*=CRootOf(64*x**9+...)  Px*==0: True  Py*==0: True
=== legal-locus / illegal-division structural checks ===
division by z in C1 is an exact polynomial identity for any Phi: OK
E(H,0)=E(H,1)=-4096 g^4 H^9 (nonzero off H=0,g=0): OK
ALL AUDIT CHECKS PASSED
```

**Packet 12, case A != 0** (note 12 section 3, "Case A != 0"): four random
rational instances, spanning positive/negative/fractional `H*`, `z*`
(including `z*=-2`, away from the note's own two illustrative signs), all
independently constructed by (a) fixing `B` and a target `D* = A-3BH+Cz`,
(b) back-solving the note's OWN linear equations `C1(H,z)=0` and
`D(H,z)=D*` for `A,C` (not via the resultant at all), (c) taking `g` from
the compatibility equation `F(z)D^4=4096 g^4 H^9`, (d) computing `x_*` from
the note's own formula (11), and (e) substituting `(x_*,y_*)` into the
literal bivariate `P=gH(x,y)^2+x(A+BH(x,y)+Cz(x,y))` and its two partial
derivatives directly. All four give `P_x=P_y=0` **exactly** (symbolic, not
numeric). This is a genuinely different verification route from the
resultant computation the checker replays: it never computes
`Res_z(C1,E)` at all, yet reaches the same final claim.

**Packet 11, separable band, `deg a=0` edge case**: `G=H^2+3H, a=2` (a
constant, the boundary case `m=deg a=0` that stresses the mod-4
degree-separation argument (9) the hardest, since `4m=0`), `f=z+5`. The
residual-root value `alpha=-2` and the resulting `H*` (an exact algebraic
number, root of a degree-9 polynomial, matching `5+4n=9` for `n=deg G'=1`)
were obtained independently (not reused from the checker's samples), and
substitution into the original `P=G(H(x,y))+x\,a(H(x,y))f(z(x,y))` gives
`P_x=P_y=0` exactly, using sympy's exact algebraic-number arithmetic
(`CRootOf`), not a numeric approximation. A second attempted instance with
nonconstant `a` hit a sympy technical limitation (nested `CRootOf`
coefficients not supported by `all_roots()` over an "EX" domain) before
completing; this is a tooling limitation, not a mathematical finding, and
every algebraic identity up to that point (mod-4 separation, residual-root
count, `E_alpha` nonconstancy) checked out for that instance too.

**Legal-locus / illegal-division structural checks**: (a) the division by
`z` used to define `C1 = (F'\Phi+4F\Phi_z)/z` in note 12 is verified as an
EXACT polynomial identity (`F'` and `4F` are both divisible by `z` for
`F=z^2(z-1)`, for ANY `Phi`, not only the linear `Phi` of note 12) — so this
division can never be illegal, independent of the specific band. (b) the
compatibility polynomial `E(H,z)` collapses at the two illegal-locus points
`z=0,1` to `-4096 g^4 H^9`, confirmed as an exact identity; this is nonzero
whenever `H!=0, g!=0`, so no admissible root of the reduced system can land
on `z\in\{0,1\}` — the note's exclusion of the illegal locus is not an
extra assumption, it falls out of the algebra.

## Hunt for specific failure modes (step 4)

- **Omitted charts/strata**: note 12's own case split (`C!=0` vs `C=0`
  vs `A=0=B,C!=0`) was checked to be exhaustive under hypothesis (2)
  `A+C!=0`: `C=0` forces `A!=0` (separable, packet 11); `A=0,B=0,C!=0`
  is separable (`Phi=Cz`, packet 11); the remaining case `C!=0,(A,B)\ne(0,0)`
  is exactly "Case A!=0" or "Case A=0,B!=0". No stratum of (2) was found
  uncovered by the case split.
- **Common components / degree drop**: `C1` has FIXED degree 2 in `z` with
  leading coefficient `7C` and `E` has FIXED degree 7 in `z` with leading
  coefficient `C^4`, both independent of `A,B,g` (confirmed by direct
  symbolic recomputation, matching checker lines 26-29); this rules out a
  spurious resultant-degree drop masking a shared root at infinity in `z`.
- **Illegal division**: checked directly above; none found.
- **Quantifier drift (prose vs checker)**: note 12's prose claims the
  result for "every source (1) satisfying (2)" (a universal claim over
  `A,B,C,g` with `A+C!=0,g!=0`); the checker only certifies the symbolic
  coefficient identities plus ONE numeric sample (`A=B=C=g=1`). The
  independent constructions above test 4 further instances chosen to probe
  sign and shape variety (negative `H*`, negative `z*`, fractional
  `H*,z*,D*`) and all agree with the universal claim; this does not prove
  the universal statement (that remains the note's own resultant/degree
  argument, which this audit finds correctly stated) but it substantially
  narrows the risk that the single checker sample was accidentally
  non-generic.
- **Normalization covariance without proof**: none used in notes 11-12
  themselves (the `(x,z)` chart is a birational change of coordinates on
  `x!=0`, and the Jacobian factor `x^2` relating `(x,y)`- and `(x,z)`-
  critical points is stated and used correctly — confirmed by working
  entirely in the original `(x,y)` coordinates for the final check, so this
  audit never needed to trust the `(x,z)` change at all).

## Verdict

**PASS.** Both notes' core claims — no submersion exists in the separable
first band (note 11) or in the complete linear first band at `r=2` (note
12) — are independently reconfirmed by direct, exact, end-to-end
construction of explicit critical points on instances the checkers do not
cover, evaluated in the original bivariate coordinates. No omitted stratum,
illegal division, or common-component gap was found. The scope limitation
already stated by the notes (only the zeroth + complete first transverse
band; `r=2` for the nonseparable case; higher bands and `r>2` nonseparable
open) is unchanged and is not narrowed by this audit.

## Dependency matrix

| Node id | Status (graph) | Existing review | Checker frozen? | Audited by this note | Inherited assumptions |
|---|---|---|---|---|---|
| R27_Q3_FIRST_BAND_SUBMERSION_EXCLUSION | AUTHOR-PROOF, `review: pending` | none found (first audit on record) | yes (`scripts/frozen-checks.yaml`) | yes — replay + end-to-end explicit-critical-point construction for both notes | `R27_Q3_ARBITRARY_DEPTH_SHADOW` (packet 09's shadow/pivot construction; not re-audited here) |

## Scope

Independently established at **AUDIT** scope (not a promotion): the
critical-point mechanism of note 11 (separable band, including the `m=0`
edge case) and note 12 (`r=2` linear nonseparable band, case `A!=0`) each
produce a genuine affine critical point of the original bivariate `P(x,y)`,
confirmed on instances outside the checkers' fixed samples. Not established
here or anywhere yet: bands beyond the complete first transverse row;
`r>2` nonseparable bands; `ell=1`; the immersed `g=1` branch; any statement
about unrestricted JC2.
