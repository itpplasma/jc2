# Independent review: G12 elliptic one-fibre compatibility

**Verdict: PASS WITH SCOPE.** The displayed data give a compatible single nodal fibre with the full specified E and E' residue maps and the same-mate differential divisor. The claimed failure of `alpha/dP` to glue is correct, and it is not an obstruction on the retained open because its node is on the omitted E' prime. This review establishes no family or original-plane realization.

## Frozen input and replay

Reviewed the packet at base `de4c2a107186eeec260021c83740fa3a409a2290`, using the frozen candidate, checker, and output identified by `freeze.json`. Replayed `python3 research/coord-20260924/strategy-execution/G12-elliptic-source-lift/check.py`; it exited 0 with the recorded output. I also separately expanded/factored the polynomials and evaluated the derivative, values, resultant, and critical points with symbolic rational arithmetic. The checker is corroboration, not the sole oracle.

## Independent algebra and residue maps

For `P=3*x^5/256-5*x^3/32+15*x/16`, direct differentiation gives

`P'=15/256*(x-2)^2*(x+2)^2`.

Direct substitution gives `P(2)=1`, `P(-2)=-1`, and `P(-1),P(0),P(1)=(-203/256,0,203/256)`. The map from `C:y^2=x^3-x` has degree 10 (the x-map has degree 2 and P has degree 5) and its sole pole is infinity, of order 10. At each of the two points over x=2 and x=-2 the local x-map is unramified, so the critical order of P is 2 and the map ramification index is 3. At each point with y=0, x is a local parameter squared relative to the x-line; since P' has no zero at x=-1,0,1, the map has index 2 there. Thus finite ramification units total `4*2+3*1=11`; infinity contributes 9. The total 20 agrees with Riemann–Hurwitz for a degree-10 map from genus 1.

For `r=203/256`, direct factorization gives

`U-1 = z*(z-2)^2*(256*z-203)*(256*z+203)/65536`.

Thus the fibre over 1 has the double point 2 and simple points `-r,0,r`, with the claimed v-values. Also `V=z`, so `C(U,V)=C(z)`. Differentiation gives

`U'=(z-2)*(327680*z^3-393216*z^2-123627*z+82418)/65536`.

The cubic is nonzero at 2, and its discriminant is nonzero; hence U' has four distinct simple roots. The exact critical-value resultant is `(t-1)` times the displayed cubic in t in the candidate. Its cubic factor has nonzero discriminant, and substitution at 1 is nonzero; hence all four critical values are distinct. Substitution at 0 is nonzero, so none is 0. These checks establish four simple E' folds, exactly one at value 1, and three other distinct values disjoint from the E value 0.

For E, `u=w^4,v=w^6`; the four points over u=1 have v-values 1,1,-1,-1 and match the full four-point list over x=2,-2. For E', the full five-point fibre over u=1 has multiplicities 2,1,1,1. Its simple points match the three y=0 points by the values above, and its double point z=2 has v=2, the chosen unramified point of C attached to the degree-one tail `v=s` at s=2. Since 2 is not a critical value of P, either chosen preimage on C is unramified. The reduced union has one node and arithmetic genus `1+0+1-1=1`. Its v-poles have orders 10 on C and 1 on T.

## Differential and Hodge checks

On the normalization, the meromorphic differential divisors are

- C: `2*sum(E_i) + sum(R_j) + n_C - 11*infinity_C`;
- T: `n_T - 2*infinity_T`.

Indeed, dP has order 2 at the four points over x=±2, order 1 at the three points with y=0, and pole order 11 at infinity. At the node, if q=v-2 is a local parameter on either branch, `dv=q*(dq/q)` in the dualizing generator, so its coefficient has a simple zero on each branch and residue zero on both. On T, ds has pole order 2 at infinity and the same simple node zero. Component degrees are 1 and -1, matching `deg omega_C(n_C)=1` and `deg omega_T(n_T)=-1`; total degree is zero. The zero and pole units both total 13.

The proposed Hodge section is `alpha=dx/y` on C and zero on T. Alpha is holomorphic and nonzero on the smooth elliptic C. As a section of `omega_C(n_C)`, its divisor has one zero at n_C; its node residue is zero. On T the zero section has residue zero. These satisfy the dualizing residue matching condition and give the stated restriction/divisor pattern for the section supported on T.

On C the quotient is `alpha/dP=1/(y P')`; its divisor is `11*infinity_C-2*sum(E_i)-sum(R_j)`. Hence it is regular on the punctured component after deleting the marked residues and polar point. At n_C, y and P' are nonzero: the attaching point is finite, unramified, and not over y=0. Therefore its value is finite and nonzero. On T, eta=0 and ds is nonzero at the finite node in the dualizing coefficient sense, so the quotient has value 0. The branch values differ, and a regular function on the nodal curve must have equal values on its two normalization branches. Thus the quotient does not glue on the complete nodal fibre. The point is on the E' omitted prime; regularity of the original polynomial on the retained A^2 open does not require extension across it. The packet correctly treats this as failure only of the stronger full-fibre extension premise.

Finally, the residue derivatives agree with the stated orders: on E, `(dv/du)=(3/2)w^2`, with zero order 2 at 0 and pole order 2 at infinity; on E', `(dv/du)=1/U'`, with simple poles at the four simple roots of U' and a zero of order 4 at infinity. The base-infinity residue valuation pairs are the direct polynomial degree pairs `(-4,-6)` and `(-5,-1)`. They are compatible with the two fibre polar orders 10 and 1, respectively, at the level claimed.

## Scope limit

No error was found in the bounded compatibility claim. The calculations provide a marked central curve and residue maps, not a proper family over the u-line, propagation across the other critical values, a base-infinity compactification, or a realization as a fibre of an original Keller pair with retained open A^2. No S12 realization, full normalizer result, A2 source, or JC2 consequence follows.
