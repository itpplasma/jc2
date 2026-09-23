# Independent Luna review of bb4 row 8c AM reduction (Theorem AM1)

23 September 2026. `INDEPENDENT-PASS-WITH-SCOPE` for AM1(a), (b), and (c).
Section 5's proposed no-go for the elimination mechanism and its next checkpoint are heuristic; I do not promote either as a theorem.

## Frozen inputs

- Exact author commit: `2ff9328c` (ancestor of review checkout `bc70f47e`).
- `proof.md` SHA256: `048e78c47071a6ce0cfe03e3b80804c84206b9c71cfc7242886c1dcf719cad20` (the committed blob and checkout agree).
- Reconstructed the reviewed NQ proof and its scoped review, the E1 correction and Luna review, and the joint-mate quadratic proof and Luna review.

## Scope and decision

AM1(a)-(c) are valid for the actual (N) leaf in the reviewed NQ scope: `X=A^2_(f,u)`, `y'=c f^5u+beta(f)`, the stated `Mbar-E1-E2-E3-N` twig and its intersection numbers, with `P,Q` polynomial and regular on `Y=X\M`, and a Keller pair. The theorem excludes every such pair for which either N-leading form is primitive (not a scalar times a proper power). It reduces the remaining case, after target automorphisms, to two nondividing powers of one primitive form. It does not exclude that AM-stuck case, other row-8c cells, or JC2.

The reviewed NQ source chart covers the chart hypothesis in the newer joint-mate theorem on their overlap. More strongly, AM1 already excludes its `z=(0,3,1)`, `p_N=19`, degree-two P-side instance within that (N)-leaf scope: the twig equations give `deg_u P=p_2=p_1+z_1=2` and `p_N=6+7z_1+4z_2+z_3=19`. Monomiality of `v_N` then says the only possible monomial of weight `-19` among terms with `u`-degree at most two is `u`; since `p_N=19`, its coefficient is nonzero. Thus `in_N(P)=b_0u`, which is primitive, and AM1(b) applies. This conclusion does not extend the NQ chart to every abstract row-8c twig.

## Decisive steps reconstructed

1. Write `s_D=-v_D(S)` and `m_0=ord_Mbar(S)>=0`. For a nonzero `S in O(Y)`, the horizontal zero closure meets each `E_i` nonnegatively. Intersecting `div(S)` with `E_1,E_2,E_3` gives
   `s_2=s_1+m_0+z_1`, `s_3=2s_2-s_1+z_2`, and `s_N=4s_3-s_2+z_3`.
   Hence `s_N=3s_1+7m_0+7z_1+4z_2+z_3`, and `s_1<=s_2<=s_3`. NQ gives `s_2=deg_u S`; the E1 valuation restricted to `C[f]` is `v_E1(f^k)=-k`. If `v_N(S)>=0`, then `s_N<=0`, forcing `s_2=0`, `S in C[f]`, and `deg_f S=s_1<=0`. So `S` is constant. This proves Lemma P. It needs only the E1 valuation of `f`, not an E1 ray for general polynomials in `(f,u)`.

2. For `S=Q-g(P)`, both `P` and `S` are nonconstant members of `O(Y)`, and `J(P,S)` is the same nonzero constant. Lemma P gives positive pole orders `p,s`. The `(4,-19)` Jacobian grading shifts by `+15`. If `p+s<15`, all terms have positive weight and cannot sum to a nonzero constant. If `p+s=15`, the weight-zero part must equal that constant. A constant monomial in a two-monomial Jacobian can only come from the pair `f,u`; their weights are `4,-19`, incompatible with both forms having negative weights `-p,-s`. Thus `p+s>15`, and the leading Jacobian vanishes. In characteristic zero this makes the two leading forms algebraically dependent.

3. The kernel of `C[X,Y] -> C[f,u]`, `X |-> in_N(P)`, `Y |-> in_N(S)`, is a homogeneous height-one prime for the positive grading `(p,s)`. Its irreducible generator is a binomial, giving
   `in_N(P)^(s/g)=lambda in_N(S)^(p/g)`, `g=gcd(p,s)`. In the UFD `C[f,u]`, `p/g` divides every prime multiplicity of `in_N(P)`. If that form is primitive, `p/g=1`, hence `in_N(S)=kappa in_N(P)^(s/p)` with integral positive exponent. Subtracting this power of `P` from `S` cancels its N-leading form and produces another member of `{Q-g(P)}` with smaller positive N-pole, contradicting minimality. Swapping P and Q proves the symmetric assertion.

4. For any target automorphism `tau`, `tau o F` remains a Keller pair in `O(Y)`. Its two N-leading forms are dependent by the same leading-Jacobian argument, hence powers of one primitive polynomial. Choose `tau` minimizing the sum of their positive integral pole orders. If one exponent divides the other, subtract the corresponding power by a target shear to lower that sum. Therefore at a minimizing pair both exponents are at least two and neither divides the other. Applying AM1(b) at the identity also makes both initial forms proper powers.

## Relationship to the E1 correction and joint-mate proof

The E1 correction invalidates the raw parameter `f^3u` and equalities that discard corner defects. AM1 uses neither. Its only E1 input is the pole order of `f` on the E1 divisor, and its E2 input is `-v_E2(R)=deg_u R`, which the E1 review independently confirms for arbitrary lawful `beta`. Its N valuation and twig equations are the reviewed NQ inputs. Thus the corrected E1 residue does not reopen AM1.

The joint-mate theorem proves an exact coefficient-level quadratic obstruction for the same first pattern and every mate degree; its Luna review passes. On the NQ `(N)` leaf, AM1(b) already removes this pattern through the primitive leading term `b_0u`. These are overlapping proofs of that chart-scoped exclusion, with different algebraic mechanisms. Neither establishes that all residual abstract row-8c supports have this chart. The joint proof's requirement that `P,Q` are regular at the same marked M is implied here by `P,Q in O(Y)` for this specified source.

## Controls, limits, and evidence

The Morrow/Ramanujam pair has dependent proper-power forms and zero Jacobian, so it is compatible with the AM-stuck conclusion and does not falsify the Keller assertion. It does not prove Section 5's stronger claim about what cannot be deduced while retaining the Keller condition; I leave that no-go discussion heuristic as the author does. The finite-field chart oracle is a bounded consistency check only and is not needed for the proof.

No invalid bridge was found in AM1(a)-(c) within the stated actual NQ leaf scope. The residual AM-stuck case `(c)` remains open, as do other row-8c cells and unrestricted JC2.
