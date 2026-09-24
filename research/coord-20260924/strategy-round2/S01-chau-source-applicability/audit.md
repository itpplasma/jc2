# Chau 2004 source-applicability audit

Date: 24 September 2026. Evidence base: checkout `de4c2a107186eeec260021c83740fa3a409a2290`.

## Finding

`CHAU04-T1` is directly confirmed in the local primary PDF, *Note on the Jacobian condition and the non-proper value set*, Ann. Polon. Math. 84 (2004), 203–210, Theorem 1, journal pp. 203–204. In one fixed target frame `(u,v)=(P,Q)`, every irreducible component of the nonproper set of the same Keller map has a polynomial parametrization with degree pair `(m d,m e)` and leading coefficients `(A,B)`, where `deg P=K d`, `deg Q=K e`, `gcd(d,e)=1`, and `m` can depend on the component. Thus every component has the same degree ratio `d/e` and the same reparametrization-invariant leading scalar `b^d/a^e=B^d/A^e`.

Under the stated common-frame and A1-normalization hypotheses, this immediately makes the following complete-source carriers impossible:

* A union of two or more components with normalization degree pairs `(3,s_i)` for pairwise distinct `s_i`.
* A same-type union with degree pair `(r,s)` and pairwise distinct weighted leading constants `kappa_i=b_i^r/a_i^s` in the reviewed R_k convention.
* The exact R4–R5 carrier `D union D'` in `research/coord-20260924/r4-r5-coverage/proof.md`: `D: v^2=u^3` has normalization degrees `(2,3)`, while `deg(u|D'^nu)=5`; Chau forces `deg(v|D'^nu)=15/2`.

For a proposed common-frame union with component pairs `(3,4)` and `(4,5)` (the T04/G13 carrier named by the coordinator), the ratios `3/4` and `4/5` likewise cannot both equal the source ratio. These are carrier-specific exclusions, not a proof of JC2.

## Primary-source check

The 2004 PDF has eight journal pages. On p. 203 the theorem states the Keller and degree hypotheses and defines the common coefficients by `P=A y^(K d)+...`, `Q=B y^(K e)+...`. On p. 204, equation (2) gives each component a parametrization with leading terms `A xi^(m d)` and `B xi^(m e)`. The proof on pp. 208–209 constructs that parametrization from each dicritical series and rescales its parameter to those same `A,B`. This establishes the common frame: the map's target coordinates `(u,v)` are fixed throughout, and only the source parameter of each component is rescaled.

The p. 204 display also says that `d,e,B^d/A^e` are unchanged by right (source) automorphisms. More directly, equation (2) gives the component invariant without any further source claim: if a component has leading coefficients `(a,b)` and degrees `(m d,m e)`, then `b^d/a^e` is unchanged under `xi -> c xi`; after Chau's normalization it equals `B^d/A^e` for every component.

**Coefficient caution.** The scan of p. 204 confirms an internal coefficient-direction mismatch in the displayed Corollary 1, Corollary 2, and final leading-homogeneous relation, relative to equation (2). For example, substituting `u=A xi^(m d)`, `v=B xi^(m e)` gives the leading relation `B^d u^e-A^e v^d=0`, whereas the printed Corollary 1 uses `A^e u^e-B^d v^d`; the printed Puiseux coefficient and last homogeneous relation have the same direction issue. The registry transcriptions `CHAU04-C1`, `CHAU04-C2`, and `CHAU04-LEAD` repeat those displayed coefficients. This audit does not use those coefficients. The component degree ratio and shared scalar above follow from Theorem 1's own parametrization and are unaffected by the mismatch.

The arXiv 0710.5212 copy independently restates in its Introduction, p. 2, that each component has a polynomial parametrization with `deg p/deg q=deg P/deg Q`; it attributes this to Chau's 1999/2004 work. It is corroboration, not needed for the adapter.

## Adapter proof

First make Chau's source-coordinate hypothesis hold simultaneously. The top homogeneous forms of `P` and `Q` are nonzero. Choose one direction where neither vanishes and use it as the `y` direction. Then `deg_y P=deg P` and `deg_y Q=deg Q`. This is one linear source automorphism: it preserves the target pair and its nonzero constant Jacobian up to a nonzero scalar. No component receives a separate target-coordinate change. Set `d/e=deg P/deg Q` in lowest terms.

Let `Gamma_i` be one of the proposed components and let its finite birational A1 normalization be `nu_i(t)=(p_i(t),q_i(t))`, with positive degrees `(a_i,b_i)`. Any nonconstant polynomial parametrization `theta_i:A1_xi -> Gamma_i` supplied by Chau is dominant and lifts uniquely through the normalization, because `A1_xi` is normal. The lift is a nonconstant morphism `h_i:A1_xi -> A1_t`, hence a polynomial. Thus `theta_i=nu_i o h_i`, and both coordinate degrees are multiplied by the same `n_i=deg h_i`:

```text
deg(theta_i,u) = n_i a_i,       deg(theta_i,v) = n_i b_i.
```

