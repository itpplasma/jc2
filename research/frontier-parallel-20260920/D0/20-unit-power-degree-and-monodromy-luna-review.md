# D0-20 Luna review: unit-power fibre degree and monodromy

2026-09-20. **INDEPENDENT-PASS-WITH-SCOPE.** This review audits
`20-unit-power-degree-and-monodromy.md`; it does not prove JC2.

## Passed statements

Let (F=(P,Q)) be a polynomial Keller map, (N=[\mathbf C(x,y):\mathbf
C(P,Q)]), let (C=P^{-1}(0)) be irreducible, and suppose a nonconstant
unit (z\in\mathcal O(C)^\times) satisfies (Q|_C=z^d), (d\ge2).

* The tower (\mathbf C(z^d)\subset\mathbf C(z)\subset\mathbf C(C))
  gives (d\mid[\mathbf C(C):\mathbf C(z^d)]) once the restriction degree
  equals (N).
* On the smooth projective completion of (C), zeros and poles of (z) are
  at infinity and the local monodromy cycles of (z^d) over (0,\infty)
  have lengths (d k_j) and (d\ell_j), respectively. Thus neither local
  permutation has a fixed point.
* Since (z(C)) contains a nonempty open subset of (\mathbf C^\times), a
  nontrivial (d)-th root of unity gives two distinct points of (C) with
  identical ((P,Q))-values. This is a conditional noninjectivity
  certificate, not a construction of a Keller pair.
* If the restriction degree is (N), the retained-prime degree formula leaves
  no additional height-one prime over the generic divisor (P=0); the omitted
  value at ((0,0)) is then codimension two along that retained fibre.

## First unsupported implication

The exact open bridge is
\[
\boxed{[\mathbf C(C):\mathbf C(Q|_C)]=N.}
\]
The author note obtains it by invoking a no-​\(\mathbf A^1\)-component theorem for
the nonproper-value curve. That theorem, with precisely the hypotheses of a
noninvertible plane Keller map and the relevant irreducible fibre, is not
proved in the packet and must be independently supplied or removed.

The monodromy is fibrewise only; it is not global plane monodromy. The result
does not exclude the unit-power fibre, prove a characteristic-zero
counterexample, or close D0/JC2.

## Required finite follow-up

Verify the no-line-component input at the exact scope, then replay the tower
degree, projective multiplicities, root-of-unity collision, and retained-prime
degree calculation. Keep the codimension-one and codimension-two statements
separate.
