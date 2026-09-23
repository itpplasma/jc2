# Independent review: all-orders cusp coefficient obstruction

## Frozen inputs

- Base commit: `14136ca10d7b99c485ac3762d5bc8f1f25d84964`.
- Staged binary patch SHA-256: `514c3fa026882af9a5e04f575a73dd3a45a457acb4e222d36f491d7b7a36c6c9` (verified).
- `proof.md` SHA-256: `b0316f7a052f6bb644b14cef7c609eca3b1de85c5818dbb7e24ddbf475493356`.
- Author checker SHA-256: `4e6cb844d10187fa07b7b5df7bde8b508ab233f285535dade0a2b574df5edff2`.
- Independent oracle: `oracle.py`, SHA-256 `2d16ecc66f839d95c576a3ea243eba32cd8965d1e8f0e5e40fcefc93c431acf2`.

## Verdict

**PASS** for the all-orders local formal theorem, with the boundary application restricted to the exact smooth local hypotheses stated below. No invalid bridge occurs in the coefficient proof. The packet supplies no general actual-source adapter or downstream row-8c exclusion.

## Reconstruction

Work in `C[[t,w]]`; the coefficients of the `t` expansion lie in `C[[w]]`. Write

```text
U = w² + t a + t² b + t³ c + O(t⁴)
V = w³ + t d + t² e + t³ h + O(t⁴).
```

Since `J=U_t V_w-U_w V_t` is divisible by `t²`, its `t⁰` coefficient gives `3w²a-2wd=0`, hence `d=3wa/2`. Its `t¹` coefficient is

```text
a d' - a' d + 6w²b - 4we = 3a²/2 + 6w²b - 4we = 0.
```

Evaluation at `w=0` gives `a(0)=0` over `C`; write `a=wA`. Substitution then gives `d=3w²A/2` and `e=3wA²/8+3wb/2`. Thus `a(0)=e(0)=d(0)=d'(0)=0`. Direct expansion gives

```text
[t²]J = a e' - 2a'e + 2b d' - b'd + 9w²c - 6wh,
```

whose value at `w=0` is zero. Higher `t` coefficients cannot enter `[t²]J`. Therefore `(J/t²)(0,0)=0`; in particular `J=t²` times a unit is impossible. This proves the formal result without a degree cutoff.

The hypotheses are genuinely local and strong. For an actual-source use, one needs a smooth surface chart with `M={t=0}`, regular pulled-back outputs, cusp restriction analytically equivalent to `(w²,w³)`, and `dU∧dV=t²·unit·dt∧dw` at the cusp point. A generic divisorial statement `ord_M(dx∧dy)=2` yields this last unit condition only at a point of `M` away from other components of the two-form divisor. If `q` is such a point and the Keller outputs extend there, the identity `dP∧dQ=κ dx∧dy` makes the theorem an actual cusp exclusion on the same smooth source model.

## Actual-source route and consumers

The committed actual-source interface `research/frontier-global-20260920/C/201-actual-keller-source-interface.md` (reviewed in C/202) gives an actual Keller map a smooth completion of the original plane and full boundary. It does **not** mark a particular `M`, give `ord_M(dx∧dy)=2` at a cusp point, or establish the regular cusp restriction required here. The committed row-8c admission note `research/autonomous-20260923/row8c-actual-chart-admission-low/findings.md` still records the marked cable-to-algebraic-boundary identification as OPEN. Its short-stub coordinate theorem is conditional on already having the full stub. This packet does not close that entrance or produce the short stub.

I found no committed consumer whose exact inputs are this smooth cusp chart and pure order-two Jacobian. The closest cusp consumer is `C_20260923_ROW8C_E3_CUSP_INFINITY_TRANSPORT` (`research/autonomous-20260923/row8c-missing-cycle-transport-low/proof.md`): it excludes the specified cuspidal attachment of the separated `(N)/(1,9)` `e=3,o=3` leaf by same-cycle monodromy. It explicitly allows a singular finite normalizer and does not provide this smooth local chart, so the present theorem cannot be substituted into that proof as written.

The closest local hostile control is `C_20260923_ROW8C_FORMAL_KELLER_NONSTUB_CONTROL` (`research/autonomous-20260923/row8c-twoform-boundary-low/proof.md` and its Luna review). It has exact formal Keller data, volume order two and degree `(2,3)`, but the restriction is an immersed **node**, `(c²,c³+ηc)`, not the cusp `(w²,w³)`. It therefore does not falsify this cusp lemma; it does show that the cusp hypothesis cannot be dropped to claim short-stub production for all degree-`(2,3)` restrictions. The three-dimensional normalization control in `docs/control-normalization.md` also lies outside scope: it has no smooth plane boundary chart of the stated kind.

## Behavioral check

`python3 .../review-luna-max/oracle.py` passed in about one second. It uses a separate `Fraction`-valued bivariate coefficient-dictionary expansion, samples 360 rational polynomial jets of transverse degrees `0` through `8`, solves the low-`t` constraints, and checks them by direct Jacobian expansion. A deliberate immersion calibration satisfies the low-`t` constraints but gives `[t²w⁰]J=-1`, as required when the cusp restriction is absent. This finite oracle is corroborative only; the displayed all-orders derivation is decisive. The author's SymPy/Groebner checker at cutoff `N=4` also exits zero, but is not used as the independent oracle.

## Required verdict fields

- **REVIEWED SCOPE:** The formal all-orders implication and its conditional use on a smooth actual-source chart with regular outputs and pure order-two Jacobian at the cusp point.
- **FIRST BAD BRIDGE:** None in the local proof. A transfer from an arbitrary actual row-8c source to those local hypotheses remains unproved.
- **REPLACEMENT ARGUMENT:** None needed.
- **CONDITIONAL SUFFIX THAT SURVIVES:** Any actual-source cusp chart satisfying the stated conditions is excluded; the committed nodal formal control and short-stub theorem survive at their own scopes.
- **UNNECESSARY DEPENDENCIES:** The Groebner checker and finite cutoff are unnecessary for the theorem.
- **NON-CLAIMS:** No admission theorem, short-stub production, exclusion of the nodal control, row-8c cell closure, or JC2 proof follows.
- **REOPENING CONDITION:** Supply a same-source adapter from an actual marked Keller boundary point to the smooth local coordinates, regular outputs, cusp restriction, and unit quotient `J/t²`; then apply the lemma at that point.
