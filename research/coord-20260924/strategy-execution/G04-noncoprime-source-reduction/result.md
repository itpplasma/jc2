# G04 — Residual noncoprime source degrees

24 September 2026. Discovery/no-go delimitation; no status edit or promotion.

## MODE / RESULT

**FALSIFY + source-valuation audit.** I found no all-degree contradiction for the stated actual-source class. Two tempting reductions fail at their first bridge: (i) the common divisor of the two coordinate degrees does not divide the pole semigroup of the curve ring; (ii) the global normalizer-derivation condition that would make the full Jacobian control that semigroup is terminal-strength. The existing source theorem reduces the degree pair to a nontrivial common scale times a primitive coprime ratio, but does not bound or remove that scale.

## Frozen inputs

Base checkout: `de4c2a107186eeec260021c83740fa3a409a2290`.

- S08 higher-projection proof/review: `research/coord-20260924/higher-projection-cusp-frame/{proof.md,review-luna-low.md}`; hashes `64609102d8865b746fae33116b4fdd14eb2b739f1a2f7b5692c765878d8f6c6d`, `143a2a22c6d483d38e57fd862ffeb844206d811f14a60756b70a136979b9f394`.
- S08 mixed-fold extension proof/review: `research/coord-20260924/higher-r-folds/{proof.md,review-luna-low.md}`; hashes `e075d5f233cd74d3d8e5f5ed7bd6fb1025f9a68fc71920e357a8411c12f9bb22`, `767de4b9d9c533d9f9227e66dcbd1845eea1276052f3d84cbb437bbbe5d38511`.
- S10 mixed-common-r proof/review: `research/coord-20260924/mixed-common-r/{proof.md,review-luna-low.md}`; hashes `37012be8aac1e9a784cc537e80b6a4306224def139c3f4884866d355876e1b56`, `7f3f41ea43d2576176457d0961179e484af7a72ff1b6b0058dd3d01f905d99fc`.
- T03 result hash: `48c230a321571d9a2985a15ee964013586695c5f3df7509c98c6b2690ec74fd3`; its actual-source degree-invariance conclusion remains conditional pending the fresh Luna review.

## Exact claim and scope

Let `F=(P,Q): A^2 -> A^2` be an actual Keller map, and let `D` be a complete sole-active component of its nonproper divisor with finite birational normalization `nu(t)=(p(t),q(t))`. Sort `d=deg p < N=deg q`, assume neither divides the other and `g=gcd(d,N)>1`, and retain the actual finite-normalizer, branch-separation, and saturated-source contracts used by S08/S10.

S08's reviewed carrier still needs coprime `(r,s)`, its stated simple critical fold/cusp profile and degree bound, plus admission to that carrier. S10's reviewed product needs a common first degree `r`, pairwise-distinct second degrees `s_i`, and `gcd(r,s_i)=1`; its `r>=5` source consumer also needs the full mixed-fold/cusp profile. Neither consumer applies to this component as stated. On their original profile contracts, the source identity `mu-w-sum(delta_i)=1+u>0` remains valid, but supplies no degree or pole-semigroup term.

This note uses T03's curve control only through the exact calculations reproduced below; it does not rely on T03 to exclude any actual source.

The reviewed actual-source exclusions of generic- and special-infinity `(4,6)`, `I=1` profiles remain subtracted at their exact scopes (`docs/results-registry.md`, entries `C_20260923_R6_GENERIC_46_I1_FULL_EXCLUSION` and `C_20260923_R6_SPECIAL_46_I1_EXCLUSION`). This packet neither reopens those cases nor extends them to other intrinsic profiles or degrees.

## What the existing source interface does reduce

At its project `QUOTED-CHECKED` scope, CHAU04-T1 puts all nonproper components in one primitive degree ratio: in a generic source-linear frame with primitive `(r,s)` and `gcd(r,s)=1`, each component has a polynomial parameterization of degrees `(M*r,M*s)`. After factoring a possible degree-`k` polynomial cover through the component's `A^1` normalization, the birational coordinate degrees are `(g*r,g*s)`, with `g=M/k`. Thus the residual class has `d=g*r`, `N=g*s`, `gcd(r,s)=1`, and `r,s>1`. This is a source-side ratio reduction, not a coprime normalization frame. The cited C126/C168–170 and saturation interfaces do not supply an implication `g=1`. See `docs/literature-statements.yaml` (CHAU04-T1), `research/final-assembly-20260921/05-keller-to-divisor-interface.md` §4, and its scoped receipt in `research/coord-20260922/g0-closure-review/review.md`.

## Semigroup attempt and hostile control

For any finite birational `nu`, set `B=C[p,q] subset C[t]` and

    Gamma_infty(B) = { deg_t f(p,q) : 0 != f in B }.

The conductor of the finite birational extension `B subset C[t]` is nonzero. Since `C[t]` is a PID, it contains `h(t) C[t]` for some nonzero `h`. The elements `h(t)t^j in B` have degrees `deg(h)+j`, so `Gamma_infty(B)` contains every sufficiently large integer and has gcd one. Consequently, when `g>1` divides `d,N`, some polynomial in `p,q` must already have degree not divisible by `g`. Divisibility of the *whole* pole semigroup is false before any Keller hypothesis is considered.

