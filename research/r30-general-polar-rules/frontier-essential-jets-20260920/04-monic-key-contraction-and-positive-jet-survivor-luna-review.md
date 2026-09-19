# Luna review: monic positive-jet contraction

20 September 2026. Fresh independent Luna Max review of
`04-monic-key-contraction-and-positive-jet-survivor.md`.

## Frozen input

- Review base: `main@65d72fbee826e6194e1c718748af529f281f1f57`.
- Note SHA-256: `c5c7def5fcfefdc1507f1f5412e9b8d144c42ef62217a54ed1fc07c3ac22792e`.
- Integration head after concurrent work: `main@410d3b846b9e9d38734f6f3e9d660fad41cc25af`.

## Verdict

**PASS WITH SCOPE — NEW STRUCTURAL LEMMA WITH CLEAR NEXT BRIDGE.**

The monic contraction theorem is correct at its stated generic-chart scope.
Monic division gives the basis `x^i y^j H^ell`, `0 <= j < m`; coprimality of
`m,n` gives uniqueness at fixed valuation and `ell`, while a nonconstant
`theta(w)` prevents cancellation between distinct powers. Hence

\[
\{f\in\mathbf C[x,y]:v(f)\ge0\}\subseteq\mathbf C+H\mathbf C[x,y],
\]

and any two regular source polynomials have Jacobian divisible by `H`.
The contraction and quasi-finiteness exclusions follow.

The explicit two-term corollary also passes, including the equality case
`a=s`: the residual constant is nonzero and the `w` coefficient is
`m c^(m-1)`. The replayed survivor

\[
H=z^2+2z^3w+2z^7w+z^{12}w^2,\qquad
K=2zw+2z^5w+z^{10}w^2
\]

has `J(H,K)=-2yH`, and the displayed `R_0` has the stated specialization.
The conductor/principal-part lemma is valid only on the central curve at
`w=0`; it does not imply transverse membership or a global primitive.

## Exact boundary

The first unsupported implication is unchanged:

> Every surviving actual Keller missing valuation, after legal polynomial
> source changes, supplies a global monic degree-`m` `H` with the required
> coprime polar orders and nonconstant boundary residue.

Nonmonic terminal polynomials, nonnegative companion orders, multiple
Puiseux pairs, finite special endpoints, and global chart gluing remain
uncovered. The note does not prove universal positive-jet contraction,
TR-Keller, or JC2. Mandatory controls remain correctly non-promotional.

## Nonclaims

This review certifies neither the generic endpoint normal form nor the prior
`c_m=0` cancellation theorem. It does not promote the note to the canonical
proof graph or alter the universal red node.
