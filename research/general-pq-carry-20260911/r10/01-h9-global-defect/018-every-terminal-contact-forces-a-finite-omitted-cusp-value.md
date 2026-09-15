# Every terminal contact forces a finite nonproper cusp value

Status: AUTHOR PROOF, unreviewed. Decision: FOLLOW THROUGH on fallback D.
This version incorporates both required corrections: finite radial-cover
ramification and the distinction between a value omitted by ONE normalized
pullback component and a value omitted by the entire Keller map.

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

Then `pi(X)` omits at least one finite parameter `a in C`. Equivalently, X
contains a nonconstant unit `s-a`. The corresponding target cusp point is a
finite NONPROPER/ASYMPTOTIC value of the original Keller map. It is NOT claimed
to be absent from the image of every other source component.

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

But a nonzero polynomial in s has nonpositive order at infinity, whereas
(1) gives strictly positive order. Hence (2) would force `y|_X=0`, impossible
because y is nonzero in the original source function field. Thus pi(X) is a
proper nonempty open subset of A^1, and its finite complement is nonempty.
For any missing parameter a, `s-a` is a unit in O(X). QED.

## Exact nonproper-value formulation

The missing parameter a corresponds to

    c_a=(a^m,mu*a^n),       mu^m=Lambda.                 (3)

There is a boundary point of the compactified normalized component mapping to
c_a, so there is a sequence of source points escaping to infinity whose P,Q
values tend to c_a. Therefore `c_a` belongs to the nonproper value set A_f.

A DIFFERENT normalized component may still contain affine points above c_a.
Consequently c_a need not lie in `A^2\f(A^2)`. Any argument replacing
"nonproper" by "globally omitted" is invalid and is explicitly blacklisted by
this revision.

## Exact remaining route

The normalization lane now reaches the classical nonproper-value frontier:
every terminal positive contact forces `A_f` to meet the SAME target cusp
`Q^m=Lambda P^n` at a finite point. To exclude the contact one must use the
complete H6/U1/minimality marks to contradict the allowed geometry of A_f, or
return to the finite marked-defect incidence of note 013. Properness or global
surjectivity of a general Keller map is not assumed.
