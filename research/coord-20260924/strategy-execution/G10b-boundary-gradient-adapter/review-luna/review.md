# Independent review of G10b: boundary gradient and Le–Weber adapter

**Verdict: PASS WITH SCOPE.** The packet’s necessary conditions follow for an actual polynomial Keller pair at the stated divisor scope. I found no unsupported bridge in the claimed profile. The derivative intersection and Le–Weber arguments do not exclude the residual profile; G09 and JC2 remain open.

## Frozen inputs and provenance

The candidate base `45e9c87031288f1df488004c6b0672006b9b62c4` and context commit `e6fb098a5fe70c4ef5fcb75f86e20593569e0a4b` both resolve. The review checkout is a descendant of the context commit. The candidate result hash matches `22be379e76a0c4d072625cd0c62411e20a535507aceb36812cb585a09db97e07`; the frozen patch hash matches `b40043969a9a10ca8986e9341175660a71cd4728cb7ed4d0a264b59fd95710f6`. The patch is a new-file patch absent at the base; reconstructing its added lines gives the candidate byte-for-byte and the same candidate hash.

All eleven theorem/review/checker and literature-registry entries in `inputs`, the external primary PDF `literature/le-weber-1994.pdf` (SHA256 `a12ff5c987b2a9a6993959a610ef64b9f7cb30345773d815e8bd9854f9b93d82`), and the frozen `docs/agent/mathematical-contract.md` context hash match. The frozen `PLAN.md` hash also matches the current checkout, but it does not match the recorded context commit `e6fb098a5fe70c4ef5fcb75f86e20593569e0a4b`: there it is `8734e29c182bef66fb36882b6d93579feea5afd812290710aaf01b45c16183fa`, versus the frozen/current `80dc5244519a3eb5a993d6013cb471d140d00753840bb25998992f9dfc35129c`. The diff from that context commit is the row-8c third-component-plan update; it is unrelated to G10b. At the candidate base, PLAN has hash `8f90701143f8b808c94b2add24e4648b8596393da2773856bc489197880e2c6f`. I therefore treat this as context-file drift only; the pinned G08/G09/G10 proofs and reviews, polar proof/review, and source-registry inputs all match. Unrelated untracked files were left untouched.

## 1. Gradient order and derivative-curve intersection

For (E\in H_P), the independently reviewed G10 identity gives
\[
 v_E((P_x,P_y))=q-M,\qquad M=\max(\alpha,\beta).
\]
The reviewed original-plane (t=xy) polar floor is (q\le\alpha+\beta). If (q>M), then both α and β are positive and
\[
0<\delta=q-M\le \alpha+\beta-M=\min(\alpha,\beta).
\]
This use of the floor is at its reviewed whole-original-plane Keller-pair scope. It supplies the sum bound, not G09’s maximum bound.

There are no affine common zeros of (P_x,P_y), since such a zero would make the Jacobian vanish. Thus the affine gradient ideal is the unit ideal by Nullstellensatz. If both derivatives are nonzero and had a common nonconstant factor, that factor would have an affine zero over ℂ, contradicting the same fact. If one derivative is identically zero, (J=1) forces the other to be a nonzero constant, which is incompatible with positive gradient-ideal order. Consequently the projective derivative curves have no common component. Their common points are all on the line at infinity: any common point in the affine chart would be a common affine zero. A valuation with positive order on each derivative is centered over one of these proper common points (using the homogenized derivative equations); subsequent centers lie over that finite set.

When both curves are nonconstant, Bézout bounds their total projective intersection multiplicity by the product of their degrees. This bounds the total intersection budget at infinity; it does not show that the budget is zero, forbid an infinitely-near common center on a (P)-dicritical valuation, or identify that local intersection contribution with (q-M). The packet correctly stops short of such an exclusion. If either derivative is a nonzero constant, the corresponding zero curve is empty and the positive-order case is already impossible.

## 2. Primary-source check: Le–Weber

I independently read the primary PDF, especially the compactification and bamboo definitions on pp. 376–377, the locally trivial/nontrivial criterion and proposition on pp. 378–379, and the definitions and Main Theorem on p. 379. The standing hypotheses are that (f) has no critical point, (I(f)\ne\varnothing) (equivalently in the paper’s setup it is not a locally trivial fibration), and (g) has no critical point. A Keller pair supplies both critical-point-free conditions. The relevant definitions are: a φ-dicritical component is one where the compactified (f)-map is nonconstant; a bamboo is strongly non-equisingular when it has at least two components or φ has a critical point on its dicritical component. The Main Theorem excludes a Jacobian pair if a strongly non-equisingular φ-dicritical component is not ψ-dicritical, or if either restriction degree on such a component is one.

A component (E) on the common boundary resolution with nonconstant (P|_E) represents a dicritical valuation of (P)’s minimal compactification: after (P) is resolved, further exceptional curves map to a point of ℙ¹ and have constant (P)-restriction, so a nonconstant component cannot be one of those extra curves or be contracted while retaining the morphism. Since (v_E(Q)<0), (Q) has value ∞ at the generic point of (E); its rational map is defined there and constant, hence (E) is not (Q)-dicritical in Le–Weber’s definition. Therefore, if (E) were strongly non-equisingular, Main Theorem condition 1 would contradict the Keller-pair hypothesis. The surviving (E) must lie on a singleton bamboo and have no critical point of the compactified (P)-map on it.

The inference that (P) is not locally trivial is also valid. Le–Weber’s p. 375 proposition (from Abhyankar–Moh) makes a locally trivial (P) a polynomial coordinate after a source automorphism. In those coordinates, the constant nonzero Jacobian forces the second coordinate to be linear in the complementary variable, so the whole map is an automorphism. The reviewed G09 automorphism argument excludes a G09 failure for an automorphism. Thus a failure has non-locally-trivial (P). Le–Weber’s p. 379 proposition then supplies at least one strongly non-equisingular (P)-dicritical: either a multi-vertex bamboo already exists, or in the all-singleton case non-local-triviality forces a critical point on a dicritical component. This component is distinct from (E), since (E) was just shown not strong.

For every such other strong component, Main Theorem condition 1 forces it to be (Q)-dicritical. Condition 2 forces both restriction degrees to differ from one; as both maps are nonconstant there, their degrees are positive integers and hence at least two. This is only a necessary common-dicritical profile. The paper leaves the relevant common-dicritical cases untreated; its stated theorem does not rule them out.

## Disposition and first surviving gap

The valid suffix is the full stated profile: any actual G09 failure of this type has two coordinate poles, positive common gradient order at a proper derivative basepoint at infinity, a one-vertex noncritical (P)-dicritical carrying the (Q)-pole, and a distinct strongly non-equisingular component dicritical for both outputs with both degrees at least two. No source in the cited Le–Weber conditions excludes this combination, and Bézout supplies no bridge from finite intersection budget to δ=0. The first remaining unsupported implication would be an attempted exclusion of that profile using derivative intersection data, the companion (Q), or stronger compactification geometry; G10b itself does not claim that implication. Its necessary-condition conclusion is therefore established at its stated scope, not a no-go theorem for G09 or a JC2 result.