The specified control makes this concrete:

    p=t^4,  q=t^6+t,  q^2-p^3=2t^7+t^2.

It has coordinate degrees `(4,6)`, gcd `2`, neither degree divides the other, and a semigroup value `7` not divisible by `2`. It is finite since `t` is integral over `C[p]`. It is birational since `C(t)/C(t^4)` is Galois with group `mu_4`, and the only `zeta in mu_4` fixing `q(t)=t^6+t` is `zeta=1`. Also `q'=6t^5+1` has five simple roots. The control is not an actual Keller source and does not satisfy the higher-r S08 carrier; it refutes only curve-only divisibility or “simple criticality forces a coprime frame” claims.

**Independent exact oracle for this control:** the field-stabilizer argument above proves birationality; separately, the divided differences factor as

    (p(t)-p(z))/(t-z) = (t+z)(t^2+z^2),
    (q(t)-q(z))/(t-z) = sum_(j=0)^5 t^(5-j) z^j + 1.

The second factor is not identically zero on either off-diagonal factor of the first, so their common zero set has no off-diagonal component. Direct expansion independently verifies the degree-seven ring element. These checks validate the curve control only.

## Full-Jacobian valuation audit: exact first gap

On a smooth common model of source and target, let `E` be a boundary divisor dominating `D`, with local coordinates `(u,s)`, `E=(s=0)`. If the finite map from the normalization of `E` to the normalization of `D` is `t=tau(u)`, the restrictions of the pulled-back target coordinates are `pbar(u)=p(tau(u))`, `qbar(u)=q(tau(u))`. The original identity gives exactly

    P_u Q_s - P_s Q_u = kappa (x_u y_s - x_s y_u),

where `x,y` are the original source coordinates as rational functions on that model. In the simplest first-order transverse case

    P=pbar(u)+s A(u)+O(s^2),  Q=qbar(u)+s B(u)+O(s^2),

its coefficient at `s=0` is `pbar'(u)B(u)-A(u)qbar'(u)`. Its order can change by cancellation. The other side is the source volume-form/discrepancy order. The pole degrees `d,N` alone specify neither `A,B`, that cancellation, nor the source-coordinate initial forms.

C126 supplies local branch-orbit separation; C168–170 transport the original marked action and keep the Euler calculation on the original source. S08/S10 therefore provide action, retained-label, and Euler data, but no bound on these transverse jets or on the discrepancy at `E`. **First gap:** prove a dimension-two, source-specific valuation bound connecting the first pole-semigroup value not divisible by `g` to the same missing-prime/residue data while controlling this transverse Jacobian coefficient. No such adapter is present in the cited contracts.

A natural global substitute is also too strong. The Keller identity makes the two target-coordinate derivations polynomial on `C[x,y]`: they are `(Q_y*partial_x-Q_x*partial_y)/kappa` and `(-P_y*partial_x+P_x*partial_y)/kappa`. If one additionally proves that both extend regularly to the entire finite normalization `A` of `C[P,Q]` in `C(x,y)`, the trace-discriminant argument makes the discriminant ideal stable under both target partials, hence the finite normalizer is étale; the connected finite étale cover of `A^2` is trivial. This is a terminal-strength premise, not a weaker proof of the residual class. `docs/control-normalization.md` §6 supplies the conditional implication; its smooth/free three-variable control shows why normality, smoothness, or finite freeness alone does not supply derivation stability. That control is not a plane Keller counterexample.

## Decision record

- **Exact result obtained:** finite birationality forces the pole-degree semigroup to be cofinite, hence gcd one; in the actual Chau frame, the residual degrees are a common scale `g>1` times a primitive coprime ratio. Neither fact bounds `g` or supplies the S08/S10 marked frame.
- **Cheapest falsifier:** `(t^4,t^6+t)` immediately falsifies any proposed curve-only rule that propagates `g|d,N` to every pole-semigroup value. An actual-source version first needs one explicit common-model chart with exact `P,Q,x,y` expansions at the marked missing valuation; degree scanning is not informative before that interface exists.
- **Surviving conditional suffix:** if a lawful coprime target frame and the full S08/S10 profile are independently supplied, their reviewed consumers remain valid at their exact contracts.
- **Non-claims:** no actual Keller counterexample; no proof the residual actual-source class is empty; no use of T03's pending actual-source conclusion; no extension of S08/S10; no JC2 closure.
- **Review handoff:** a fresh independent Luna pass can audit the conductor lemma/control, the local pullback identity and its exact scope, and the claim that global derivation stability is terminal-strength. It should not review a claimed actual-source exclusion, because none is proved here.
- **Next distinct action:** build the missing local adapter from an actual source's marked boundary valuation and prove a strict local order bound without assuming global normalization stability. Until then, the curve-only semigroup route is retired at that exact implication; the actual-source question remains OPEN.
