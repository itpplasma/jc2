# Independent exact-CAS audit

VERDICT: PASS WITH SCOPE / EXACT-COMPUTATION-SCOPED.

Reviewed scope: exact source family and time-form identities in Sections 4–5, author replay, and independent behavioral checks at equality, strict inequality, and outside the bound. The separate proof review owns the universal ST/CF argument and actual common-face adapter. No finite sweep is offered as a universal theorem.

## Frozen input and runs

All five input files exactly match incoming commit `be68686f` (full commit and SHA256 values in `input-hashes.json`). Key hashes:

- proof-1.md: `10d911c5878716496fe7c67a2069c7eea09d7c40cddfabc3b2a36a1966d21bb1`
- proof-2.md: `9f26ac98796a43f5b5019e980d38cedfe06d180e2262a67dc94285de6e727ae3`
- proof-3.md: `1f5b603ae7b9bb0c8650c80735b0819c29f657b69e9723eeb3b89c062bbaeb5a`
- check_exact.py: `f3fcd7f5ef34b3b711242d9fd55fd79fc255a1e526c56dd0f96d512414da3e73`

`python3 check_exact.py` completed with exit 0; full compact output is in `author-replay.log` (Python 3.14.6, SymPy 1.14.0). The independent `python3 review-cas-astra/oracle.py --json` completed with exit 0; its output is `oracle.log`. Without --json the new executable prints one summary line. Arithmetic is exact characteristic zero, using rational functions and symbolic local limits; no floating point or external service is used.

## Independent all-degree source identity

Rather than assume the claimed rational parametrization or copy the author's ds/P_t computation, take an arbitrary polynomial F and set P=F(st)-s on the original plane. Direct differentiation gives

`Jac_(s,t)(P,st)=-s`.

On P=T put z=st. The equation itself forces s=F(z)-T. For F=z^a, the element s is a unit in the generic source ring: T=s*(s^(a-1)t^a-1). Thus the maps s=z^a-T, t=z/(z^a-T) identify its exact generic ring with K[z,1/(z^a-T)], not merely an unrelated parametrized field. Since omega=ds/P_t has omega(delta)=-1 and delta(z)=-s, the universal identity is omega=dz/(z^a-T). The oracle symbolically checks the arbitrary-F bracket identity and independently recomputes omega from the other local frame -dt/P_s for a=2,3,5,8.

At a root r of z^a-T, r is nonzero and the first denominator coefficient in z-r is a*r^(a-1), nonzero in characteristic zero. Hence the residue is exactly 1/(a*r^(a-1)) for every a>=2. This is an all-degree argument, supplemented by exact local-limit checks for the listed sample values and an opposite-sign mutation that is rejected. At z=infinity the same form is -tau^(a-2)/(1-T*tau^a) d tau, so is regular for all a>=2. These residues obstruct every rational primitive independently of ST's onset argument.

Nonsingularity is likewise all-degree: P_t=0 implies s=0 or t=0, whence P_s=-1. The author's Bezout identity is valid because both products reduce to the binomial expansion of (P_s+1)^a. The stated source rotation has determinant one and the output rescaling is a nonzero constant; neither replaces the source carrier.

The chart computation has a uniform cancellation: before rotation st=u^-1+u^(a-1)c, and the binomial expansion cancels the unique u^-a term. Rotation changes the power by terms of order at least a-1>0, leaving boundary (-1)^a*a*c. Highest c-degree comes only from y^(2a), giving coefficient u^((2a-1)2a). Direct chart differentiation gives determinant a*u^(a-2). The weight face is Z^a(Z-1)^a; its two roots meet the stated ST threshold with equality. The author executable checks these identities for a=2,...,6; these finite tests do not certify the universal ST theorem.

## Critical exponent controls

The independent oracle also uses P=y^d-x^d, q=eta=1, with source branch x=tau^-1, y=tau^-1(1+T*tau^d)^(1/d). Direct substitution in dx/P_y gives leading time-form term

`-(1/d) tau^(d-3) d tau`.

For d=2 every initial root is simple and the threshold is attained; the order is -1, a genuine simple pole. For d=3 and d=5 the inequality is strict and the orders are 0 and 2. These are direct original-source differential calculations, not tests that merely repeat the claimed onset bound. They reject treating equality as holomorphic.

Conversely P=x+y^d,Q=y has exact Jacobian one. On its original generic curve y=tau^-1, x=T-tau^-d, the time form is tau^-2 d tau=-dQ. It has a double pole, as an exact nonconstant rational differential must. For q=d, eta=1 its initial polynomial is (Z-1)^d+1 with simple roots and threshold d/(d+1)<1, so ST correctly does not apply. This tests the dependence on the weights; a weight-free half-degree substitution would be false.

The rational exact-mate control is independently checked in coordinates (s,k), k=1+s^2t, where source volume is s^-2 ds wedge dk. The transported Jacobian of P=s*k*(3k-2) and Q=(k-1)/(s^2*(3k-2)^2) is one. Multiplying Q by 3k-2 is rejected as a mutation. Its top source form 3s^5t^2 has oversized multiplicity 5 versus threshold 7/2, so it remains outside the bound. The unchanged author replay also verifies the (8,12) determinant and face, and the C3 constant Jacobian and collisions; this audit adds no universal curve claim to C3 surface fibres.

FIRST BAD BRIDGE: none in this computational scope.

NON-CLAIMS: No novelty audit, universal ST/CF proof review, source-admission promotion, elimination of the oversized-root residual, or unrestricted JC2 result. Provenance hashes are not mathematical tests. Only this review directory was written; no author, authority, index, commit, or push was changed.
