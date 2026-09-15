# Every terminal contact forces a finite omitted cusp value

Status: AUTHOR PROOF, unreviewed. Decision: FOLLOW THROUGH on fallback D.
This eliminates alternative 2 of `017-terminal-contact-forces-puncture-or-many-trivial-cusp-sheets.md`.

## Theorem

Let an actual globally marked polynomial Keller pair reach a radial terminal
contact

    x=A(t)+z*t^R,       y=t^(-H),       R>H>=1,          (1)

with contact radial degree D>0 and complete global defect
`Delta=Q^m-Lambda P^n`. Let alpha be ANY root of the squarefree terminal
defect polynomial B. Let X be the connected component of the normalized
global defect curve containing the corresponding branch, and

    pi:X -> A^1_s                                       (2)

its étale cusp-parameter map from Theorem 16.1.

Then `pi(X)` omits at least one finite value `a in C`.
Equivalently, the normalization component contains a nonconstant unit `s-a`.

## Proof

By section 2 of note 017, the B-root alpha produces an actual boundary point
`p in Xbar\X` above `s=infinity`, and

    ord_p(s)=-D.                                        (3)

The literal radial chart (1) holds on the SAME branch, so

    ord_p(y)=H>0.                                       (4)

Suppose for contradiction that pi(X)=A^1. Lemma 17.1 then forces D=1 and
makes

    pibar:Xbar -> P^1_s                                 (5)

an isomorphism, with X=A^1_s and p the unique point at infinity. In
particular every regular function on X is a polynomial in s. The original
source coordinate y restricts to such a regular function because X maps to
the affine source plane and y is one of its coordinate functions:

    y|_X in C[s].                                       (6)

But a nonzero polynomial in s has nonpositive order at infinity: constants
have order zero and a polynomial of degree d>0 has order `-d`. Equation (4)
requires strictly POSITIVE order H. Hence (6) would force `y|_X=0`.
That is also impossible: in the function field of the branch the exact chart
identity is `y=t^(-H)`, a nonzero element. Contradiction.

Therefore pi(X) is a proper nonempty open subset of A^1. Its finite complement
is nonempty. For any omitted `a`, the regular function `s-a` has no zero on X
and is therefore a unit in O(X). QED.

## Equivalent nonproper-value formulation

The omitted cusp value `a` corresponds to the target point

    (P,Q)=(a^m,mu*a^n),       mu^m=Lambda.               (7)

Because the normalized pullback component has no affine point above it, its
compactification has at least one boundary point mapping to (7). Along that
boundary branch the source coordinates leave every compact subset while P,Q
converge to the finite values (7). Thus EVERY terminal positive contact forces
a finite asymptotic value of the original Keller map lying on the SAME target
cusp `Q^m=Lambda P^n`.

This conclusion uses the original source coordinate y in an essential way;
it is stronger than the abstract Riemann--Hurwitz dichotomy and cannot be
obtained from contact normalization alone.

## Exact remaining route

Universal positive-contact exclusion is now reduced, on this normalization
lane, to excluding such a finite asymptotic cusp value using the complete H6/
translated-U1 markings and minimal-counterexample hypotheses. No surjectivity
of Keller maps is assumed: that would be circular. A finite omitted target
value is a genuine possible nonproper phenomenon until those additional marks
are used.
