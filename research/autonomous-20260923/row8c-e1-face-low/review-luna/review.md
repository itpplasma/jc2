# Independent Luna review: E1 face correction and horizontal-zero defect

VERDICT: PASS
REVIEWED SCOPE: Frozen `proof.md` at SHA256 `d6a77daacbc64aa116a770dbbaa542c7d14ff9a37b7d7ee62f552775195a3413`, with the exact checker at `6b0ddebf107cbf19938d3ee317ccd87100289b3119b51352f63664920131ff50`, candidate patch `cc0e2530e1c52a07e1aac7a30a89ac6b63f36f5825503b23b29d3a1db708a721`, base `ba41d0898391eeb0a63cd9a828e2eccbac4a0b90`. Scope is the lawful marked source construction, E1 and E2 parameter/valuation claims, Keller leading-face implication, corner-defect formulas, and the stated geometric controls. This is not a row-8c exclusion or JC2 result.
FIRST BAD BRIDGE: none within the reviewed scope.

## Evidence

I reconstructed the source blow-ups and each valuation independently. Replacing the transverse smooth branch (y'=0) by (y'=f^4) changes its infinitely-near free centres after the shared first centre, while they remain away from the successive Gamma-corner centres. Five blow-ups along either branch therefore leave the same marked boundary graph and canonical data; the later Gamma-side operations and free (\bar M) blow-up are unchanged. In the final chart (f=x'), (y'=f^4+f^5u), (X=\{f\ne0\}\cup(E_5\text{ minus its predecessor point})\simeq\mathbb A^2_{f,u}). This is a different compactification/source chart within the bb2 construction, not a polynomial shear of the β=0 chart.

For a polynomial coordinate change fixing (f), the automorphism of (\mathbb C[f,u]) must be (u\mapsto au+h(f)): after passing to (\mathbb C(f)[u]) it is affine, and invertibility over (\mathbb C[f]) makes a a unit of (\mathbb C[f]), hence a nonzero constant. Thus a shear can remove the terms of β of degree at least five, but cannot remove a nonzero coefficient below degree five. In particular, β=(f^4) is a genuine case; eliminating it would require (u\mapsto u+1/f).

In the generic E1 chart (f=z^{-1}, y'=\lambda z^{-2}), substitution gives
\[
u=c^{-1}(z^3\lambda-z^5\beta(z^{-1})),\qquad df\wedge du=-c^{-1}z\,dz\wedge d\lambda.
\]
For β=(f^4,c=1), (u=-z+\lambda z^3), so (v_{E1}(u)=1), whereas (f^3u=\lambda-z^{-2}) is not a residue parameter. The degree-zero residue is (\lambda=y'/f^2=f^3u+f^2). The separate blow-up chart (a=s,t=s^2v) gives (u=s^3v^4-sv) and the same residue (y'/f^2=v), confirming the pole order by a second exact chart.

At E2, (a=s,t=sv) gives (f=1/v), (y'=1/(sv)), and
\[
u=c^{-1}\bigl(v^4/s-v^5\beta(1/v)\bigr).
\]
For (R=\sum_{j=0}^d a_j(f)u^j\ne0), the coefficient (a_d(1/v)) is a nonzero rational function of the transcendental residue (v). Its (s^{-d}) term cannot cancel with any lower (u)-degree term. Hence (-v_{E2}(R)=d=\deg_u R), with no restriction on β. This independently preserves the E2 input used by NQ.

For a hypothetical Keller pair with E1 pole orders 2 and 3 and regularity at the specified free (\bar M) blow-up, the expansions (P=z^{-2}p(\lambda)+\cdots), (Q=z^{-3}q(\lambda)+\cdots) have nonzero polynomial (p,q). When β has been reduced to degree at most four, every term in the chart substitution has nonnegative (z)-order apart from the powers of (f=z^{-1}); thus these coefficient polynomials are indeed defined. The (z^{-6}) coefficient of (dP\wedge dQ) is (-2pq'+3p'q). Since the source volume form has order (+1), this coefficient vanishes. Therefore ((p^3/q^2)'=0), and factor multiplicities in (\mathbb C[\lambda]) give (p=A h^2, q=B h^3) for constants (A,B\ne0) and a polynomial (h).

Substitute (\lambda=l+zw) at the free M blow-up. If (p) vanishes at (l) to order (m<2), the term (z^{m-2}w^m) cannot be canceled by higher (z)-layers: at that same (z)-power they have lower (w)-degree. Thus (\operatorname{ord}_l p\ge2); the same argument gives (\operatorname{ord}_l q\ge3). It follows that (h(l)=0) and (h=(\lambda-l)G).

The E2 valuation and the bb3 first twig intersection equation give (z_1=\deg_uP-2), (z'_1=\deg_uQ-3). Each E1 coefficient has λ-degree at most the original (u)-degree, hence (\deg p\le\deg_uP), (\deg q\le\deg_uQ). Defining the nonnegative corner defects by these degree differences yields exactly
\[
z_1=2\deg G+\epsilon_P,\quad \epsilon_P=\deg_uP-\deg p\ge0,\qquad
z'_1=3\deg G+\epsilon_Q,\quad \epsilon_Q=\deg_uQ-\deg q\ge0.
\]
The subtraction of 2 or 3 in the twig identities cancels the degree contributed by the forced root (\lambda-l). Equality without defects is not implied.

The proposed geometric control checks this distinction exactly. With (t=f(f^3u-l)), (P=t^2+u^3), (Q=t^3), the E1 residues are ((\lambda-l)^2, (\lambda-l)^3), so (G=1); the E2 (u)-degrees are both 3, giving (z_1=1,z'_1=0). At the free M chart the leading terms become (w^2,w^3), so there is no pole there. Direct differentiation gives
\[
J(P,Q)=9t^2u^2(l-4f^3u),
\]
which is nonconstant; this is a geometric falsifier of the face-only inference, not a Keller counterexample. For the smaller pattern (P=t^2+u), direct weighted minima give pole data ((p_1,p_2,p_3,p_N)=(2,2,5,19)), so (z=(0,3,1)), as stated.

The frozen exact checker was run with `timeout 120` and exited 0. Its identities agree with these hand derivations. It is a symbolic check of these identities, not independent proof by itself.

## Conditional suffix that survives

NQ remains intact: its E2 degree identity is valid for arbitrary β, as are the N valuation and the NQ constraints under its stated actual-source hypotheses. The corrected E1 face is available after changing to the actual residue parameter and carrying the nonnegative ε-defects. The pattern (z=(0,3,1)) remains open; no Keller pair is produced or excluded here.

## Unnecessary dependencies

The bb2 structure lemma's global classification and its Abhyankar–Moh input are not needed to verify this explicit β=(f^4) lawful construction or the local E1/E2 calculations. They would be needed to apply the conclusion to every realisation of the (N) leaf.

## Non-claims

No claim follows that all row-8c supports have this exact compactification, that either defect vanishes for a Keller pair, or that a Keller realization exists for (z=(0,3,1)). No conclusion about the three-dimensional normalization control or JC2 follows.

## Reopening condition

To revive the unqualified E1 ray/parameter or the equalities (z_1=2\deg G, z'_1=3\deg G), one needs an actual hypothesis forcing the degree defects to vanish (and, for the raw parameter, controlling β's coefficients below degree five) in the original marked source coordinates. Any Keller-specific AM-type reduction must handle the residual (z=(0,3,1)) while retaining these defects and the original plane Jacobian identity.
