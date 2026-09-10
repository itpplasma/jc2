# Newton-corner / Wronskian descent: exact follow-through

10 September 2026. Author derivation; no independent review or universal JC2 proof. This note continues dictionary.md and preserves its distinction between one pointwise r_D and its full translated/conjugated orbit. Retained as a qualified argument, not an unrestricted producer.

Primary input: Lee–Li IV, arXiv:2408.01279v1, https://arxiv.org/html/2408.01279v1, Definitions 4.13 and 5.2, Theorem 4.5, Theorem 5.8 and Corollary 5.10. Local algebraic input: core-reductions.md §5 and unequal-degree-power-and-translation.md §1 in research/coefficient-jc2-20260910. The latter power inclusion is N_(p,q)^(lcm(p,q)−1)⊆J_(p,q), where J consists of coefficients of the bracket of two homogeneous forms and N consists of coefficient minors of their equal-degree powers.

## 1. An exact original-coefficient corner equation

Use Lee–Li parameters, let P∈R_(m,n), Q∈R_(M,N), M=bm/a, N=bn/a, [P,Q]=c≠0, and m<=n. Write H for the unique pre-generator, ζ=P−H^a. If ζ≠0, its support is contained in Rect_(i,j), with corner coefficient z=ζ_(i,j)≠0. Theorem 5.8/Corollary 5.10 locate only (i,j) in the narrow region, not the whole support.

The exact polynomial identity is

 [ζ,Q]+aH^(a−1)[H,Q]=c.

Because both factors have coordinatewise maximal corners and Q_(M,N)=1, coefficient extraction at (i+M−1,j+N−1) gives

 (iN−jM)z = −a [x^(i+M−1)y^(j+N−1)] H^(a−1)[H,Q].                 (1)

The constant c contributes nothing at this exponent since M,N>=3. Uniqueness of the contributing corner pair on the left follows from coordinatewise support bounds: attaining the sum of both maximum x coordinates and both maximum y coordinates forces each factor to contribute its corner. In original parameters the multiplier is (b/a)(in−jm).

More explicitly, on the fixed corner-support stratum the left side of (1), moved to one side, equals the ORIGINAL Jacobian coefficient J_(i+M−1,j+N−1):

 (iN−jM)z + a[x^(i+M−1)y^(j+N−1)]H^(a−1)[H,Q] = J_(i+M−1,j+N−1).

The corner-support stratum equations are necessary for the isolated corner expression; it is not an unconditioned identity on coefficient points whose remainder has a different corner. Equation (1) is genuinely in original coefficients on this fixed monic rectangle chart. The construction of H is triangular and divides only by the fixed positive integer a, so its coefficients are rational polynomials in the coefficients of P. No principal-generator extraction or coefficient localization is needed for (1). Off the diagonal, the numerical nonzero multiplier can be inverted over Q. But its right side is generally nonzero. Therefore (1) expresses z as a mixed-bracket coefficient; it does not set z to zero or certify its nilpotence.

For innermost Z=P−α(W), the corresponding exact equation is

 (iN−jM)Z_(i,j)=−[x^(i+M−1)y^(j+N−1)] α'(W)[W,Q].                 (2)

Here W and α require the principal-generator stratum; unlike (1), no global polynomial dependence on universal coefficients is being asserted.

## 2. Why the Wronskian power cannot be iterated on the remainder

The source top forms P_top,Q_top satisfy [P_top,Q_top]=0, so the equal/unequal power inclusions apply there. Their consequence is proportionality of equal-degree powers; it gives no polynomial root or subtractable lower-degree polynomial.

Replacing P by ζ or Z destroys precisely the hypothesis needed to repeat that step: [ζ,Q]=c−aH^(a−1)[H,Q] and [Z,Q]=c−α'(W)[W,Q]. These brackets need not be constant. The highest mixed contributions may cancel in the original pair; they cannot be independently discarded. If the corner lies strictly below the diagonal, (1) even gives a nonzero top-corner bracket coefficient (iN−jM)z for [ζ,Q]. Thus the candidate pair is explicitly outside the vanishing-bracket ideal to which the Wronskian certificate applies. On the diagonal that one coefficient is zero, but the full lower mixed bracket still remains.

A concrete independent control for the cancellation mechanism is the genuine automorphism P=x+y², Q=y+P². With H=y, a=2, ζ=x, one obtains

 [ζ,Q]=1+4yP,       aH^(a−1)[H,Q]=−4yP.

Deleting ζ changes the constant-Jacobian pair to (y²,Q), whose bracket is −4yP. This control illustrates the algebraic obstruction only; it is not claimed to satisfy the rectangular nondividing-degree hypotheses.

## 3. Stronger no-descent theorem with the mate fixed

**Proposition.** Let [P,Q]=c≠0 and deg P<deg Q. If P' is polynomial, deg P'<=deg P, and [P',Q]=c, then P'−P is constant.

Proof. Set Δ=P'−P. Then [Δ,Q]=0. If Δ is nonconstant, the polynomial common-generator theorem (Lee–Li Theorem 4.5) yields Δ=u(h), Q=v(h) for polynomials u,v and nonconstant h. But c=[P,Q]=v'(h)[P,h], so v'(h) is a unit of C[x,y]. This forces deg v=1. Consequently Δ∈C[Q]. Any nonconstant such polynomial has degree at least deg Q, contradicting deg Δ<=deg P<deg Q. Hence Δ is constant.

In Lee–Li's a<b branch, deg P=m+n<deg Q=M+N. Therefore no nonconstant polynomial subtraction from P can lower an inner corner, preserve its mate Q, preserve the nonzero constant Jacobian, and retain the degree bound. This obstruction covers arbitrary polynomial subtractions, not just target shears or monomial deletion. It does not exclude simultaneous changes of both components or suitable source automorphisms; none has been supplied by the Wronskian power identity.

## 4. Keeping P fixed does not create an alternative iteration

For fixed P,a, the pre-generator H and inner ζ are unique. Keeping the full map fixed while deleting a corner of ζ would require changing H in contradiction to that uniqueness. The principal generator W is likewise normalized uniquely, and innermost Z already subtracts every allowed lower power W^j that removes the prescribed diagonal monomials. Arbitrarily deleting a Z corner fails its defining decomposition.

Even a corner on the diagonal need not be the northeast exponent of an integer power W^j: if g=gcd(m,n), aδ divides g, and the corner is k(m/g,n/g), then it is such an exponent only when g/(aδ) divides k. Leading-powered-row proportionality does not establish this divisibility. When it is an allowed exponent in the subtraction range, the definition of Z has already forced that coefficient to zero.

Thus the first failed iteration is exact: replacing the remainder by a polynomial with its corner removed either changes the original map and loses its constant Jacobian, or retains the map and ceases to be its canonically defined inner remainder. A new simultaneous polynomial transformation with a proved decreasing measure would be necessary. The presently available narrow-corner theorem and Wronskian power inclusion provide neither such a transformation nor r_D^N∈I_D.