Chau's Theorem 1 therefore implies `a_i/b_i=d/e` for every component. In addition, writing the leading coefficients of `p_i,q_i` as `alpha_i,beta_i`, the scalar `beta_i^d/alpha_i^e` is invariant under the lift's leading rescaling: the exponent of its leading coefficient cancels because `b_i d-a_i e=0`. Chau's normalized form makes that scalar `B^d/A^e`, common to all components.

For mixed trigonal components, `a_i/b_i=3/s_i`; pairwise distinct `s_i` contradict the common ratio. For same-type components `(r,s)`, the common scalar is exactly `kappa_i=beta_i^r/alpha_i^s`; pairwise distinct `kappa_i` contradict Chau's common scalar. These arguments exclude the whole listed union as the complete nonproper set of one Keller map. The mixed proof's topological product statement does not depend on that source conclusion.

For the R4–R5 carrier, the primary-source application needs only the degree ratio. The equation `v^2=u^3` gives a proper normalization with `(deg u,deg v)=(2,3)`, so Chau fixes the common ratio at `2/3`. On `D'^nu`, let `b=deg(v|D'^nu)`. If `b=0`, Chau is already contradicted; if `b>0`, the ratio gives `5/b=2/3`, hence `b=15/2`, impossible. A possibly multiple-cover Chau parametrization cannot fix this: it lifts through `D'^nu` and multiplies `5` and `b` by the same integer. The review states `deg u=2` on the cusp and `deg u=5` on D' (review §Audit, paragraph 1); its parenthetical `(t^3,t^2)` appears in the reverse order from conventional `(u,v)` notation, so I rely on the equation and the explicit degree statement.

## Scope, status, and value

* **Validity:** The primary theorem and the normalization adapter have no unsupported bridge for components in one common target frame with A1 normalization. The R4–R5 application is exact under the source packet's stated complete-support hypotheses. A separate target automorphism applied to each component would destroy the common-frame premise and cannot be used to compare constants; a single common target automorphism gives a new Keller pair to which Chau still applies.
* **Evidence status:** Theorem 1 is `QUOTED-CHECKED`. The normalization factorization and union exclusions here are an explicit elementary `AUTHOR-PROOF` adapter for the stated carriers, not a graph promotion or independent review of the topological packets. The current graph records the mixed and same-type topology/source packets as `INDEPENDENT-PASS-WITH-SCOPE`; their scope does not account for this literature no-go.
* **Novelty:** The degree ratio and shared scalar are already in Chau 2004. Applying them to these multi-component carriers is a short source-impossibility consequence; it is not a new JC2 theorem. In particular, it retires the actual-Keller-source use of distinct-slope mixed trigonal unions and distinct-`kappa` same-type unions. The R4–R5 geometric fork is also empty as an original Keller-source carrier, even though its conditional surface/fibre arguments can remain correct.
* **Nearby registry item:** `R19_DEGREE_RATIO_OBSTRUCTION` is still recorded `AUTHOR-PROOF` with review pending. This audit confirms the primary degree-ratio input and gives an A1-normalization factorization, but it does not review R19's separate Newton-face/escaping-branch adapter or its conditional `H-gen` bridge. The multicomponent exclusions here need neither.
* **Useful topology:** The mixed theorem's generic-translate deletion isomorphism and labelled component meridians remain a source-independent complement-topology result for those curves and finite actions on their complement. The R_k product theorem for transverse same-type distinct-`kappa` curves also remains topological. The arbitrary-contact all-source reductions can be useful for other finite covers satisfying their branch-separation contract, but they have no actual Keller instance with the stated Chau-forbidden complete support. The sole-active trigonal exclusion remains useful for a single active component with other decorations outside these ruled-out exact union classes.
* **First unsupported bridge:** None in the direct source adapter. Any use of the p. 204 Corollary coefficient formulas or `CHAU04-LEAD` as transcribed needs correction/checking; they are unnecessary here. Any application to curves only individually normalized in different target frames is unsupported.

## Relevant proof-graph context

`proof_context.py` returns `C_20260924_MIXED_TRIGONAL_MARKED_PRODUCT_EXCLUSION` and `C_20260924_TRIGONAL_UNION_ALL_MUTUAL_CONTACT_EXCLUSION` as `INDEPENDENT-PASS-WITH-SCOPE`. The same-type chain includes `C_20260924_COPRIME_UNION_ARBITRARY_FINITE_CONTACT_REDUCTION` and `C_20260924_COPRIME_UNION_SMOOTH_CONTACT_SOURCE_REDUCTION`; the mixed chain includes `C_20260921_BRANCH_PRODUCT_RETAINED_TRANSPORT`, `C_20260921_MISSING_BRANCH_SEPARATION`, `C_20260924_R7_SOLE_ACTIVE_TRIGONAL_UNIFORM_EXCLUSION`, and `C_20260921_COMPLEX_TWO_CUSP_TRIGONAL_EXCLUSION`. These reviewed geometric/source interfaces remain scoped as recorded; Chau makes the exact multi-component degree carriers empty before those source consumers are needed.
