# Checker specification and limits

This specification is separate from a proof review. Both checkers were authored
in the same session. Their agreement is not an independent model review.

`check_polar_tail.py` checks the literal lift in proof.md using exact rational
polynomials. Derivative cancellation is compared with the product formula.
Seed colength and gradient Milnor number use Groebner standard monomials.
For perturbed polynomial germs, local degree is checked instead with the
valuation of a resultant in the transverse parameter: Q is Weierstrass in s,
so the resultant is the norm of P in a finite free C[[t]] algebra. A GLOBAL
Groebner dimension of a perturbed map is not used as its LOCAL degree.

It separately checks actual character weights, normalizing gcd, the free-action
hypothesis, polar arithmetic, the formula for every displayed gcd drop, the
cap elimination identity, the signed canonical equation, and the continued
fraction and lattice determinants of the cyclic quotient resolution.

Controls deliberately violate: n not dividing ell; nonzero initial g coefficient;
normalization degree after deleting a separating term; character faithfulness;
the canonical equation's minus sign; and the incorrect first-pair and
polar-growth substitutes. Bounded regressions test implementation; the paper
argument, not a cutoff, supplies all-parameter coverage.

`check_node_reconstruction.py` handles eta=1 by a different algorithm. With
x=t, y=t^(n-1)+n s, P=xy. It solves the diagonal Euler equation for Q in
x,y and normalizes Q(x,x^(n-1))=x^d. For nonresonant d the coefficients are

    [(-1)^(ell-j) binom(ell,j)/(d-nj)] / Theta,
    Theta=sum_j (-1)^(ell-j) binom(ell,j)/(d-nj).

For resonant d/n<=ell it uses the diagonal solution (xy)^(d/n) separately.
Only afterwards does it compare to the binomial formula. It also computes
the seed local degree from the two coordinate-axis orders of Q.

Neither program proves the existence of a global polynomial Keller source,
the actual collar transport or cap equation, the whole-Seifert interfaces,
universal membership in the germ class, independent review, or JC2. No
finite list of tested n,ell,H replaces the quantified proof.
