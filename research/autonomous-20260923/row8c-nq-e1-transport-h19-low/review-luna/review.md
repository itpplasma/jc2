# Independent Luna review: transporting E1 and excluding h19

23 September 2026. Fresh hostile review of the frozen proof.

**VERDICT: INDEPENDENT-PASS-WITH-SCOPE.** The E1 degree-transfer inequality and the h_N=19 exclusion follow for the exact same-morphism original-plane NQ/TD carrier in the frozen proof. On that carrier all three h19 triples are excluded: the (0,4,0) triple by the previously reviewed quadratic Keller theorem, and (1,2,1),(2,0,2) by the present degree floor. Production of this NQ/TD carrier from arbitrary row-8c data and unrestricted JC2 remain OPEN.

**FROZEN INPUT:** base `2acd3a8459d16680dd7132de5cc06fc106198415`; candidate patch SHA-256 `27ab8a4473657a23c7025a7aaac7fe73e832c0d88e90b4b2a560c1313e48b279`; proof SHA-256 `db81da20d6f357e832780d54cf34241c6aae5afe45b8479fdac6e144aaab8d52`. The candidate and proof digests match. I read the exact E2 adapter and its Luna review, the NQ/TD proofs and scopes, the h19 classification and review, the corrected E1 beta control, the short-stub coordinate theorem, and the cited Theorem T proof and review. I wrote only this review file.

## Marked-center transport

The contraction order is decisive. After contracting Mbar, E1 is a zero-curve. Blowing up its free point creates H; contracting E1 leaves H meeting E2 at one point, while E2 still meets E3 at its other point. Contracting E2 therefore identifies the point p=H∩E3 on S. Reversing this last contraction recovers E2 by the ordinary blow-up at p. Since the same morphism maps H to L' and E3 to the completed line Gamma={x'=0}, p is L'∩Gamma. Reversing the preceding E1 contraction then recovers the marked E1 by blowing up H∩E2, with the two intersection points distinct and transverse. Thus this is the actual second ordinary blow-up over that corner, with no free choice of another point on E2 or inserted infinitely-near centre.

The E2 review proves that the same birational morphism is an isomorphism near L': every exceptional curve Z has L'.Z=0 by the projection formula, so it misses L'. Hence these centers can be computed in the target plane. In coordinates a=X/Y=x'/y', t=Z/Y=1/y' at [0:1:0], the first blow-up chart is a=s,t=s v0, with E2:s=0 and strict-transform infinity H:v0=0. Blowing up their intersection using v0=s v gives a=s,t=s^2v. This is the actual E1 and yields f=z^-1, y'=v z^-2, z=sv, with lambda=y'/f^2=v. Consequently ord_E1(f)=-1 and lambda has valuation zero with transcendental residue. This is the inverse blow-up geometry required by the proof; no toric E1 ray is assumed.

## Global shear and degree transfer

Writing beta=f^5h0+b with deg b<=4 and setting u=u0+h0/c gives y'=c f^5u+b. This is a global polynomial shear of the original source, fixing f. It preserves the whole ring C[f,u], all marked valuations, the same Keller pair, and every u-degree. The normalized relation is

`lambda=c f^3u+f^-2 b`, hence `u=c^-1(f^-3 lambda-f^-5b)`.

For any R=sum_(k=0)^d a_k(f)u^k, substitution gives R=sum_(j=0)^d B_j(f)lambda^j with B_j Laurent. If the largest f exponent among the B_j is i, its coefficient in lambda is a nonzero polynomial; transcendence of the residue lambda means it cannot vanish at the generic point of E1. Since f=z^-1, ord_E1(R)>=-p therefore forces every exponent in every B_j to be <=p. Give f^i u^k weight i+k, including negative i. Each monomial of lambda=c f^3u+f^-2b has weight at most four (the lower beta terms have weight at most two). Re-expanding each f^i lambda^j therefore has weights <=i+4j<=p+4d. The resulting R is a polynomial in the global coordinates f,u, so its surviving weights are its ordinary total degrees. Cancellation can only lower the maximum. This proves `deg_(f,u) R<=p+4 deg_u R` under the stated pole premise.

The beta=f^4 hostile control passes exactly: b=f^4, lambda=f^3u+f^2, and u=-z+lambda z^3, so ord_E1(u)=1 rather than the false raw-ray value 3. For R=f^2(f^3u+f^2)^d the E1 pole is exactly two and total degree is 2+4d. It realizes equality in the bound and does not falsify any step. The short-stub theorem is not being used to identify an unrelated coordinate: this proof transports the actual E1 for the NQ morphism in the target plane. Its explicit global shear and valuation calculation are sufficient.

## TD(iv), Theorem T, and h19

The reviewed TD carrier supplies the original plane ring C[f,u], the (N) twig and p1=2, q1=3, plus p_D:q_D=2:3. The E2 adapter applies to this same contraction and proves ord_E2(R)=-deg_u R for every nonzero polynomial R in the global ring. The shear above preserves that identity. Thus TD(iv)'s actual chart hypothesis is met, not inferred from abstract support data: n=deg_u Q=3d/2. Since d|3d/2 is impossible for integral d, Q is already u-minimal modulo C[P]; subtracting E(P) cannot remove its top u-degree. The pair therefore meets Theorem T's reduced-mate condition in the same original polynomial plane.

Theorem T's remaining inputs are a noninvertible polynomial Keller pair, that reduced mate, the global E1 inequality with p1=2, degree similarity, and the cited gcd lower bound. All are present here. T gives g=gcd(d,n)>=4 (and r=d/g>=2); because n=3d/2, g=d/2 and hence d>=8. Equivalently its total-degree step gives deg P=2G with G>=16 and 32<=deg P<=2+4d, again d>=8. This application does not import the conditional H5 chart filter or any stronger degree box.

The reviewed h19 classification gives exact E2 u-degree pairs (2,3),(4,6),(6,9). The first is excluded by the reviewed quadratic Keller theorem, as in the reviewed E2 adapter. The latter two have d=4,6, contradict d>=8. Thus h19 is excluded on this carrier without adding an arbitrary-chart admission or an E1 ray hypothesis.

## Scope and controls

The proof's two-dimensional input is the marked smooth-surface sequence of ordinary point blow-ups and the plane polynomial Keller degree theorems; no dimension-free inversion inference is made. The formal square-root h19 model is not a polynomial pair in C[f,u] with this marked E1/E2. The Morrow dependent-output control has zero Jacobian and cannot enter Theorem T. The beta=f^4 control is covered as above. The graded C times C-star and three-dimensional normalization controls do not have this complete original plane and marked surface sequence.

**FIRST BAD BRIDGE:** none within the exact same-morphism NQ/TD carrier. Extending this result to arbitrary row-8c sources still requires producing that carrier and its marked NQ contraction; this review proves no such admission.
