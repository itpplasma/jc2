# Independent review: global primitive bound

25 September 2026. **PASS WITH SCOPE.** The coefficient equations, degree
estimate, sharpness check, and no-extra-row conclusion are valid under the
frozen source hypotheses.

## Audit

Expanding \(P\,dQ=\kappa x\,dy+dH\) in \(dx,dy\) gives
\(H_x=PQ_x\) and \(H_y=PQ_y-\kappa x\). Their cross-derivative difference
is
\[
 \partial_y(PQ_x)-\partial_x(PQ_y-\kappa x)
 =P_yQ_x-P_xQ_y+\kappa=-J(P,Q)+\kappa.
\]
Thus the equations are compatible exactly when the full exact-J equation
holds. Conversely, that equation makes the polynomial one-form closed;
polynomial de Rham exactness on \(\mathbb A^2\) gives one polynomial \(H\),
unique up to a constant. Introducing coefficients for \(H\) therefore
adds no constraint after imposing all exact-J coefficient rows.

For total degrees \(p=\deg P,q=\deg Q\), the two right sides have degree at
most \(p+q-1\), since the extra term \(\kappa x\) has degree \(1\) and
\(p+q-1\ge1\). If \(H\) is nonconstant of degree \(d\), characteristic
zero ensures at least one partial derivative has degree \(d-1\). Hence
\(\deg H\le p+q\); the constant case also satisfies the bound. For
\(P=x,Q=y+x^n\), \(J=1\) and
\(H=\frac{n}{n+1}x^{n+1}\). For \(n\ge1\),
\(\deg H=n+1=\deg P+\deg Q\), so the estimate is sharp as a general
polynomial Keller identity. This triangular automorphism has no
nonempty actual boundary and is explicitly used only as a sharpness check.

The all-boundary statement uses one \(H\in S\) on the complete resolution,
including every strict transform and exceptional boundary component. The
source equations are just coefficient form of the same identity, and the
residue/principal-part statements are already supplied by the reviewed
volume-boundary result. The packet does not claim that those identities
contradict a nonempty boundary. Its no-go is appropriately limited to the
reviewed inputs: no further numerical boundary bound is derived from them,
and the text explicitly leaves open a stronger independent source theorem.

## Scope

The carrier preserves \(R\subset A\subset S\),
\(K_{\rm target}\) versus \(K_{\rm source}\), and all actual strict and
exceptional boundary components. No Kummer field is substituted. The result
proves neither existence nor exclusion of a nontrivial Keller source, and
the degree estimate depends on \(\deg P,\deg Q\), not boundary data alone.

**First bad bridge:** none found within the stated scope.
