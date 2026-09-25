# Independent review: terminal inverse implication

**Verdict: PASS WITH SCOPE.** The conditional implication is sound: for a polynomial map `F=(P,Q): C^2 -> C^2` with constant nonzero Jacobian, if `mu=[C(x,y):C(P,Q)]=1`, then `F` is a polynomial automorphism and the four displayed polynomial identities follow. This review does not establish `mu=1` or a UFC source contradiction.

## Bridge audit

1. **Algebraic independence and finiteness.** In characteristic zero, a polynomial relation `H(P,Q)=0` would contradict the nonzero Jacobian: the differentials `dP,dQ` are linearly independent over `C(x,y)`, whereas algebraic dependence of two elements in a characteristic-zero function field forces their differentials to be dependent. Thus `P,Q` are algebraically independent. Both `C(x,y)` and `C(P,Q)` have transcendence degree two over `C`, so the former is algebraic over the latter; as a finitely generated field extension it is finite. The degree `mu` used here is the function-field degree, not polynomial degree.

2. **Generic degree one.** The map is dominant by algebraic independence and generically finite by the field-extension conclusion. For a dominant generically finite morphism over `C`, after restricting to a nonempty Zariski-open subset of the target, fibers are finite of cardinality equal to the function-field degree: the extension is separable in characteristic zero, and one can shrink to the finite etale locus. Consequently `mu=1` gives a dense open set of target points whose fibers have exactly one point. The result's phrase “degree-one fiber condition” is justified with this usual shrinkage understood.

3. **Local biholomorphism and injectivity.** The Jacobian determinant is the fixed `kappa != 0` at every point, so the complex inverse function theorem gives neighborhoods of any two source points on which `F` is biholomorphic onto open image neighborhoods. If distinct `a,b` have the same image, the two image neighborhoods intersect in a nonempty Euclidean-open set around that common image. Every point in the intersection has distinct preimages from the two disjoint source neighborhoods. A proper algebraic subset of `C^2` has empty Euclidean interior, so this open intersection meets the dense Zariski-open degree-one locus, contradiction. Hence `F` is globally injective.

4. **Ax–Grothendieck.** Ax–Grothendieck applies to an injective polynomial self-map of affine space over the algebraically closed field `C` (indeed, the standard theorem states injective polynomial endomorphisms of affine `n`-space over an algebraically closed field are surjective/automorphisms). Its hypotheses are met: the source and target are both `C^2`, and all coordinate functions are polynomials. This supplies a polynomial inverse; it is not being inferred from a merely rational inverse.

5. **Ring identities.** Let `G=(g1,g2)` be the polynomial inverse. The equalities `G o F = id_(x,y)` and `F o G = id_(r,s)` are morphism equalities, hence equalities of coordinate polynomials. Taking their two coordinates separately gives exactly the four claimed identities in `C[x,y]` and `C[r,s]`.

## Scope and first-invalid-bridge check

No invalid bridge was found. The opening sentence “Then `P,Q` are algebraically independent and ... is finite” is an asserted consequence, not an extra hypothesis, and the argument above supplies it. The proof is conditional on `mu=1`. Its later “Consequently” paragraph correctly says that the source contradiction or proof of `mu=1` has not been supplied here; no promotion of the unrestricted target follows from this packet alone. It also correctly distinguishes `mu` from polynomial degree and states all four identities in original coordinates. There is no hidden properness, triangularity, genericity, or rational-descent assumption.

The only standard external theorem is Ax–Grothendieck. The conclusion should be read with the implicit standard generic-fiber shrinkage made explicit above. This is a harmless omitted detail, not a gap.
