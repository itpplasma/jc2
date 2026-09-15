# Every terminal contact forces a finite omitted cusp value

Status: AUTHOR PROOF, unreviewed. Decision: FOLLOW THROUGH on fallback D.
This version incorporates the finite radial-cover ramification correction in
note 017. The theorem is qualitative and does not count terminal B-roots.

## Theorem

Let an actual globally marked polynomial Keller pair reach a radial terminal
contact

    x=A(t)+z*t^R,       y=t^(-H),       R>H>=1,

with contact radial degree D>0 and complete global defect
`Delta=Q^m-Lambda P^n`. Choose ANY root alpha of the squarefree terminal
B-polynomial. Restrict its radial-cover valuation to the original source
function field. Let X be the connected component of the normalized global
defect curve containing the resulting original boundary point, and

    pi:X -> A^1_s

its étale cusp-parameter map from Theorem 16.1.

Then `pi(X)` omits at least one finite value `a in C`. Equivalently, X
contains a nonconstant unit `s-a`.

## Proof

By corrected note 017, if `e_chart` is the ramification index of the selected
radial valuation over its restriction to the original source field, the
restricted boundary point `p in Xbar\X` lies over `s=infinity` and satisfies

    ord_p(s)=-D/e_chart <0,
    ord_p(y)= H/e_chart >0.                              (1)

Both quotients are integers because s and y belong to the original field.
No claim is made that different B-roots restrict to different p.

Suppose for contradiction that `pi(X)=A^1`. Lemma 17.1 makes

    pibar:Xbar -> P^1_s

an isomorphism, with X=A^1_s and p the unique point at infinity. In
particular every regular function on X is a polynomial in s. The original
source coordinate y is regular on X, hence

    y|_X in C[s].                                       (2)

But a nonzero polynomial in s has nonpositive order at infinity: constants
have order zero and a polynomial of degree d>0 has order `-d`. Equation (1)
requires strictly positive order. Therefore (2) would force `y|_X=0`, which
is impossible because y is a nonzero element of the original source function
field (and in the radial cover equals `t^(-H)`). Contradiction.

Thus pi(X) is a proper nonempty open subset of A^1. Its finite complement is
nonempty. For any omitted `a`, the regular function `s-a` has no zero on X
and is a unit in O(X). QED.

## Equivalent nonproper-value formulation

The omitted cusp value a corresponds to

    (P,Q)=(a^m,mu*a^n),       mu^m=Lambda.

Because the normalized pullback component has no affine point above it, its
compactification has a boundary point mapping there. Along that branch the
source leaves every compact subset while P,Q converge to these finite values.
Thus EVERY terminal positive contact forces a finite asymptotic value of the
original Keller map lying on the SAME target cusp `Q^m=Lambda P^n`.

The conclusion uses the original source coordinate y essentially and survives
all identifications introduced by the finite radial chart cover.

## Exact remaining route

Universal positive-contact exclusion is reduced, on this normalization lane,
to excluding such a finite asymptotic cusp value using the complete H6/U1
marks and minimal-counterexample hypotheses. Surjectivity/properness of an
arbitrary Keller map is NOT assumed; that would be circular.
