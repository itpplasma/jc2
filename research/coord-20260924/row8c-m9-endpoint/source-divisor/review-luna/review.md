# Independent review: m=9 source-divisor order and conditional cube obstruction

24 September 2026. **VERDICT: PASS WITH SCOPE** (`INDEPENDENT-PASS-WITH-SCOPE`).

## Reviewed scope and freeze

I reviewed the frozen `source-divisor/result.md` for (1) the exact order of
the defining cubic along the two specified actual first-exceptional primes,
(2) the m=9 specialization and its conditional cube contradiction, and
(3) the stated limit on extending order three to all intersections on
\(\Gamma_3\).

The declared base commit
`a99d5e72bc0ca305f18965869800ec6827d91f5d` is present. The current checkout
HEAD is `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`, so this review uses the
frozen content hashes rather than treating the checkout as the base. The
candidate SHA-256 is
`fc3ffa1175f7363766e75290e23c48878352dddd2791330b0450094351c2de8f`; it
matches `freeze.json`. I checked all nine cited input hashes against that
manifest; all match. The manifest records patch digest
`0d0bb86596275290d461d8ca2a6bf4e85b9c781433c54c99d3b4a0901814efd2`.

## Exact divisor order

In the common source chart,
\[
 x=(1+ts)t^{-2},\qquad y=t^3(1+ts)^{-1},\qquad
 dx\wedge dy=-\frac{t}{1+ts}\,dt\wedge ds.
\]
On the first-exceptional chart \(s=r+tw\), \(ds=t\,dw+w\,dt\), hence
\[
 dx\wedge dy=-\frac{t^2}{1+t(r+tw)}\,dt\wedge dw.
\]
Since \(J(P,Q)=1\), the determinant of \((P,Q)\) with respect to \((t,w)\)
has exact order two. Put \(X=P\) and \(Z=g_r(P,Q)\). The target determinant
of \((X,Z)\) with respect to \((P,Q)\) is \(\partial_Q g_r\). The cubic
\(g_r\) is reduced and has positive degree in \(Q\), so this derivative is
nonzero at the generic point of its image; along the specified birational
prime restriction it has valuation zero. Thus the determinant of \((X,Z)\)
with respect to \((t,w)\) still has exact order two.

Because the prime maps dominantly to \(g_r=0\), write \(Z=t^k u\), with
\(k\ge1\) and \(u(0,w)\ne0\) at the generic point. The reviewed restriction
has \(X|_{M_r}=v^2+\beta_r\), where \(v=w+\text{constant}\), so
\(X_w(0,w)\) is generically nonzero. Expanding the determinant gives
\[
 X_tZ_w-X_wZ_t=-kX_w(0,w)u(0,w)t^{k-1}+O(t^k).
\]
The leading coefficient is nonzero in characteristic zero. Its order is
therefore exactly \(k-1\); comparison with order two gives \(k=3\). This
derivation uses the full exact Jacobian and the two actual primes. I found
no unsupported step in the claimed
\(\operatorname{ord}_{M_r}g_r(P,Q)=3\).

## m=9 pencil and conditional contradiction

Let \(d=\beta_1-\beta_0\ne0\), impose
\(\alpha+\tfrac34(\beta_0+\beta_1)=0\), and set
\(x=X-\beta_0\), \(y=Y-\theta X-\zeta\), \(a=3d/4\). Substituting in
the two frozen cubic equations gives
\[
 g_0=y^2-\lambda^2x(x-a)^2=H,
 \qquad
 g_1=y^2-\lambda^2(x-d)(x-d/4)^2.
\]
Direct expansion gives
\[
 (x-d)(x-d/4)^2-x(x-3d/4)^2=-d^3/16,
 \qquad g_1=H+\kappa,
 \quad \kappa=\lambda^2d^3/16\ne0.
\]
The sign and constant agree with the frozen equations. Also
\(H_y=2y\) and \(H_x=-\lambda^2(x-a)(3x-a)\), so the critical fibers
are \(H=0\) and \(H=-\kappa\). Their nodes are nondegenerate since
\(a\lambda\ne0\); every other finite fiber is a smooth genus-one cubic.
The rational actual component \(\Gamma_3\), distinct from the two marked
fibers, therefore cannot lie in any fiber. Thus
\(\varphi=H\circ\nu_3\) and \(\varphi+\kappa\) are nonconstant
polynomials and each has a nonempty finite zero divisor.

The conditional factorization is valid. If the hypothesized exhaustive
source-normalizer correspondence made every multiplicity in both finite
zero divisors divisible by three, factorization over \(\mathbb C\) gives,
after absorbing cube roots of constants, \(\varphi=f^3\) and
\(\varphi+\kappa=g^3\) for polynomials \(f,g\). Then
\[
 (g-f)(g-\omega f)(g-\omega^2 f)=\kappa
\]
for a primitive cube root \(\omega\). Each factor must be a nonzero
constant. Subtracting the first two factors shows \(f\) is constant, and
then \(g\) is constant, contradicting nonconstancy of \(\varphi\). The
argument is conditional on the stated all-branches multiplicity theorem;
it does not establish that theorem.

## First bad bridge, control, and limits

**FIRST BAD BRIDGE:** None in the reviewed conditional argument. The missing
bridge is exactly the one the candidate identifies: an exhaustive
correspondence, with multiplicities, from all relevant source-normalizer
branches to the zero divisors of \(H\circ\nu_3\) and
\((H+\kappa)\circ\nu_3\). The two order-three calculations alone do not
give triplicity for every \(\Gamma_3\cap\Gamma_i\) intersection.

The target-only control checks this limit concretely. With
\(\lambda=1,\theta=\zeta=0,\beta_0=0,\beta_1=1,\alpha=-3/4\), one has
\(\kappa=1/16\) and, on \((p,q)=(z^2,z^3+z)\),
\[
 H(p,q)=\tfrac72z^4+\tfrac7{16}z^2,\qquad
 (H+\kappa)(p,q)=\tfrac72z^4+\tfrac7{16}z^2+\tfrac1{16}.
\]
Both degrees are four. This is a birational target-curve control only; it
has no Keller source or full-J normalizer and does not contradict the prime
calculation. The displayed-scope Laurent control also has a nonzero exact
Jacobian residual \(hU/t^2\), so it is not a full-J source countercontrol.
The reviewed source-intersection audit independently records the same
missing divisor correspondence.

**CONDITIONAL SUFFIX THAT SURVIVES:** order three on \(M_0,M_1\); the m=9
identities \(g_0=H\), \(g_1=H+\kappa\); and impossibility of simultaneous
cube factorizations under the explicitly hypothesized exhaustive
triplicity condition.

**NON-CLAIMS:** no order statement for every source branch over either
critical fiber; no triplicity theorem for all \(\Gamma_3\) intersections;
no m=9 realization or exclusion in an actual Keller source; and no JC2
conclusion.

**REOPENING CONDITION:** prove or refute the complete source-normalizer
correspondence, including every branch and its transverse order, over both
critical fibers and its exact relation to the finite intersection divisors
on \(\Gamma_3\).
