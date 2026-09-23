# Independent review: transporting E2 through the NQ contraction

23 September 2026. Fresh hostile review of the frozen candidate.

**VERDICT: INDEPENDENT-PASS-WITH-SCOPE.** The E2 adapter and the exclusion of the h_N=19, (m1,m2,m3)=(0,4,0) triple follow for the exact same-morphism NQ/TD carrier stated in the candidate. The other two h19 triples remain open. NQ/TD production from arbitrary row-8c geometry and unrestricted JC2 remain open.

**FROZEN INPUT:** base `9a1d5c937df1c6ef7fab93ac37c5d21e8663d9d5`; candidate patch SHA-256 `123b161c4db25290f05bdb96ec09f942f951e7c3983d8bb9a23edd422367f067`; candidate proof SHA-256 `517debb95bd2aea53d370c5ff2f558c650407b56b1659d5d17920b47b8b2ac51`. The base, patch, proof, and all ten source hashes in `freeze.json` match. I read the exact NQ and TD proofs/reviews, the h19 proof/review, the E1 hostile-beta proof/review, the quadratic source-coordinate theorem/review, and the listed controls. I did not modify authoritative state.

## Reconstruction of the marking transport

In the NQ reconstruction, contracting Mbar changes E1 to a 0-curve. Blowing up a free point on E1 makes H a (-1)-curve and E1 a (-1)-curve; contracting E1 makes H a 0-curve, E2 a (-1)-curve, and leaves E3 disjoint from H. Contracting E2 then raises H to +1, raises E3 from -4 to -3, and makes their images meet transversely once at p. Thus, on reversing this step, the marked E2 is exactly the ordinary blow-up of p. Subsequent inverse steps recovering E1 and Mbar do not alter the generic valuation of E2.

The reviewed NQ construction supplies `pi^*(line at infinity)=L'`, with L' the image of H, and maps E3 to the completed affine line Gamma={x'=0}. Since L' maps to the line, it is not exceptional. For each pi-exceptional curve Z, the projection formula gives `L'.Z=pi^*(line).Z=0`. Z is distinct from L'; local intersection multiplicities are nonnegative, so Z cannot meet L'. For a proper birational morphism between smooth surfaces the exceptional locus is the union of its contracted curves; hence it is disjoint from L'. Properness and normality of P2 then make pi an isomorphism on a neighborhood of L'. In particular p maps to the ordinary intersection Gamma cap infinity, without an intervening infinitely-near center. This verifies the needed identity of the marked E2 and the first blow-up over the specified target point.

Using `[X:Y:Z]` with `x'=X/Z,y'=Y/Z`, that target point is `[0:1:0]`; the regular coordinates `a=X/Y,t=Z/Y` give `a=s,t=sv` on the relevant ordinary blow-up chart. Thus `f=x'=1/v` and `y'=1/(sv)`. Substitution in the same global NQ source relation `y'=c f^5u+beta(f)` gives

`u=c^(-1)(v^4/s-v^5 beta(1/v))`.

For `R=sum a_j(f)u^j` with nonzero top coefficient `a_d`, the coefficient of `s^(-d)` is `a_d(1/v)c^(-d)v^(4d)`, nonzero in the transcendental residue field C(v). Terms of lower u-degree have order at least `-d+1`, so cancellation is impossible. This establishes `ord_E2(R)=-deg_u R` for every nonzero polynomial in the original global ring C[f,u], including d=0. The hostile beta=f^4 case remains covered: it changes E1 data, but the same substitution is `u=v^4/s-v` (for c=1), with the same nonzero leading coefficient. No E1 toric ray, raw residue parameter, or vanishing corner-defect premise is used.

## First h19 cell

The reviewed TD/NQ twig identities and h19 classification give the listed E2 pole pairs: (2,3), (4,6), and (6,9) for triples (0,4,0), (1,2,1), and (2,0,2), respectively. Because the adapter is for the actual E2 on the original polynomial plane, these are exact u-degrees, not just support bounds or formal approximations. In the first case P has exact u-degree two, with a nonzero quadratic coefficient. The independently reviewed quadratic source-coordinate theorem applies to every polynomial mate degree and proves the Keller pair is a polynomial automorphism. But the h19 NQ/TD line theorem gives a nodal immersed image of the complete source line L0; an automorphism cannot map a smooth embedded line to that nodal image. Equivalently, the noninvertibility premise of the h19 survivor is contradicted. Hence this one triple is impossible. The remaining pairs have degrees 4 and 6; the quadratic theorem does not cover them, and the packet properly leaves them open.

## Controls and scope

The formal square-root h19 control does not lie in C[f,u] and has no actual same-morphism E2 divisor, so it does not falsify the adapter or its consumer. The beta=f^4 source control is a real hostile test of the E1 normalization and passes the E2 formula. The Morrow source is compatible with the adapter but has zero Jacobian, so it does not meet the Keller consumer. The graded C x C-star example has no complete polynomial plane with this NQ contraction. The three-dimensional normalization control has no surface exceptional curve and no blow-up marking used here; the proof's dimension-two input is the contraction geometry and ordinary point blow-up, not a dimension-free conclusion.

No completeness argument for the nodal pullback V(H) is smuggled in: the packet does not count its infinity places. Nor does it admit a common TD/T chart beyond the specified NQ contraction, coordinates, twig, and original source ring.

**FIRST BAD BRIDGE:** none within the frozen carrier and stated conclusion. The only extension needed for arbitrary row 8c would be production of this exact same NQ contraction/morphism and marked coordinate relation; this review does not supply it.
