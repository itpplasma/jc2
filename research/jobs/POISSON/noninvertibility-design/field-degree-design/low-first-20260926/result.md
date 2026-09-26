# Field degree: concrete cover and candidate-specific method

## Concrete computation for `φ₂`

Work over `C[x,y]` and set

`D=1+x²y`, `q=xD`, `w=D²`, `r=2y+x²y²`.

Writing `s=x²y=D−1`, one has `x²r=2s+s²=(1+s)²−1=D²−1`. Hence

`q²r=x²D²r=D²(D²−1)=w(w−1)`,

so the map lands in the native surface `B₂=C[q,w,r]/(q²r−w(w−1))`. In its fraction field, `q` is nonzero and `r=w(w−1)/q²`; thus `C(q,w,r)=C(q,w)`. The elements `q,w` are algebraically independent: their Jacobian determinant with respect to `x,y` is `2D²x²`, which is not the zero polynomial.

The element `D` satisfies `T²−w=0`. Conversely, in the function field (where the nonzero elements `q,D` can be inverted),

`x=q/D`, `y=(D−1)D²/q²`.

Therefore `C(x,y)=C(q,w,D)`. In `C(q,w)`, the valuation along the prime divisor `w=0` has `ord(w)=1`; a square has even valuation, so `w` is not a square. Consequently `T²−w` is irreducible over `C(q,w)` and

`[C(x,y):C(q,w,r)]=[C(q,w,D):C(q,w)]=2`.

This is the field degree of `φ₂`. For the standard total-degree convention in `x,y`, its displayed coordinate polynomials have `deg(q)=4`, `deg(w)=6`, and `deg(r)=4`. These are polynomial degrees of representatives, not the field-extension degree. Nor is the degree `2` a field degree for an arbitrary map built from native `F,G`.

The supplied universal collision for `φ₂` shows that `F∘φ₂/2,G∘φ₂` is noninvertible for every native `F,G`; this is a noninvertibility obstruction for the decoded composition, independently of a candidate-specific field-degree calculation. Compatibility with a bracket-one native pair remains conditional: its existence and any admission requirements are not proved here.

## Exact method for a finite candidate

For a separate candidate-specific degree, fix the exact coefficient field `K`, a presentation `A=K[z₁,…,zₙ]/I` of the admitted native domain, and explicit representatives `F,G`. Let `u,v` be algebraically independent and `L=K(u,v)`. Form

`J=I+(F−u,G−v) ⊂ L[z₁,…,zₙ]`.

If `F,G` are algebraically independent and the induced map is generically finite, then

`[Frac(A):K(F,G)] = dim_L(L[z₁,…,zₙ]/J)`.

An exact Gröbner basis in a declared variable order computes this dimension when the quotient is zero-dimensional: count the standard monomials modulo the leading-term ideal. A checkable certificate records the ring and decoder inputs, coefficient field, variable order, Gröbner basis and reductions, leading monomial ideal, and complete standard-monomial list or exact staircase/count certificate. Justify zero-dimensionality and the generic-finiteness premise. In characteristic zero the finite extension is separable, but separability does not replace the dimension computation.

State any denominator localization and verify each denominator is nonzero in the relevant generic field/quotient. Treat exceptional specializations separately; the generic degree does not certify exceptional fibers. If the quotient is not zero-dimensional, this computation does not establish a finite field degree. Report total polynomial degrees separately, with representatives and degree convention specified; in a quotient ring those degrees may depend on the chosen representatives.

## Scope and next distinct test

The concrete calculation above concerns `φ₂` only. It does not give a degree for an arbitrary candidate decoder or prove existence of a native bracket-one pair. For any proposed native pair, the distinct next test is to supply its exact ring presentation and decoder representatives, then certify its generic-fiber dimension by the method above and check all localization conditions. No surrogate cover degree should be used as that pair's source data.
