# Independent topology/source audit: uniform trigonal nodal quotient

Date: 2026-09-24. This review audits §§4–5 of the frozen candidate. Algebraic §§1–3 are treated as a conditional lemma, as assigned. No proof, graph, PLAN, or Git state was changed.

## Verdict

**INDEPENDENT-PASS-WITH-SCOPE, conditional on §§1–3 and on the cited reviewed source contracts.** I found no invalid bridge in the contact-to-node quotient, marked transport, sole-active r=3 source admission, or the saturated Euler contradiction. The scope is exactly the candidate's sole-active trigonal sector with its stated coprime finite-birational normalization and the actual-source interfaces below. This is not an unrestricted JC2 conclusion.

## Frozen inputs and source verification

The candidate proof SHA-256 is `d1ada349b903a29f4111b323d74453bdce589ec247346c59b9472db91675bb78`, matching the assignment and `freeze.json`. Frozen base is `f1911d2ffbfff5848133ab08b5ece90c9b4b7866`. Every entry in `sources.sha256` verified with `sha256sum -c`; the source set includes the exact SA7/CB proof and review, unbounded nodal all-action theorem and Luna review, C/258–259 deformation and review, and the two local-factor/saturation proofs and reviews. The workspace contains unrelated untracked research files; none was modified.

## Contact-to-node quotient in one F3 frame

For each isolated contact, the two colliding normalization sheets form a pair disk separated from the third sheet. In its based pair frame the local braid is a positive or negative power `sigma^(2n)`; the external connector conjugates this into the chosen common F3 fibre frame. A sufficiently small generic perturbation splits the order-n zero of the pair difference into n simple zeros. Since B2 is cyclic, their ordered product is the same boundary braid `sigma^(2n)`. Keeping one connector and the same fibre frame means no third-strand conjugation is introduced at the replacement.

The original van Kampen relations are the fixed relations of the boundary braid `gamma sigma^(2n) gamma^-1`. The nearby n nodes impose the based branch commutator `[r,s]=1` for the two branches in that pair frame. The Artin action of `sigma^2` is inner conjugation on the pair subgroup by `rs` (up to convention) and fixes the third generator. Imposing `[r,s]=1` makes that pair action trivial; conjugating by the already fixed `gamma` makes the entire conjugated action trivial in the same fibre basis. It therefore implies all fixed relations of `gamma sigma^(2n) gamma^-1`. Conversely, the new presentation is exactly the old presentation plus these node commutators: the old higher-contact relators remain valid after adding them, and all other braid relations are unchanged. Thus (6) is the correct full affine van Kampen quotient, induced by identity on the common F3. This step does not claim that the old higher-contact relator by itself implies branch commutation.

Distinct contact values can be isolated in disjoint x-disks: two pair collisions in one cubic fibre would share a sheet and create a triple point; a collision at an endpoint would add a preimage to its isolated cusp image. Local pair disks avoid the third point. The degree-bounded deformation and fixed coprime degree keep the infinity braid fixed. Outside these disks the discriminant and stems vary without crossings. The marked ambient isotopy in C/258–259 transports both cusp subgroup inclusions and the positive generic meridian. Since all stems are fixed before quotienting, the quotient preserves the corresponding cusp subgroup images and generic meridian in that frame.

## Actual-source admission for every sole-active r=3 curve

The reviewed CB contract applies to an actual plane Keller source with one active component whose normalization projection has degree three. The cubic map has total finite ramification two. CB excludes: a single order-three critical point; a smooth vertical tangency; a multibranch critical fibre (the local group would be the transitive full fibre image, while distinct actual branch factors have disjoint nonempty supports); and a third branch entering either critical endpoint. The surviving two critical fibres therefore give distinct isolated unibranch multiplicity-two points. Their local plane germs are `(2,n)` with odd n, equivalently `A_(2a)` and `A_(2b)` for positive a,b. Every other singular point is over an unramified normalization point; triple points are excluded by the same fibre argument, leaving only contacts of two smooth branches.

An affine source parameter change and target coordinate changes normalize the cubic to `p=t^3+t^2`. Subtracting a polynomial in p preserves the image curve and removes all q-terms of degree divisible by three. The reviewed all-coordinate meridian-generation bound rules out residual degree below three; birationality rules out q in C[p]. Thus the resulting degree s is greater than three and coprime to three, the exact algebraic carrier assumed by the conditional §§1–4. These are lawful coordinate changes of the original source curve; no source is asserted for the auxiliary deformation.

At every two-branch contact, the actual finite-normalizer branch-factor contract gives disjoint supports for the two branch factors. Their meridians belong to those factors, so they commute in the source permutation action. This includes higher-order contacts; it does not rely on the contacts being nodes. Inactive components have trivial generic inertia, so the action factors through the complement of the sole active component and remains transitive. The reviewed source contract retains the same finite normalizer and includes all index-one missing primes in the saturated etale locus.

## FF action inequality and Euler contradiction

The reviewed C/244–245/C/258–260 consequence applies to every transitive finite action on the deformed nodal full complement. In its one common fibre frame, let `K0=<D,B>`, `K1=<B,C0>`, with `G=<K0,K1>`, and let `W=supp(rho(B))`. Then `W` is contained in both `supp(rho(K_i))`; transitivity and generation give `supp(rho(K0)) union supp(rho(K1))=Omega`. The union bound yields

```text
(mu-|W|) - delta_0 - delta_1 <= 0.
```

The original actual source action factors through the quotient from the previous section. Its image, transitivity, generic meridian support, and cusp subgroup images are preserved, so this inequality applies to that same source action.

On the original finite normalizer, the reviewed saturation has `chi_c(U)=1+u`, with u the index-one missing primes. The branch-supported local factor count gives nonnegative defects, including zero defect for each smooth branch at any contact. Its exact source ledger is `w + sum_p delta_p = mu-1-u`. Restricting the sum to the two endpoint cusps gives

```text
(mu-w)-delta_0-delta_1 = 1+u > 0,
```

contradicting the action inequality. The ledger is evaluated on the original source and divisor; no Euler characteristic or Keller realization is assigned to the deformed nodal curve.

## Scope and surviving result

Conditional on the author proof of §§1–3, the topology/source suffix excludes every actual sole-active degree-three projection curve admitted by CB, at arbitrary q-degree and contact orders, provided the cited saturated source contract applies. It allows inactive components and does not assume residue degree one or smoothness of the normalizer. It does not close multiple active support, projection degree at least four, or unrestricted JC2.

No topology/source defect remains to repair. If the algebraic lemma is changed, this review must be reopened at the exact §§1–3 interface; if the actual-source boundary, branch-factor, or CB hypotheses change, reopen the source composition.
