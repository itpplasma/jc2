# Independent Luna Low audit: G04 noncoprime source reduction

## Freeze and provenance

- Base commit: `de4c2a107186eeec260021c83740fa3a409a2290`; checkout `HEAD` matches.
- Candidate SHA-256: `b0bd6b19bf0b111aace4e58b62fd9f72e7677ff033693aeba61c2ba6e4c3aea9`; recomputed and matches `review-freeze.json`.
- Exact new-file patch SHA-256: `20939c68c18065746764b36419b35b2716e3246d169ec20e83695231d0b950c0`; recomputed by the listed `git diff --no-index --binary /dev/null` procedure and matches.
- Freeze manifest SHA-256: `743d880caaea0e1730e4604e874d90055bc7b620991bf9e2ec02def3877ce000`.
- S08 higher-projection proof/review: `64609102d8865b746fae33116b4fdd14eb2b739f1a2f7b5692c765878d8f6c6d` / `143a2a22c6d483d38e57fd862ffeb844206d811f14a60756b70a136979b9f394` (both match).
- S08 mixed-fold extension proof/review: `e075d5f233cd74d3d8e5f5ed7bd6fb1025f9a68fc71920e357a8411c12f9bb22` / `767de4b9d9c533d9f9227e66dcbd1845eea1276052f3d84cbb437bbbe5d38511` (both match).
- S10 mixed-common-r proof/review: `37012be8aac1e9a784cc537e80b6a4306224def139c3f4884866d355876e1b56` / `7f3f41ea43d2576176457d0961179e484af7a72ff1b6b0058dd3d01f905d99fc` (both match).
- T03 result SHA-256 matches `48c230a321571d9a2985a15ee964013586695c5f3df7509c98c6b2690ec74fd3`. T03's actual-source adapter conclusion is marked pending in its result and is not used here.

## Verdict

**PASS WITH SCOPE.** G04 correctly establishes a curve-level pole-semigroup obstruction to the proposed divisibility shortcut and identifies the missing source-specific adapter. It does not establish an actual-source exclusion, a coprime source frame, or JC2.

## Reviewed scope

The audited claims are the conductor/cofinite-semigroup argument, the exact `(t^4,t^6+t)` curve control and divided-difference birationality check, the pulled-back full-Jacobian identity and first transverse coefficient, the terminal strength of global simultaneous derivation stability, and the precise S08/S10 and `(4,6), I=1` subtractions.

## Evidence and audit

### 1. Conductor and pole-degree semigroup

For finite birational `B=C[p,q] subset C[t]`, the normalization `C[t]` is a finite `B`-module. The conductor `{a in B : a C[t] subset B}` is a nonzero ideal of `C[t]` (equivalently, the annihilator of the finite torsion module `C[t]/B`); since `C[t]` is a PID it contains a nonzero `h(t)C[t]`. Thus every `h(t)t^j` lies in `B`, and their degrees are `deg h+j`. This proves that `Gamma_infty(B)` contains every sufficiently large integer and has gcd one. In particular, if `g>1` divides `deg p` and `deg q`, it cannot divide every degree in `B`; this is a conclusion about the entire ring semigroup, not about one selected expression.

### 2. Exact hostile curve and birationality

For `p=t^4`, `q=t^6+t`, the degrees are `(4,6)`, neither divides the other, and their gcd is `2`. The identity `q^2-p^3=2t^7+t^2` gives a semigroup value of degree `7`. Finiteness follows because `t` is integral over `C[p]`. For the field-stabilizer check, an automorphism of `C(t)/C(t^4)` has `t -> zeta t` with `zeta^4=1`; fixing `t^6+t` implies both `zeta^6=1` and `zeta=1`, so the stabilizer is trivial and `C(p,q)=C(t)`.

The divided-difference oracle is also valid. The first quotient factors as `(t+z)(t^2+z^2)`, whose three irreducible factors are the off-diagonal candidate components. The second quotient is `sum_(j=0)^5 t^(5-j)z^j+1`. On `z=-t` its value is `1`; on `z=it` and `z=-it` it is a nonzero polynomial (its degree-five homogeneous sum is nonzero), so none of the three lines is a common component. Therefore the common zero set has no off-diagonal curve component, independently confirming generic injectivity and birationality. Also `q'=6t^5+1` has five simple roots, since it has no common root with `q''=30t^4`.

This is a finite birational curve control, not a Keller map or an admitted S08/S10 source. It falsifies only a curve-only implication from coordinate-degree gcd to divisibility of all pole degrees, and the claim that simple projection criticality by itself supplies a coprime frame.

### 3. Full Jacobian pullback and transverse data

