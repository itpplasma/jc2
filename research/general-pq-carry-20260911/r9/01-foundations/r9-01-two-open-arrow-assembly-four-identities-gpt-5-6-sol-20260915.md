# R9/01 audited two-open-arrow assembly and four identities

Status: AUTHOR PROOF of the logical assembly implication, relative to the reviewed/quoted foundations named below and to the two explicitly OPEN universal hypotheses H9 and H10. This file does **not** prove H9 or H10 and does not promote repository status.

Base main SHA: `2eee20e8262c66033c8242ba76061f175d71436d`.
Worker branch: `worker/r9-01-foundations-20260915`.

## 1. Exact terminal statement

Assume the following two universal statements, with no weakening of their complete-pair requirements.

### H9 — universal adapted-collapse conclusion (OPEN research input)

For every marked H6 corner `c`, every coprime `1<m<n`, and every point of the **complete translated marked system** `U_tr(c;m,n)` supplied by the reviewed H6 -> R7 bridge -> U1 chain with `kappa!=0`, the universal adapted-collapse alternative required by packet `packets/r3-h9-universal-pole-lemma.md` holds for that same complete pair. Every source-germ/exit operation in the alternative preserves the endpoint and inverse source marks; no F-only necessary test is substituted for this conclusion.

This is exactly the open content described in `docs/jc2-assembly.md`: the existing reviewed H9 node proves several source-face/cone/contact consequences but explicitly leaves the universal `AS(c;E_-)`/adapted-collapse producer open.

### H10 — universal complete residual exclusion (OPEN research input)

Under the H9 alternative, for every such marked corner and coprime `(m,n)`, the **complete** U1/R7 marked residual system has no solution with `kappa!=0`. The conclusion uses all middle rows, both endpoint reconstructions, whole-G membership and all inverse source marks; no fixed H5/B16 subsystem or leading-order prefix is substituted.

This is exactly the terminal claim of packet `packets/r3-h10-universal-endgame.md`. The current reviewed H10 node contains necessary conditions and scoped consumers only; its graph boundary explicitly says universal residual emptiness remains OPEN.

### Assembly theorem

Under H9 and H10, the original unrestricted plane JC2 target in `docs/target.md` holds: for every `P,Q in C[x,y]` with `P_x Q_y-P_y Q_x=kappa in C*`, there exist `g1,g2 in C[r,s]` satisfying separately

`g1(P,Q)=x`,
`g2(P,Q)=y`,
`P(g1,g2)=r`,
`Q(g1,g2)=s`.

There are no other research hypotheses.

## 2. Proof: contradiction on a B-minimal witness

Assume, for contradiction, that the original target fails for some polynomial Keller pair. Equivalently there is a polynomial Keller pair which is not a polynomial automorphism.

By `r9-01-front-end-bminimal-common-power-gpt-5-6-sol-20260915.md`, choose a counterexample attaining the least positive degree gcd `B`. The reviewed H6/GGV preparation gives a standard B-minimal polynomial `(m,n)`-pair with `1<m<n`, `gcd(m,n)=1`, rectangles, strict upper successor and its **actual** starting corner. The preparation consists of recorded invertible operations and therefore preserves nonautomorphy and nonzero Keller constant. No degree-sum minimization occurs and no pre-preparation corner is transported by fiat.

At its actual starting corner, the native common-power statement is proved directly in the front-end note from homogeneity, the vanishing leading bracket and `gcd(m,n)=1`. Thus the prepared witness meets the reviewed H6 starting-face contract without an extra common-power hypothesis.

Now apply `r9-01-same-pair-coverage-lemma-gpt-5-6-sol-20260915.md`. The **same prepared polynomial pair** passes through:

1. the reviewed H6 exact exponent chart with inverse source marking;
2. the reviewed fixed source translation of the R7 bridge, whose triangular binomial inverse recovers every original coefficient and zero stratum;
3. the reviewed U1 high/low projection theorem and complete moment pairing.

The result is one point of `U_tr(c;m,n)` for its actual marked corner `c`, with

`J_(u,t)(F,G)=-h*kappa*t^(rho-h-1)`

and hence the same nonzero source `kappa`. Every negative, zero and positive residual row in the complete U1 window is retained. Neither endpoint belongs to an independently chosen local completion.

H9 therefore applies to this actual marked point and supplies its adapted-collapse alternative without changing the pair or dropping marks. H10 then applies to that same complete marked residual system and says no such point with `kappa!=0` exists. This contradicts the point just constructed.

Hence no polynomial Keller counterexample exists.

Notice what did **not** enter this contradiction: no degree bound, no B16 assumption, no alpha=1 assumption, no small-corner table, no eigenform multiplicity bound, no Corollary 7.13 classification, no finite residual computation, no old narrow-chart descent, and no unregistered R8 theorem. The quantifiers are unrestricted because H9/H10 themselves quantify over every marked H6 corner and every coprime `(m,n)`.

