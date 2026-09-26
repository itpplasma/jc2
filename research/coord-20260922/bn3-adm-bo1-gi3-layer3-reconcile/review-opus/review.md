# Fresh independent review (Opus): bo1 layer-3 NO vs reviewed GI3

## Card

- Verdict: **INDEPENDENT-PASS-WITH-SCOPE** for the reconciliation claim.
- Scope: bo1's layer-3 "NO" (`-2905/11664`) comes from the wrong series coefficient.
  On the same carrier, the true third inverse coefficient gives residue 0, so
  GI3 stands. This clears the FA/23 s.6 conflict and changes nothing else.
- First bad bridge (in bo1, not in this packet): `bo1-.../proof.md:130` labels the
  forward `t^1` coefficient of `Z=P^(1/6)` as `v_3` and then feeds it into the reviewed
  identity `q_(-r-n)'=(kappa n/r) v_n/B`, which needs the reversion coefficient.
- It excludes nothing. Row-8c admission stays OPEN; GI1-GI7 stay retired as a shortcut.
- Oracles: three new pure-Fraction scripts in this directory, all run under `timeout 120`, exit 0.

## Frozen inputs

HEAD at review `1b498de2` (author base `21e466b8`); untracked files, sha256 prefixes:
reconcile `proof.md` af4186a40296aa2e, `oracle_reversion.py` 64b24c1c53893b49,
`oracle_residues.py` 6a06964bceb6da11; bo1 `proof.md` 5d76cc109f968940.

## Reconstruction

1. Object. The reviewed identity (`AU/row8c-second-leading-integral-low` s.1, Luna IPWS)
   defines `v_n` by `t=sum v_n Z^-n`, where `Z=P^(1/r)`. It gives `partial_B Q|_Z =
   (kappa/r) sum n v_n/B Z^(-r-n)`. So the primitive test applies to reversion coefficients.
2. Lagrange by hand: `t = W Phi(t)`, `Phi=u(1+p1T+p2T^2+..)^(1/6)`, so
   `v_n=(u^n/n)[T^(n-1)](1+..)^(n/6)` and `v3=(u^3/3)(p2/2-p1^2/8)=u^3(p2/6-p1^2/24)`.
   A second route: with `Z=u/t+c0+c1 t`, `v3=u^2 c1+u c0^2`, where `c0=u p1/6` and
   `c1=u(p2/6-5p1^2/72)`. This gives the same result. bo1's "v_3" is `c1` itself, the forward
   coefficient: it lacks the factor `u^2` and the `u c0^2` term.
3. Carrier. With `u^3=B^3(B-1)^2`, `v3=j/(6B)-h^2/(24B^3)` lies in `C(B)`. The residue of
   `v3 dB/B` at each `w^3=-1` point is `J1/6-H3/24`, which is `0` for `h=-(B+3)/2, j=1`.
   Here `B` is unramified since `dB=3w^2dw`.
4. bo1's object is `u c1 / B dB = w^-4 R(B)/B dB`, which is not in `C(B)`. Its residue at
   `w0` is `w0^-4 [B^5]((1-B)^(-4/3) B^5 R)`. That equals `-2905/11664` at `w0=-1`, so bo1's
   arithmetic is right for the object it computes.

## Independent oracles (different code path: no sympy.residue, no solve)

- `oracle_a_reversion_fractions.py`: exact fixed-point series reversion over Q at 5
  random rational `(u,p1,p2,p3)`. In every trial, `v3==u^3(p2/6-p1^2/24)` holds,
  `v3!=bo1`, and `v2==u^2p1/6`.
- `oracle_b_carrier_residues.py`: gets `a,b,c2` from the actual polynomial
  `S^2-y+(3/2)x^4y(B-1)^4`, with `S=x(1-B)+(x^2y)^3(B-1)^2` and `x=B/t^2, y=t^3/B`.
  It finds `a=B^6(B-1)^4`, `h=-(B+3)/2`, `j=1`, and `v3=(5B^2-2B-3)/(32B^3)`, which is
  GI3's `omega3` and has residue 0. bo1's object, via a Fraction binomial series of
  `(1-B)^(-4/3)`, has residue `w0^-4 * (-2905/11664)`, which reproduces bo1's number.
- `oracle_c_keller_identity.py` (positive control on a genuine Keller pair) uses
  `Y=y+x+x^2`, `P=x+Y^3+Y^2`, `Q=Y`, and `J=1` in the chart `t=xy, B=x^2y`
  (`dt^dB=-B dx^dy`, `r=6`, `u=B`, `p1=3/B`, `p2=4/B^2`). It reverts `t(W)` by fixed point
  in Laurent-polynomial Fractions and expands `Q` in `W` at fixed `B`. For n=1,2,3,
  `q_(-6-n)'=(n/6)v_n/B` holds exactly: `v3=7B/24` and `q_(-9)'=7/48`. bo1's formula gives
  `1/(24B)`, which does not match `q_(-9)'`. On an actual plane pair with a mate, the
  identity's `v_3` is the reversion coefficient. This decides which formula is correct,
  apart from the residue values.
- The author's two scripts also rerun and match the numbers stated in their `proof.md`.

## Controls and applicability

- The identity needs the actual polynomial mate `Q`: only then is `v_n dB/B` exact in `K`.
  Oracle C confirms this on a real mate. Without a mate the test says nothing.
- Discrimination (reviewed GI3 control, rechecked by hand): with `j=1+lambda(B-1)`, the
  residue is `lambda/6`, so the correct test detects failure. The `h=-2B, j=1` control
  gives `omega3=0`, which shows that GI3 does not replace GI2. Both are consistent here.
- The 3D control does not apply. This packet makes no universal or dimension-free claim;
  it is a coefficient identification on one carrier.

## Dependency closure

Reviewed inputs: the inverse-coefficient identity (second-leading-integral, Luna IPWS),
the GI3 criterion and `j=1` construction (third-leading-integral, Luna Max IPWS, registry
line `C_20260923_ROW8C_GI3_GI7_MARKED_REPAIR`), and the carrier layers `a,b,c2`, which I
re-derived from the actual polynomial. No unreviewed input is used.

## Scope notes and minor defects (non-blocking)

- The author's flag `claimed-exclusion` overstates the result: nothing is excluded. The
  correct label is "refutation of bo1's layer-3 NO / conflict resolved". The status is
  EXACT-COMPUTATION-SCOPED plus this IPWS for the identification.
- The author says bo1's two scripts share the definitional error. That is correct: both
  build `v3` from the same `u*c1` formula, so their agreement is not an independent check.
- The "First gap" (GI3 exactness does not give an all-layer mate) is stated correctly and
  remains OPEN. The author's suggested in-place fix for bo1 is not verified here; only
  the resulting number (0) is.
- The rest of bo1 (controls 2-4) is outside this review and is unaffected.