Pullback of the source identity `dP wedge dQ = kappa dx wedge dy` to a smooth common model gives the displayed identity of rational two-forms. In local coordinates `(u,s)` with boundary `s=0`, if
`P=pbar(u)+sA(u)+O(s^2)` and `Q=qbar(u)+sB(u)+O(s^2)`, then the coefficient of `du wedge ds` at `s=0` on the left is exactly `pbar'(u)B(u)-A(u)qbar'(u)`. It can vanish by cancellation or have an order depending on the transverse jets. The pole degrees of `pbar,qbar` alone determine neither this coefficient nor the order of the source two-form `dx wedge dy` (which also depends on the source-coordinate poles and discrepancy). G04 does not presume those target coordinates are pole-free or that a coprime source frame exists.

The surviving conditional claim is the pulled-back full-Jacobian identity itself. The proposed first local gap is accurately located: an actual-source valuation estimate must relate its transverse coefficient/source volume order and marked missing-prime data to the first semigroup degree outside `g Z`. No such estimate follows from C126/C168–170 or the cited S08/S10 Euler/action contracts.

### 4. Global derivation stability is terminal strength

The inverse-Jacobian formulas do make the two target-coordinate derivations polynomial on the original `C[x,y]`. That does not make them regular on the finite normalization `A` of `C[P,Q]` in `C(x,y)`. As recorded in `docs/control-normalization.md` §6, assuming that **both** derivations preserve all of `A` makes the discriminant ideal stable under both base partial derivatives; in characteristic zero every nonzero differential-stable ideal of `C[P,Q]` is the unit ideal. The finite normalizer is then etale, and connectedness of `A^2` makes the finite cover trivial. This conditional theorem is sound at its stated hypotheses and already forces invertibility. It is therefore terminal-strength input, not an intermediate consequence of the pole-degree data. The smooth finite-free three-variable control in §§1–6 demonstrates that regularity, smoothness, normality, and finite freeness alone do not provide the missing derivation stability; it is not a plane Keller counterexample.

### 5. Source theorem and exclusions retained at exact scope

CHAU04-T1 is recorded as `QUOTED-CHECKED` with its Keller and reduced-degree hypotheses. In its lawful primitive frame `(r,s)`, each nonproper component has a polynomial parameterization of degrees `(M r,M s)`. Factoring that parameterization through the component's `A^1` normalization by a polynomial map of degree `k` gives birational degrees `(M r/k,M s/k)`; since `r,s` are coprime, their common gcd is the integer scale `M/k`. Thus this theorem reduces the ratio to a primitive pair times a common scale; it does not show that the birational component itself has coprime degrees, nor that the scale is one.

The cited S08 proof/review still require its coprime `(r,s)` frame, stated simple-critical fold/cusp and contact profile, degree bound, and original-source admission contracts. Its mixed-fold extension removes only the stated restriction on smooth folds. S10 still requires a common first degree, pairwise-distinct second degrees and componentwise coprimality; its source consumer has its additional mixed-fold/cusp profile and degree conditions. None accepts the G04 `g>1` component merely from the primitive-ratio reduction. The source identity `mu-w-sum(delta_i)=1+u>0` survives on the cited profiles but creates no missing degree or pole-semigroup bound.

The generic-infinity and special-infinity `(4,6), I=1` source classes are subtracted only at their registered full scopes (`C_20260923_R6_GENERIC_46_I1_FULL_EXCLUSION` and `C_20260923_R6_SPECIAL_46_I1_EXCLUSION`). These are actual-source exclusions for those stated profiles. They do not subtract all `(4,6)` curves, arbitrary intrinsic profiles, `I>=2`, or the general noncoprime class.

## First bad bridge

No invalid bridge is asserted in G04's stated no-go result. The tempting unsupported bridge is explicitly rejected: curve-level semigroup cofiniteness plus the displayed degree gcd does not yield a source-valuation contradiction; the Jacobian's first transverse coefficient and source volume order are not controlled by those degrees. A global replacement premise (simultaneous derivation stability on the entire finite normalization) implies the terminal conclusion.

## Conditional suffix that survives

- The conductor argument and hostile curve control are unconditional curve statements.
- If an actual component independently satisfies every S08 or S10 hypothesis, those reviewed consumers remain available exactly as written.
- The two reviewed `(4,6), I=1` exclusions remain valid within their registered source contracts.
- The full-Jacobian identity remains valid on a suitable common model, but it supplies no bound on the unknown transverse order by itself.

## Non-claims and precise no-go scope

No actual Keller source in the residual class is produced or excluded. No claim says every actual source has the listed noncoprime degree pattern. No target automorphism, source-coordinate change, or absence of target poles is inferred. The no-go retires only the curve-only implication `g | deg(p),deg(q) => g divides every pole-semigroup value`, and the source-reduction route that would use it without a new local adapter. S08/S10 are not broadened; unrestricted JC2 remains open.

## Reopening condition

Reopen the local route with a proved actual-source common-model estimate controlling the transverse Jacobian coefficient and source volume/discrepancy at the marked missing valuation. A global derivation route needs a genuinely weaker producer than preservation of the full finite normalization by both target derivations, since that premise already implies invertibility.