## 3. From no counterexample to the four polynomial identities

Fix an arbitrary `P,Q in C[x,y]` with constant nonzero Jacobian. The previous section shows it cannot be a nonautomorphism. Therefore the polynomial map

`F:A^2 -> A^2`, `F(x,y)=(P(x,y),Q(x,y))`

is a polynomial automorphism.

To make all four identities explicit rather than hide them in the word automorphism, let

`Phi:C[r,s] -> C[x,y]`, `Phi(r)=P`, `Phi(s)=Q`.

For a polynomial automorphism, `Phi` is a polynomial-ring isomorphism. Let `Psi=Phi^(-1)` and define

`g1(r,s)=Psi(x)`, `g2(r,s)=Psi(y)`.

Then `Phi o Psi=id` on `C[x,y]` gives, separately,

`g1(P(x,y),Q(x,y))=x`,
`g2(P(x,y),Q(x,y))=y`.

Likewise `Psi o Phi=id` on `C[r,s]` gives

`P(g1(r,s),g2(r,s))=r`,
`Q(g1(r,s),g2(r,s))=s`.

Thus the exact four equations of `docs/target.md` hold.

There is an independent reviewed suffix confirming this polynomial-descent step. `docs/proof.md`, Theorem 2, proves `C[x,y] intersect C(P,Q)=C[P,Q]` and proves all four identities whenever `mu=[C(x,y):C(P,Q)]=1`; `finite-packet-and-suffix-independent-review.md` independently PASSed that theorem and the affine inverse-transport directions. An automorphism has `x,y in C[P,Q]`, hence `mu=1`, so that reviewed theorem is an independent verification of the same endpoint. Importantly, `mu=1` is **derived after** counterexamples have been excluded; it is not a third open hypothesis.

## 4. Affine preparation does not hide inverse identities

For completeness, suppose a prepared representative was written

`F'=T o F o U`

with affine polynomial automorphisms `U,T`. If `G'` is a two-sided polynomial inverse of `F'`, then the inverse of the original map is

`G=U o G' o T`.

Both compositions are immediate:

`G o F = U o G' o F' o U^(-1)=id`,
`F o G = T^(-1) o F' o G' o T=id`.

The preregistered checker `check_r9_01_foundations_exact_substitutions.py` independently tested this orientation on a nonlinear polynomial automorphism with nontrivial affine source/target changes and checked both compositions. This finite check supplements, but does not replace, the algebraic proof.

## 5. Why there are exactly two OPEN research arrows

After removing optional narrowing information, the dependency chain is:

`counterexample`
` -> B-minimal prepared standard witness`                         [well-ordering + reviewed GGV/H6]
` -> actual starting corner/common-power face`                    [reviewed starting-corner import + common-power proof here]
` -> exact marked H6 Laurent pair`                                [reviewed]
` -> translated constant polar endpoint + inverse source marks`   [reviewed R7 bridge]
` -> complete U1 two-ended normal form/residual moments`           [reviewed]
` -> adapted collapse`                                             [H9: OPEN]
` -> complete residual contradiction`                              [H10: OPEN]
` -> no counterexample`
` -> all four polynomial inverse identities`                       [proved here; independently reviewed suffix available].

Every other statement is either proved in this lane, already independently reviewed at the consumed scope, or an external GGV theorem whose applicability was independently audited in the H6 review. The unreviewed R8 assembly/R2 notes are not premises.

## 6. Falsifier audit

The implication above would fail if any of the following occurred:

- GGV preparation required degree-sum rather than B-minimality: the H6 review explicitly checks degree-gcd minimality.
- preparation changed a counterexample into an automorphism: explicit inverse transport rules this out.
- the starting corner were replaced by `T`: it is not; the actual corner is carried separately.
- H6 source membership were weakened to deck invariance: the exact inverse exponent cone is retained.
- the translated endpoint discarded source zeros/support: the triangular binomial inverse retains them.
- U1 used only a finite prefix or generic rank: its reviewed theorem is complete and rank-stratified.
- H9 changed the pair or dropped endpoint/source marks: the H9 hypothesis stated above forbids that.
- H10 consumed a fixed H5/B16 system instead of the complete pair: the H10 hypothesis stated above forbids that.
- the final inverse supplied one composition only: section 3 derives all four separately.

No such failure appears in the reviewed-foundation chain. The remaining mathematical uncertainty is exactly whether H9 and H10 are true.

## PERSISTENCE DECISION

FOLLOW THROUGH. Reason: the conditional terminal theorem is complete with exactly H9 and H10 open and no third research assumption. Next executable step: publish the minimal dependency ledger, review/registration proposal and an adversarial final audit against current branch/main state; if that audit reveals a hidden premise, pivot and repair it rather than promoting this theorem.
